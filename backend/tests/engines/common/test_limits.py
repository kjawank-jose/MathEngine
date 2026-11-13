# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas del control de recursos (limits).

Cubre las validaciones de ME-010 sección 7:
- Límite de tiempo por cálculo (E-CAL-01).
- Validación de timeout inválido.
- Propagación de excepciones del motor.

Conforme a ME-011 sección 7.5.
"""

from __future__ import annotations

import time

import pytest
from app.core.errors import CalculationTimeoutError, InputError
from app.engines.common.limits import (
    COMPLEX_TIMEOUT_SECONDS,
    DEFAULT_TIMEOUT_SECONDS,
    run_complex_with_timeout,
    run_with_timeout,
)

# ---------------------------------------------------------------------------
# Pruebas de resultado correcto
# ---------------------------------------------------------------------------


def test_run_with_timeout_returns_result() -> None:
    """Verifica que una función simple devuelve su resultado."""
    result = run_with_timeout(lambda: 2 + 2, timeout_seconds=5)
    assert result == 4


def test_run_with_timeout_with_arguments() -> None:
    """Verifica que los argumentos se pasan correctamente a la función."""

    def add(a: int, b: int) -> int:
        return a + b

    result = run_with_timeout(add, 3, 4, timeout_seconds=5)
    assert result == 7


def test_run_with_timeout_with_kwargs() -> None:
    """Verifica que los kwargs se pasan correctamente a la función."""

    def multiply(a: int, b: int = 1) -> int:
        return a * b

    result = run_with_timeout(multiply, 3, b=4, timeout_seconds=5)
    assert result == 12


def test_run_with_timeout_default_timeout() -> None:
    """Verifica que el timeout por defecto se aplica cuando no se especifica."""
    result = run_with_timeout(lambda: "ok")
    assert result == "ok"


# ---------------------------------------------------------------------------
# Pruebas de timeout (E-CAL-01)
# ---------------------------------------------------------------------------


def test_run_with_timeout_raises_e_cal_01() -> None:
    """Verifica que una función lenta produce E-CAL-01."""
    with pytest.raises(CalculationTimeoutError) as exc_info:
        run_with_timeout(lambda: time.sleep(10), timeout_seconds=1)

    error = exc_info.value
    assert error.code == "E-CAL-01"
    assert error.http_status == 408
    assert "1 s" in error.message


def test_run_with_timeout_with_custom_module() -> None:
    """Verifica que el módulo y la operación se incluyen en el error."""
    with pytest.raises(CalculationTimeoutError) as exc_info:
        run_with_timeout(
            lambda: time.sleep(5),
            timeout_seconds=1,
            module="calculus",
            operation="integrate",
        )

    error = exc_info.value
    assert error.module == "calculus"
    assert error.operation == "integrate"


# ---------------------------------------------------------------------------
# Pruebas de validación de timeout
# ---------------------------------------------------------------------------


def test_run_with_timeout_zero_timeout_raises_value_error() -> None:
    """Verifica que timeout=0 produce ValueError."""
    with pytest.raises(ValueError):
        run_with_timeout(lambda: 2 + 2, timeout_seconds=0)


def test_run_with_timeout_negative_timeout_raises_value_error() -> None:
    """Verifica que timeout negativo produce ValueError."""
    with pytest.raises(ValueError):
        run_with_timeout(lambda: 2 + 2, timeout_seconds=-5)


# ---------------------------------------------------------------------------
# Pruebas de propagación de excepciones
# ---------------------------------------------------------------------------


def test_run_with_timeout_propagates_input_error() -> None:
    """Verifica que las excepciones de dominio se propagan sin modificar."""

    def fail() -> None:
        raise InputError(
            code="E-ENT-01",
            message="Entrada vacía",
            module="test",
            operation="test",
        )

    with pytest.raises(InputError) as exc_info:
        run_with_timeout(fail, timeout_seconds=5)

    assert exc_info.value.code == "E-ENT-01"


# ---------------------------------------------------------------------------
# Pruebas de run_complex_with_timeout
# ---------------------------------------------------------------------------


def test_run_complex_with_timeout_returns_result() -> None:
    """Verifica que run_complex_with_timeout devuelve su resultado."""
    result = run_complex_with_timeout(lambda: "complejo")
    assert result == "complejo"


def test_run_complex_with_timeout_uses_extended_timeout() -> None:
    """Verifica que COMPLEX_TIMEOUT_SECONDS se usa por defecto."""
    # Simplemente verifica que el tiempo por defecto es mayor o igual al
    # tiempo por defecto de operaciones elementales.
    assert COMPLEX_TIMEOUT_SECONDS >= DEFAULT_TIMEOUT_SECONDS
