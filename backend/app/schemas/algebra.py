# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Modelos de datos del módulo de álgebra.

Define las estructuras de request y response para los endpoints:
- POST /api/v1/algebra/simplify
- POST /api/v1/algebra/factor
- POST /api/v1/algebra/expand
- POST /api/v1/algebra/solve

Conforme a ME-009 secciones 6.2 y 8.
"""

from __future__ import annotations

from pydantic import BaseModel, Field

from app.schemas.common import SuccessResponse

# ---------------------------------------------------------------------------
# Modelos de request
# ---------------------------------------------------------------------------


class SimplifyRequest(BaseModel):
    """Solicitud del endpoint /algebra/simplify."""

    expression: str = Field(
        ...,
        description="Expresión algebraica a simplificar.",
        examples=["(x^2 - 1) / (x - 1)"],
        min_length=1,
        max_length=1000,
    )
    variable: str | None = Field(
        default=None,
        description="Variable principal (opcional).",
        examples=["x"],
    )


class FactorRequest(BaseModel):
    """Solicitud del endpoint /algebra/factor."""

    expression: str = Field(
        ...,
        description="Expresión algebraica a factorizar.",
        examples=["x^2 - 5*x + 6"],
        min_length=1,
        max_length=1000,
    )
    variable: str | None = Field(
        default=None,
        description="Variable principal (opcional).",
        examples=["x"],
    )


class ExpandRequest(BaseModel):
    """Solicitud del endpoint /algebra/expand."""

    expression: str = Field(
        ...,
        description="Expresión algebraica a expandir.",
        examples=["(x + 1)^3"],
        min_length=1,
        max_length=1000,
    )
    variable: str | None = Field(
        default=None,
        description="Variable principal (opcional).",
        examples=["x"],
    )


class SolveRequest(BaseModel):
    """Solicitud del endpoint /algebra/solve."""

    equation: str = Field(
        ...,
        description="Ecuación algebraica (debe incluir el signo '=').",
        examples=["x^2 - 5*x + 6 = 0"],
        min_length=1,
        max_length=1000,
    )
    variable: str = Field(
        default="x",
        description="Variable a despejar.",
        examples=["x"],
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
        examples=["Simplificar la expresión usando reglas algebraicas."],
    )
    expression: str = Field(
        ...,
        description="Expresión matemática del paso.",
        examples=["x + 1"],
    )


class VerificationData(BaseModel):
    """Resultado de la verificación del cálculo."""

    method: str = Field(
        ...,
        description="Método de verificación aplicado.",
        examples=["substitution"],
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


class SimplifyData(BaseModel):
    """Resultado del endpoint /algebra/simplify."""

    input: str = Field(..., description="Expresión original.")
    result: str = Field(..., description="Resultado simplificado.")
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


class FactorData(BaseModel):
    """Resultado del endpoint /algebra/factor."""

    input: str = Field(..., description="Expresión original.")
    result: str = Field(..., description="Resultado factorizado.")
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


class ExpandData(BaseModel):
    """Resultado del endpoint /algebra/expand."""

    input: str = Field(..., description="Expresión original.")
    result: str = Field(..., description="Resultado expandido.")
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


class SolveData(BaseModel):
    """Resultado del endpoint /algebra/solve."""

    input: str = Field(..., description="Ecuación original.")
    variable: str = Field(..., description="Variable despejada.")
    solutions: list[str] = Field(..., description="Lista de soluciones.")
    solutions_latex: list[str] = Field(
        ...,
        description="Lista de soluciones en LaTeX.",
    )
    solution_type: str = Field(
        ...,
        description="Tipo de solución: unique, multiple o none.",
        examples=["multiple"],
    )
    exact: bool = Field(..., description="Indica si las soluciones son exactas.")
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


class SimplifyResponse(SuccessResponse[SimplifyData]):
    """Respuesta del endpoint /algebra/simplify."""


class FactorResponse(SuccessResponse[FactorData]):
    """Respuesta del endpoint /algebra/factor."""


class ExpandResponse(SuccessResponse[ExpandData]):
    """Respuesta del endpoint /algebra/expand."""


class SolveResponse(SuccessResponse[SolveData]):
    """Respuesta del endpoint /algebra/solve."""
