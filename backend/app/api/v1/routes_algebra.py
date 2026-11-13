# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Endpoints del módulo de álgebra.

Implementa:
- POST /api/v1/algebra/simplify
- POST /api/v1/algebra/factor
- POST /api/v1/algebra/expand
- POST /api/v1/algebra/solve

Conforme a ME-009 secciones 6.2 y 8.
"""

from __future__ import annotations

import uuid
from typing import Any

from fastapi import APIRouter

from app.engines.algebra.expand import expand_expression
from app.engines.algebra.factor import factor_expression
from app.engines.algebra.simplify import simplify_expression
from app.engines.algebra.solve import solve_equation
from app.schemas.algebra import (
    ExpandRequest,
    ExpandResponse,
    FactorRequest,
    FactorResponse,
    SimplifyRequest,
    SimplifyResponse,
    SolveRequest,
    SolveResponse,
)
from app.schemas.common import build_success

# ---------------------------------------------------------------------------
# Router
# ---------------------------------------------------------------------------

router = APIRouter(prefix="/algebra", tags=["Algebra"])

# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------


@router.post(
    "/simplify",
    response_model=SimplifyResponse,
    summary="Simplifica una expresión algebraica",
    description=(
        "Simplifica una expresión algebraica usando reglas simbólicas. "
        "Conforme a ME-009 sección 6.2."
    ),
)
async def simplify_endpoint(request: SimplifyRequest) -> dict[str, Any]:
    """
    Simplifica una expresión algebraica.

    Args:
        request: Solicitud con la expresión a simplificar.

    Returns:
        Respuesta con el resultado y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = simplify_expression(request.expression, variable=request.variable)
    return build_success(data, trace_id=trace_id)


@router.post(
    "/factor",
    response_model=FactorResponse,
    summary="Factoriza una expresión algebraica",
    description=(
        "Factoriza una expresión algebraica usando reglas simbólicas. "
        "Conforme a ME-009 sección 6.2."
    ),
)
async def factor_endpoint(request: FactorRequest) -> dict[str, Any]:
    """
    Factoriza una expresión algebraica.

    Args:
        request: Solicitud con la expresión a factorizar.

    Returns:
        Respuesta con el resultado y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = factor_expression(request.expression, variable=request.variable)
    return build_success(data, trace_id=trace_id)


@router.post(
    "/expand",
    response_model=ExpandResponse,
    summary="Expande una expresión algebraica",
    description=(
        "Expande una expresión algebraica usando reglas simbólicas. "
        "Conforme a ME-009 sección 6.2."
    ),
)
async def expand_endpoint(request: ExpandRequest) -> dict[str, Any]:
    """
    Expande una expresión algebraica.

    Args:
        request: Solicitud con la expresión a expandir.

    Returns:
        Respuesta con el resultado y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = expand_expression(request.expression, variable=request.variable)
    return build_success(data, trace_id=trace_id)


@router.post(
    "/solve",
    response_model=SolveResponse,
    summary="Resuelve una ecuación algebraica",
    description=(
        "Resuelve una ecuación algebraica y devuelve las soluciones. "
        "Conforme a ME-009 sección 6.2."
    ),
)
async def solve_endpoint(request: SolveRequest) -> dict[str, Any]:
    """
    Resuelve una ecuación algebraica.

    Args:
        request: Solicitud con la ecuación a resolver.

    Returns:
        Respuesta con las soluciones y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = solve_equation(request.equation, variable=request.variable)
    return build_success(data, trace_id=trace_id)
