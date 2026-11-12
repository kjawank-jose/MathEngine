# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Control de recursos para la ejecución de cálculos matemáticos.

Implementa:
- Límite de tiempo por cálculo con `concurrent.futures` (multiplataforma).
- Clasificación de errores por tiempo excedido (E-CAL-01).
- Gestión uniforme de excepciones del motor.

Reglas aplicadas:
- Todo cálculo se ejecuta con un tiempo máximo configurable.
- Si se supera el límite, se cancela y se devuelve E-CAL-01.
- El límite por defecto se define por módulo conforme a ME-010 sección 7.1.
- No se usa `signal.alarm` (no disponible en Windows).
- Se usa `concurrent.futures.ThreadPoolExecutor` por compatibilidad multiplataforma.

Conforme a ME-010 sección 7.
"""

from __future__ import annotations

from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeoutError
from typing import Any

from app.core.config import settings
from app.core.errors import CalculationTimeoutError

# ---------------------------------------------------------------------------
# Tiempos por defecto (ME-010 sección 7.1)
# ---------------------------------------------------------------------------

# Tiempo por defecto para operaciones elementales.
DEFAULT_TIMEOUT_SECONDS = settings.default_timeout_seconds

# Tiempo por defecto para operaciones simbólicas complejas.
COMPLEX_TIMEOUT_SECONDS = settings.complex_timeout_seconds

# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def run_with_timeout[ResultT](
    func: Callable[..., ResultT],
    *args: Any,
    timeout_seconds: int | None = None,
    module: str = "system",
    operation: str = "calculate",
    **kwargs: Any,
) -> ResultT:
    """
    Ejecuta una función con un límite de tiempo.

    Si la función supera el tiempo máximo permitido, se cancela y se lanza
    `CalculationTimeoutError` (E-CAL-01) conforme a ME-010 sección 7.1.

    Args:
        func: Función a ejecutar.
        *args: Argumentos posicionales de la función.
        timeout_seconds: Tiempo máximo en segundos. Si es None, se usa
            `DEFAULT_TIMEOUT_SECONDS` (10 s).
        module: Módulo que invoca la función (para clasificación de errores).
        operation: Operación solicitada (para clasificación de errores).
        **kwargs: Argumentos nombrados de la función.

    Returns:
        El resultado de la función.

    Raises:
        CalculationTimeoutError: Si la función supera el tiempo máximo.
        MathEngineError: Cualquier otra excepción de dominio propagada por
            la función se relanza sin modificación.
    """
    if timeout_seconds is None:
        timeout_seconds = DEFAULT_TIMEOUT_SECONDS

    if timeout_seconds <= 0:
        raise ValueError(
            f"timeout_seconds debe ser mayor que cero. Recibido: {timeout_seconds}"
        )

    with ThreadPoolExecutor(max_workers=1) as executor:
        future = executor.submit(func, *args, **kwargs)
        try:
            return future.result(timeout=timeout_seconds)
        except FutureTimeoutError as exc:
            future.cancel()
            raise CalculationTimeoutError(
                message=(
                    f"El cálculo excedió el tiempo máximo permitido "
                    f"({timeout_seconds} s)."
                ),
                details=(
                    "Considere simplificar la expresión o dividir el problema "
                    "en operaciones más pequeñas."
                ),
                module=module,
                operation=operation,
            ) from exc


def run_complex_with_timeout[ResultT](
    func: Callable[..., ResultT],
    *args: Any,
    module: str = "system",
    operation: str = "calculate",
    **kwargs: Any,
) -> ResultT:
    """
    Ejecuta una función simbólica compleja con el tiempo máximo extendido.

    Usa `COMPLEX_TIMEOUT_SECONDS` (30 s por defecto) en lugar del tiempo
    por defecto de operaciones elementales.

    Args:
        func: Función a ejecutar.
        *args: Argumentos posicionales de la función.
        module: Módulo que invoca la función.
        operation: Operación solicitada.
        **kwargs: Argumentos nombrados de la función.

    Returns:
        El resultado de la función.

    Raises:
        CalculationTimeoutError: Si la función supera el tiempo máximo.
    """
    return run_with_timeout(
        func,
        *args,
        timeout_seconds=COMPLEX_TIMEOUT_SECONDS,
        module=module,
        operation=operation,
        **kwargs,
    )
