# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Modelos de datos para Ecuaciones Diferenciales.
Conforme a ME-M05 y ME-009.
"""

from __future__ import annotations

from pydantic import BaseModel, Field
from app.schemas.common import SuccessResponse
from app.schemas.algebra import StepData, VerificationData

# ---------------------------------------------------------------------------
# Request
# ---------------------------------------------------------------------------

class OdeRequest(BaseModel):
    """Solicitud para resolver una EDO."""
    equation: str = Field(
        ...,
        description="Ecuación diferencial (ej. y' + y = x, y'' - 3y' + 2y = 0)",
        examples=["y' + y = x"],
        min_length=1,
        max_length=500,
    )
    function: str = Field(
        default="y",
        description="Nombre de la función incógnita.",
        examples=["y"],
        max_length=1,
    )
    variable: str = Field(
        default="x",
        description="Variable independiente.",
        examples=["x"],
        max_length=1,
    )


# ---------------------------------------------------------------------------
# Response Data
# ---------------------------------------------------------------------------

class OdeData(BaseModel):
    """Resultado de una EDO."""
    input: str = Field(..., description="Ecuación original.")
    function: str = Field(..., description="Función incógnita.")
    variable: str = Field(..., description="Variable independiente.")
    result: str = Field(..., description="Solución como cadena.")
    result_latex: str = Field(..., description="Solución en LaTeX.")
    exact: bool = Field(..., description="Indica si la solución es exacta.")
    steps: list[StepData] = Field(default_factory=list, description="Pasos de resolución.")
    verification: VerificationData = Field(..., description="Resultado de la verificación.")


class OdeResponse(SuccessResponse[OdeData]):
    """Respuesta del endpoint /differential_equations/solve."""