# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Modelos de datos del módulo de álgebra lineal.

Define las estructuras de request y response para los endpoints:
- POST /api/v1/linear_algebra/determinant
- POST /api/v1/linear_algebra/inverse
- POST /api/v1/linear_algebra/solve_system

Conforme a ME-009 secciones 6.4 y 8.
"""

from __future__ import annotations

from pydantic import BaseModel, Field

from app.schemas.common import SuccessResponse

# ---------------------------------------------------------------------------
# Modelos de request
# ---------------------------------------------------------------------------


class DeterminantRequest(BaseModel):
    """Solicitud del endpoint /linear_algebra/determinant."""

    matrix: list[list[int | float | str]] = Field(
        ...,
        description="Matriz cuadrada representada como lista de listas.",
        examples=[[[1, 2], [3, 4]]],
    )


class InverseRequest(BaseModel):
    """Solicitud del endpoint /linear_algebra/inverse."""

    matrix: list[list[int | float | str]] = Field(
        ...,
        description="Matriz cuadrada representada como lista de listas.",
        examples=[[[1, 2], [3, 4]]],
    )


class SolveSystemRequest(BaseModel):
    """Solicitud del endpoint /linear_algebra/solve_system."""

    equations: list[str] = Field(
        ...,
        description="Lista de ecuaciones en formato string (cada una con '=').",
        examples=[["x + y = 3", "x - y = 1"]],
        min_length=1,
        max_length=10,
    )
    variables: list[str] = Field(
        ...,
        description="Lista de variables a despejar.",
        examples=[["x", "y"]],
        min_length=1,
        max_length=10,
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
        examples=["Calcular el determinante de una matriz de 2x2."],
    )
    expression: str = Field(
        ...,
        description="Expresión matemática del paso.",
        examples=["-2"],
    )


class VerificationData(BaseModel):
    """Resultado de la verificación del cálculo."""

    method: str = Field(
        ...,
        description="Método de verificación aplicado.",
        examples=["alternative", "multiply", "substitution"],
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


class DeterminantData(BaseModel):
    """Resultado del endpoint /linear_algebra/determinant."""

    input: list[list[int | float | str]] = Field(
        ...,
        description="Matriz original.",
    )
    size: int = Field(..., description="Dimensión de la matriz.")
    result: str = Field(..., description="Determinante como cadena.")
    result_latex: str = Field(..., description="Determinante en LaTeX.")
    exact: bool = Field(..., description="Indica si el resultado es exacto.")
    steps: list[StepData] = Field(
        default_factory=list,
        description="Pasos de resolución.",
    )
    verification: VerificationData = Field(
        ...,
        description="Resultado de la verificación.",
    )


class InverseData(BaseModel):
    """Resultado del endpoint /linear_algebra/inverse."""

    input: list[list[int | float | str]] = Field(
        ...,
        description="Matriz original.",
    )
    size: int = Field(..., description="Dimensión de la matriz.")
    result: list[list[str]] = Field(
        ...,
        description="Matriz inversa como lista de listas de strings.",
    )
    result_latex: str = Field(..., description="Matriz inversa en LaTeX.")
    exact: bool = Field(..., description="Indica si el resultado es exacto.")
    steps: list[StepData] = Field(
        default_factory=list,
        description="Pasos de resolución.",
    )
    verification: VerificationData = Field(
        ...,
        description="Resultado de la verificación.",
    )


class SolveSystemData(BaseModel):
    """Resultado del endpoint /linear_algebra/solve_system."""

    input: list[str] = Field(..., description="Ecuaciones originales.")
    variables: list[str] = Field(..., description="Variables del sistema.")
    size: int = Field(..., description="Número de ecuaciones.")
    solutions: dict[str, str] = Field(
        ...,
        description="Diccionario {variable: valor} con las soluciones.",
        examples=[{"x": "2", "y": "1"}],
    )
    solution_type: str = Field(
        ...,
        description="Tipo de solución: unique, multiple o none.",
        examples=["unique"],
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


class DeterminantResponse(SuccessResponse[DeterminantData]):
    """Respuesta del endpoint /linear_algebra/determinant."""


class InverseResponse(SuccessResponse[InverseData]):
    """Respuesta del endpoint /linear_algebra/inverse."""


class SolveSystemResponse(SuccessResponse[SolveSystemData]):
    """Respuesta del endpoint /linear_algebra/solve_system."""
