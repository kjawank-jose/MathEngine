# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Endpoints del módulo de álgebra lineal.

Implementa:
- POST /api/v1/linear_algebra/determinant
- POST /api/v1/linear_algebra/inverse
- POST /api/v1/linear_algebra/solve_system

Conforme a ME-009 secciones 6.4 y 8.
"""

from __future__ import annotations

import uuid
from typing import Any

from fastapi import APIRouter

from app.engines.linear_algebra.determinant import determinant_matrix
from app.engines.linear_algebra.inverse import inverse_matrix
from app.engines.linear_algebra.solve_system import solve_linear_system
from app.schemas.common import build_success
from app.schemas.linear_algebra import (
    DeterminantRequest,
    DeterminantResponse,
    InverseRequest,
    InverseResponse,
    SolveSystemRequest,
    SolveSystemResponse,
)

# ---------------------------------------------------------------------------
# Router
# ---------------------------------------------------------------------------

router = APIRouter(prefix="/linear_algebra", tags=["Linear Algebra"])

# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------


@router.post(
    "/determinant",
    response_model=DeterminantResponse,
    summary="Calcula el determinante de una matriz",
    description=(
        "Calcula el determinante de una matriz cuadrada. "
        "Conforme a ME-009 sección 6.4."
    ),
)
async def determinant_endpoint(request: DeterminantRequest) -> dict[str, Any]:
    """
    Calcula el determinante de una matriz.

    Args:
        request: Solicitud con la matriz.

    Returns:
        Respuesta con el resultado y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = determinant_matrix(request.matrix)
    return build_success(data, trace_id=trace_id)


@router.post(
    "/inverse",
    response_model=InverseResponse,
    summary="Calcula la inversa de una matriz",
    description=(
        "Calcula la inversa de una matriz cuadrada no singular. "
        "Conforme a ME-009 sección 6.4."
    ),
)
async def inverse_endpoint(request: InverseRequest) -> dict[str, Any]:
    """
    Calcula la inversa de una matriz.

    Args:
        request: Solicitud con la matriz.

    Returns:
        Respuesta con el resultado y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = inverse_matrix(request.matrix)
    return build_success(data, trace_id=trace_id)


@router.post(
    "/solve_system",
    response_model=SolveSystemResponse,
    summary="Resuelve un sistema de ecuaciones lineales",
    description=(
        "Resuelve un sistema de ecuaciones lineales y devuelve las soluciones. "
        "Conforme a ME-009 sección 6.4."
    ),
)
async def solve_system_endpoint(request: SolveSystemRequest) -> dict[str, Any]:
    """
    Resuelve un sistema de ecuaciones lineales.

    Args:
        request: Solicitud con las ecuaciones y las variables.

    Returns:
        Respuesta con las soluciones y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = solve_linear_system(request.equations, request.variables)
    return build_success(data, trace_id=trace_id)
