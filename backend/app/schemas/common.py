# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Modelos de datos comunes del backend de MathEngine.

Define las estructuras de respuesta uniforme, errores y advertencias
conformes a ME-009 sección 4.

Todos los endpoints del backend deben usar estas estructuras para
garantizar la consistencia del contrato de API.

Conforme a ME-009 sección 4 y ME-012 sección 7.
"""

from __future__ import annotations

from typing import Any, Generic, TypeVar

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Tipos genéricos
# ---------------------------------------------------------------------------

DataT = TypeVar("DataT")


# ---------------------------------------------------------------------------
# Componentes de respuesta
# ---------------------------------------------------------------------------


class ErrorDetail(BaseModel):
    """
    Detalle de un error conforme a ME-009 sección 4.1.

    Attributes:
        code: Código de error conforme a ME-010 sección 9.
        message: Mensaje orientado al usuario, en español.
        details: Detalle técnico adicional, o None.
        module: Módulo que originó el error.
        operation: Operación solicitada.
    """

    code: str = Field(
        ...,
        description="Código de error conforme a ME-010 sección 9.",
        examples=["E-ENT-04"],
    )
    message: str = Field(
        ...,
        description="Mensaje orientado al usuario, en español.",
        examples=["Sintaxis inválida en la expresión."],
    )
    details: str | None = Field(
        default=None,
        description="Detalle técnico adicional, o None.",
        examples=["Se esperaba un operador entre 'x' y '2'."],
    )
    module: str = Field(
        ...,
        description="Módulo que originó el error.",
        examples=["calculus"],
    )
    operation: str = Field(
        ...,
        description="Operación solicitada.",
        examples=["integrate"],
    )


class WarningItem(BaseModel):
    """
    Advertencia no bloqueante conforme a ME-009 sección 4.2.

    Attributes:
        code: Código de la advertencia.
        message: Mensaje orientado al usuario.
    """

    code: str = Field(
        ...,
        description="Código de la advertencia.",
        examples=["W-VER-01"],
    )
    message: str = Field(
        ...,
        description="Mensaje orientado al usuario.",
        examples=["No fue posible verificar el resultado mediante sustitución."],
    )


# ---------------------------------------------------------------------------
# Estructura uniforme de respuesta (ME-009 sección 4)
# ---------------------------------------------------------------------------


class BaseResponse(BaseModel):
    """
    Estructura base de toda respuesta del backend.

    Attributes:
        ok: True si la operación se completó, False en caso contrario.
        error: Detalle del error cuando ok es False, o None.
        warnings: Advertencias no bloqueantes emitidas por el motor.
        trace_id: Identificador único de la operación.
    """

    ok: bool = Field(
        ...,
        description="True si la operación se completó, False en caso contrario.",
    )
    error: ErrorDetail | None = Field(
        default=None,
        description="Detalle del error cuando ok es False, o None.",
    )
    warnings: list[WarningItem] = Field(
        default_factory=list,
        description="Advertencias no bloqueantes emitidas por el motor.",
    )
    trace_id: str = Field(
        ...,
        description="Identificador único de la operación.",
        examples=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
    )


class SuccessResponse(BaseResponse, Generic[DataT]):
    """
    Respuesta exitosa con datos específicos del endpoint.

    Attributes:
        ok: Siempre True en una respuesta exitosa.
        data: Datos de la operación.
        error: Siempre None en una respuesta exitosa.
    """

    ok: bool = Field(default=True, description="Siempre True en una respuesta exitosa.")
    data: DataT = Field(..., description="Datos de la operación.")
    error: None = Field(default=None, description="Siempre None en una respuesta exitosa.")


class ErrorResponse(BaseResponse):
    """
    Respuesta de error.

    Attributes:
        ok: Siempre False en una respuesta de error.
        data: Siempre None en una respuesta de error.
        error: Detalle del error (obligatorio).
    """

    ok: bool = Field(default=False, description="Siempre False en una respuesta de error.")
    data: None = Field(default=None, description="Siempre None en una respuesta de error.")
    error: ErrorDetail = Field(..., description="Detalle del error (obligatorio).")


# ---------------------------------------------------------------------------
# Modelos específicos de endpoints
# ---------------------------------------------------------------------------


class HealthData(BaseModel):
    """
    Datos del endpoint /api/v1/health conforme a ME-009 sección 6.1.

    Attributes:
        status: Estado del backend ("ok").
        version: Versión de la API.
    """

    status: str = Field(
        ...,
        description="Estado del backend.",
        examples=["ok"],
    )
    version: str = Field(
        ...,
        description="Versión de la API.",
        examples=["1.0.0"],
    )


class HealthResponse(SuccessResponse[HealthData]):
    """
    Respuesta del endpoint /api/v1/health.

    Attributes:
        data: Datos de estado del backend.
    """


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------


def build_success(
    data: Any,
    *,
    trace_id: str,
    warnings: list[WarningItem] | None = None,
) -> dict[str, Any]:
    """
    Construye una respuesta exitosa conforme a ME-009 sección 4.

    Args:
        data: Datos de la operación.
        trace_id: Identificador único de la operación.
        warnings: Advertencias no bloqueantes, o None.

    Returns:
        Diccionario con la estructura uniforme de respuesta exitosa.
    """
    return {
        "ok": True,
        "data": data,
        "error": None,
        "warnings": warnings or [],
        "trace_id": trace_id,
    }