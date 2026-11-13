# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Endpoints del módulo de cálculo diferencial.

Implementa:
- POST /api/v1/calculus/differentiate
- POST /api/v1/calculus/limit

Conforme a ME-009 secciones 6.3 y 8.
"""

from __future__ import annotations

import uuid
from typing import Any

from fastapi import APIRouter

from app.engines.calculus.differentiate import differentiate_expression
from app.engines.calculus.limit import limit_expression
from app.schemas.calculus import (
    DifferentiateRequest,
    DifferentiateResponse,
    LimitRequest,
    LimitResponse,
)
from app.schemas.common import build_success

# ---------------------------------------------------------------------------
# Router
# ---------------------------------------------------------------------------

router = APIRouter(prefix="/calculus", tags=["Calculus"])

# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------


@router.post(
    "/differentiate",
    response_model=DifferentiateResponse,
    summary="Deriva una expresión",
    description=(
        "Calcula la derivada de una expresión respecto de una variable. "
        "Soporta derivadas de orden superior. Conforme a ME-009 sección 6.3."
    ),
)
async def differentiate_endpoint(request: DifferentiateRequest) -> dict[str, Any]:
    """
    Deriva una expresión.

    Args:
        request: Solicitud con la expresión, variable y orden.

    Returns:
        Respuesta con el resultado y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = differentiate_expression(
        request.expression,
        variable=request.variable,
        order=request.order,
    )
    return build_success(data, trace_id=trace_id)


@router.post(
    "/limit",
    response_model=LimitResponse,
    summary="Calcula un límite",
    description=(
        "Calcula el límite de una expresión en un punto. "
        "Conforme a ME-009 sección 6.3."
    ),
)
async def limit_endpoint(request: LimitRequest) -> dict[str, Any]:
    """
    Calcula un límite.

    Args:
        request: Solicitud con la expresión, variable, punto y dirección.

    Returns:
        Respuesta con el resultado y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = limit_expression(
        request.expression,
        variable=request.variable,
        point=request.point,
        direction=request.direction,
    )
    return build_success(data, trace_id=trace_id)
