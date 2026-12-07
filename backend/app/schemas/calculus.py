# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Modelos de datos del módulo de cálculo.

Define las estructuras de request y response para los endpoints:
- POST /api/v1/calculus/differentiate
- POST /api/v1/calculus/limit
- POST /api/v1/calculus/integrate
- POST /api/v1/calculus/definite_integral

Conforme a ME-009 secciones 6.3 y 8.
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.common import SuccessResponse

# ---------------------------------------------------------------------------
# Modelos de request
# ---------------------------------------------------------------------------


class DifferentiateRequest(BaseModel):
    """Solicitud del endpoint /calculus/differentiate."""

    expression: str = Field(
        ...,
        description="Expresión a derivar.",
        examples=["x^3 + 2*x"],
        min_length=1,
        max_length=1000,
    )
    variable: str = Field(
        default="x",
        description="Variable de derivación.",
        examples=["x"],
        min_length=1,
        max_length=1,
    )
    order: int = Field(
        default=1,
        description="Orden de la derivada (1 = primera derivada).",
        examples=[1],
        ge=1,
        le=10,
    )


class LimitRequest(BaseModel):
    """Solicitud del endpoint /calculus/limit."""

    expression: str = Field(
        ...,
        description="Expresión de la que se calcula el límite.",
        examples=["sin(x)/x"],
        min_length=1,
        max_length=1000,
    )
    variable: str = Field(
        default="x",
        description="Variable del límite.",
        examples=["x"],
        min_length=1,
        max_length=1,
    )
    point: str = Field(
        default="0",
        description="Punto al que tiende la variable (número, 'oo', '-oo').",
        examples=["0", "oo", "-oo", "3"],
        min_length=1,
        max_length=50,
    )
    direction: Literal["+", "-", "+-"] = Field(
        default="+-",
        description="Dirección del límite: '+', '-', '+-'.",
        examples=["+-"],
    )


class IntegrateRequest(BaseModel):
    """Solicitud del endpoint /calculus/integrate."""

    expression: str = Field(
        ...,
        description="Expresión a integrar.",
        examples=["x^2"],
        min_length=1,
        max_length=1000,
    )
    variable: str = Field(
        default="x",
        description="Variable de integración.",
        examples=["x"],
        min_length=1,
        max_length=1,
    )


class DefiniteIntegralRequest(BaseModel):
    """Solicitud del endpoint /calculus/definite_integral."""

    expression: str = Field(
        ...,
        description="Expresión a integrar.",
        examples=["x^2"],
        min_length=1,
        max_length=1000,
    )
    variable: str = Field(
        default="x",
        description="Variable de integración.",
        examples=["x"],
        min_length=1,
        max_length=1,
    )
    lower: str = Field(
        default="0",
        description="Límite inferior (número, '-oo' para impropias).",
        examples=["0", "-oo"],
        min_length=1,
        max_length=50,
    )
    upper: str = Field(
        default="1",
        description="Límite superior (número, 'oo' para impropias).",
        examples=["1", "oo"],
        min_length=1,
        max_length=50,
    )


# ---------------------------------------------------------------------------
# Modelos de respuesta
# ---------------------------------------------------------------------------


class StepData(BaseModel):
    """Un paso de resolución."""

    index: int = Field(..., description="Número del paso.", examples=[1])
    description: str = Field(
        ...,
        description="Descripción del paso.",
        examples=["Derivar la expresión respecto de 'x' usando reglas de derivación."],
    )
    expression: str = Field(
        ...,
        description="Expresión matemática del paso.",
        examples=["3*x**2 + 2"],
    )


class VerificationData(BaseModel):
    """Resultado de la verificación del cálculo."""

    method: str = Field(
        ...,
        description="Método de verificación aplicado.",
        examples=["integrate", "numeric", "differentiate", "antiderivative"],
    )
    passed: bool = Field(
        ...,
        description="Indica si la verificación fue exitosa.",
        examples=[True],
    )
    details: str | None = Field(
        default=None,
        description="Detalle adicional o None.",
    )


class DifferentiateData(BaseModel):
    """Resultado del endpoint /calculus/differentiate."""

    input: str = Field(..., description="Expresión original.")
    variable: str = Field(..., description="Variable de derivación.")
    order: int = Field(..., description="Orden de la derivada.")
    result: str = Field(..., description="Derivada como cadena.")
    result_latex: str = Field(..., description="Derivada en LaTeX.")
    exact: bool = Field(..., description="Indica si el resultado es exacto.")
    steps: list[StepData] = Field(
        default_factory=list,
        description="Pasos de resolución.",
    )
    verification: VerificationData = Field(
        ...,
        description="Resultado de la verificación.",
    )


class LimitData(BaseModel):
    """Resultado del endpoint /calculus/limit."""

    input: str = Field(..., description="Expresión original.")
    variable: str = Field(..., description="Variable del límite.")
    point: str = Field(..., description="Punto al que tiende la variable.")
    direction: str = Field(..., description="Dirección del límite.")
    result: str = Field(..., description="Resultado del límite como cadena.")
    result_latex: str = Field(..., description="Resultado en LaTeX.")
    exact: bool = Field(..., description="Indica si el resultado es exacto.")
    steps: list[StepData] = Field(
        default_factory=list,
        description="Pasos de resolución.",
    )
    verification: VerificationData = Field(
        ...,
        description="Resultado de la verificación.",
    )


class IntegrateData(BaseModel):
    """Resultado del endpoint /calculus/integrate."""

    input: str = Field(..., description="Expresión original.")
    variable: str = Field(..., description="Variable de integración.")
    type: str = Field(
        default="indefinite",
        description="Tipo de integral (siempre 'indefinite').",
    )
    result: str = Field(..., description="Integral como cadena (incluye + C).")
    result_latex: str = Field(..., description="Integral en LaTeX.")
    exact: bool = Field(..., description="Indica si el resultado es exacto.")
    steps: list[StepData] = Field(
        default_factory=list,
        description="Pasos de resolución.",
    )
    verification: VerificationData = Field(
        ...,
        description="Resultado de la verificación.",
    )


class DefiniteIntegralData(BaseModel):
    """Resultado del endpoint /calculus/definite_integral."""

    input: str = Field(..., description="Expresión original.")
    variable: str = Field(..., description="Variable de integración.")
    type: str = Field(
        default="definite",
        description="Tipo de integral (siempre 'definite').",
    )
    lower: str = Field(..., description="Límite inferior.")
    upper: str = Field(..., description="Límite superior.")
    result: str = Field(..., description="Resultado como cadena.")
    result_latex: str = Field(..., description="Resultado en LaTeX.")
    exact: bool = Field(..., description="Indica si el resultado es exacto.")
    steps: list[StepData] = Field(
        default_factory=list,
        description="Pasos de resolución.",
    )
    verification: VerificationData = Field(
        ...,
        description="Resultado de la verificación.",
    )


# ---------------------------------------------------------------------------
# Respuestas tipadas
# ---------------------------------------------------------------------------


class DifferentiateResponse(SuccessResponse[DifferentiateData]):
    """Respuesta del endpoint /calculus/differentiate."""


class LimitResponse(SuccessResponse[LimitData]):
    """Respuesta del endpoint /calculus/limit."""


class IntegrateResponse(SuccessResponse[IntegrateData]):
    """Respuesta del endpoint /calculus/integrate."""


class DefiniteIntegralResponse(SuccessResponse[DefiniteIntegralData]):
    """Respuesta del endpoint /calculus/definite_integral."""

class PlotRequest(BaseModel):
    """Solicitud del endpoint /calculus/plot."""
    expression: str = Field(..., description="Expresión a graficar.", examples=["x^2"])
    variable: str = Field(default="x", description="Variable independiente.", examples=["x"])
    min_x: float = Field(default=-10.0, description="Límite inferior del eje X.")
    max_x: float = Field(default=10.0, description="Límite superior del eje X.")

    is_periodic: bool = Field(default=False, description="Si es True, repite la función.")
    period_start: float = Field(default=-3.141592653589793, description="Inicio del periodo.")
    period_end: float = Field(default=3.141592653589793, description="Fin del periodo.")


class PlotData(BaseModel):
    """Datos de la gráfica."""
    x: list[float] = Field(..., description="Valores del eje X.")
    y: list[float] = Field(..., description="Valores del eje Y.")


class PlotResponse(SuccessResponse[PlotData]):
    """Respuesta del endpoint /calculus/plot."""
