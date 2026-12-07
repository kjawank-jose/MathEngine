# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Modelos de datos para Transformadas (Laplace, Fourier).
Conforme a ME-M08 y ME-009.
"""

from __future__ import annotations

from pydantic import BaseModel, Field
from app.schemas.common import SuccessResponse
from app.schemas.algebra import StepData, VerificationData

# ---------------------------------------------------------------------------
# Request
# ---------------------------------------------------------------------------

class LaplaceRequest(BaseModel):
    """Solicitud para calcular una Transformada de Laplace."""
    expression: str = Field(
        ...,
        description="Expresión a transformar (ej. exp(-2*t), 1/(s^2 + 1)).",
        examples=["exp(-2*t)"],
        min_length=1,
        max_length=500,
    )
    time_variable: str = Field(default="t", description="Variable de tiempo.", max_length=1)
    freq_variable: str = Field(default="s", description="Variable de frecuencia.", max_length=1)
    inverse: bool = Field(
        default=False, 
        description="Si es True, calcula la transformada inversa."
    )


# ---------------------------------------------------------------------------
# Response Data
# ---------------------------------------------------------------------------

class LaplaceData(BaseModel):
    """Resultado de una Transformada de Laplace."""
    input: str = Field(..., description="Expresión original.")
    time_variable: str = Field(..., description="Variable de tiempo.")
    freq_variable: str = Field(..., description="Variable de frecuencia.")
    inverse: bool = Field(..., description="Indica si fue inversa.")
    result: str = Field(..., description="Resultado como cadena.")
    result_latex: str = Field(..., description="Resultado en LaTeX.")
    exact: bool = Field(..., description="Indica si el resultado es exacto.")
    steps: list[StepData] = Field(default_factory=list, description="Pasos de resolución.")
    verification: VerificationData = Field(..., description="Resultado de la verificación.")


class LaplaceResponse(SuccessResponse[LaplaceData]):
    """Respuesta del endpoint /transforms/laplace."""

    # ---------------------------------------------------------------------------
# Request: Fourier Transform
# ---------------------------------------------------------------------------

class FourierRequest(BaseModel):
    """Solicitud para calcular una Transformada de Fourier."""
    expression: str = Field(..., description="Expresión a transformar.", examples=["exp(-t^2)"])
    time_variable: str = Field(default="t", description="Variable de tiempo.", max_length=1)
    freq_variable: str = Field(default="s", description="Variable de frecuencia.", max_length=1)
    inverse: bool = Field(default=False, description="Si es True, calcula la transformada inversa.")


class FourierData(BaseModel):
    """Resultado de una Transformada de Fourier."""
    input: str
    time_variable: str
    freq_variable: str
    inverse: bool
    result: str
    result_latex: str
    exact: bool
    steps: list[StepData] = Field(default_factory=list)
    verification: VerificationData


class FourierResponse(SuccessResponse[FourierData]):
    """Respuesta del endpoint /transforms/fourier."""


# ---------------------------------------------------------------------------
# Request: Fourier Series
# ---------------------------------------------------------------------------

class FourierSeriesRequest(BaseModel):
    """Solicitud para calcular una Serie de Fourier."""
    expression: str = Field(..., description="Expresión a expandir.", examples=["x^2"])
    variable: str = Field(default="x", description="Variable independiente.", max_length=1)
    lower: str = Field(default="-pi", description="Límite inferior del intervalo.", max_length=20)
    upper: str = Field(default="pi", description="Límite superior del intervalo.", max_length=20)


class FourierSeriesData(BaseModel):
    """Resultado de una Serie de Fourier."""
    input: str
    variable: str
    lower: str
    upper: str
    result: str
    result_latex: str
    exact: bool
    steps: list[StepData] = Field(default_factory=list)
    verification: VerificationData


class FourierSeriesResponse(SuccessResponse[FourierSeriesData]):
    """Respuesta del endpoint /transforms/fourier_series."""

class FourierSeriesRequest(BaseModel):
    """Solicitud para calcular una Serie de Fourier."""
    expression: str = Field(..., description="Expresión a expandir.", examples=["x^2"])
    variable: str = Field(default="x", description="Variable independiente.", max_length=1)
    lower: str = Field(default="-pi", description="Límite inferior del intervalo.", max_length=20)
    upper: str = Field(default="pi", description="Límite superior del intervalo.", max_length=20)
    n_terms: int = Field(default=5, ge=1, le=20, description="Número de términos (1 a 20).")