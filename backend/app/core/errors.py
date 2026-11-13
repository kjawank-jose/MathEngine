# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Manejo centralizado de errores del backend de MathEngine.

Define:
- La jerarquía de excepciones de dominio.
- El constructor de respuestas de error conformes a ME-009 sección 4.1.
- Los manejadores globales de excepciones para FastAPI.
- La clasificación de errores conforme a ME-010 sección 9.

Conforme a ME-007 sección 10, ME-009 secciones 4 y 5, y ME-010 sección 9.
"""

from __future__ import annotations

import uuid
from typing import Any

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

# ---------------------------------------------------------------------------
# Jerarquía de excepciones de dominio
# ---------------------------------------------------------------------------


class MathEngineError(Exception):
    """
    Excepción base de MathEngine.

    Toda excepción de dominio debe heredar de esta clase para que el
    manejador global la traduzca a una respuesta conforme a ME-009.

    Attributes:
        code: Código de error conforme a ME-010 sección 9.
        message: Mensaje orientado al usuario.
        details: Detalle técnico adicional o None.
        module: Módulo que originó el error.
        operation: Operación solicitada.
        http_status: Código HTTP correspondiente conforme a ME-009 sección 5.
    """

    code: str = "E-CAL-05"
    http_status: int = 500
    default_message: str = "Error interno del motor. Intente nuevamente."

    def __init__(
        self,
        message: str | None = None,
        *,
        code: str | None = None,
        details: str | None = None,
        module: str = "system",
        operation: str = "",
        http_status: int | None = None,
    ) -> None:
        self.message = message or self.default_message
        if code is not None:
            self.code = code
        self.details = details
        self.module = module
        self.operation = operation
        if http_status is not None:
            self.http_status = http_status
        super().__init__(self.message)


class InputError(MathEngineError):
    """Errores de entrada (400). Códigos E-ENT-01 a E-ENT-06."""

    code = "E-ENT-04"
    http_status = 400
    default_message = "La entrada proporcionada no es válida."


class DomainError(MathEngineError):
    """Errores de dominio (422). Código E-DOM-01."""

    code = "E-DOM-01"
    http_status = 422
    default_message = "La expresión requiere condiciones no declaradas."


class CalculationTimeoutError(MathEngineError):
    """Tiempo de cálculo excedido (408). Código E-CAL-01."""

    code = "E-CAL-01"
    http_status = 408
    default_message = "El cálculo excedió el tiempo máximo permitido."


class CalculationMemoryError(MathEngineError):
    """Memoria de cálculo excedida (500). Código E-CAL-02."""

    code = "E-CAL-02"
    http_status = 500
    default_message = "El cálculo excedió el límite de memoria permitido."


class NoSolutionError(MathEngineError):
    """Sin solución bajo las condiciones dadas (422). Código E-CAL-03."""

    code = "E-CAL-03"
    http_status = 422
    default_message = "No se encontró solución dentro de las condiciones dadas."


class UnverifiableResultError(MathEngineError):
    """Resultado no verificable (422). Código E-CAL-04."""

    code = "E-CAL-04"
    http_status = 422
    default_message = "No fue posible verificar el resultado obtenido."


class InternalCalculationError(MathEngineError):
    """Error interno del motor (500). Código E-CAL-05."""

    code = "E-CAL-05"
    http_status = 500
    default_message = "Error interno del motor. Intente nuevamente."


class ModuleNotAvailableError(MathEngineError):
    """Módulo no disponible (503). Código E-SIS-01."""

    code = "E-SIS-01"
    http_status = 503
    default_message = "El módulo solicitado no está disponible."


# ---------------------------------------------------------------------------
# Constructor de respuestas de error
# ---------------------------------------------------------------------------


def build_error_response(
    code: str,
    message: str,
    details: str | None,
    module: str,
    operation: str,
) -> dict[str, Any]:
    """
    Construye una respuesta de error conforme a ME-009 sección 4.1.

    Args:
        code: Código de error conforme a ME-010 sección 9.
        message: Mensaje orientado al usuario.
        details: Detalle técnico adicional o None.
        module: Módulo que originó el error.
        operation: Operación solicitada.

    Returns:
        Diccionario con la estructura uniforme de error de ME-009.
    """
    return {
        "ok": False,
        "data": None,
        "error": {
            "code": code,
            "message": message,
            "details": details,
            "module": module,
            "operation": operation,
        },
        "warnings": [],
        "trace_id": str(uuid.uuid4()),
    }


# ---------------------------------------------------------------------------
# Manejadores globales de excepciones para FastAPI
# ---------------------------------------------------------------------------


async def math_engine_exception_handler(
    request: Request, exc: MathEngineError
) -> JSONResponse:
    """
    Traduce una excepción de dominio de MathEngine a una respuesta JSON.

    Conforme a ME-009 sección 5 y ME-010 sección 9.
    """
    return JSONResponse(
        status_code=exc.http_status,
        content=build_error_response(
            code=exc.code,
            message=exc.message,
            details=exc.details,
            module=exc.module,
            operation=exc.operation or request.url.path,
        ),
    )


async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """
    Traduce un error de validación de Pydantic al formato de ME-009.

    Ocurre cuando los datos de la solicitud no cumplen el schema del
    endpoint (por ejemplo, campo vacío, tipo incorrecto, longitud fuera
    de rango).

    Conforme a ME-009 sección 4.1 y sección 5.
    """
    errors = exc.errors()
    # Extraer el primer error para el campo `details`.
    if errors:
        first = errors[0]
        loc = ".".join(str(part) for part in first.get("loc", []))
        msg = first.get("msg", "Error de validación")
        details = f"{loc}: {msg}"
    else:
        details = "Error de validación en la solicitud."

    return JSONResponse(
        status_code=400,
        content=build_error_response(
            code="E-ENT-01",
            message="La solicitud no es válida.",
            details=details,
            module="system",
            operation=request.url.path,
        ),
    )


async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    Maneja cualquier excepción no capturada.

    Conforme a ME-010 sección 9, no se exponen detalles técnicos al usuario.
    Conforme a ME-009 sección 5, se devuelve 500 Internal Server Error.
    """
    return JSONResponse(
        status_code=500,
        content=build_error_response(
            code="E-CAL-05",
            message="Error interno del motor. Intente nuevamente.",
            details=None,
            module="system",
            operation=request.url.path,
        ),
    )
