# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Endpoints del módulo de cálculo.

Implementa:
- POST /api/v1/calculus/differentiate
- POST /api/v1/calculus/limit
- POST /api/v1/calculus/integrate
- POST /api/v1/calculus/definite_integral

Conforme a ME-009 secciones 6.3 y 8.
"""

from __future__ import annotations

import uuid
from typing import Any

from fastapi import APIRouter

from app.engines.calculus.definite_integral import definite_integral_expression
from app.engines.calculus.differentiate import differentiate_expression
from app.engines.calculus.integrate import integrate_expression
from app.engines.calculus.limit import limit_expression
from app.schemas.calculus import (
    DefiniteIntegralRequest,
    DefiniteIntegralResponse,
    DifferentiateRequest,
    DifferentiateResponse,
    IntegrateRequest,
    IntegrateResponse,
    LimitRequest,
    LimitResponse,
)
from app.schemas.common import build_success

from app.engines.calculus.plot import generate_plot_data
from app.schemas.calculus import (
    # ... (mantén los que ya tienes)
    PlotRequest,
    PlotResponse,
)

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


@router.post(
    "/integrate",
    response_model=IntegrateResponse,
    summary="Calcula una integral indefinida",
    description=(
        "Calcula la integral indefinida de una expresión. "
        "Conforme a ME-009 sección 6.3."
    ),
)
async def integrate_endpoint(request: IntegrateRequest) -> dict[str, Any]:
    """
    Calcula una integral indefinida.

    Args:
        request: Solicitud con la expresión y la variable.

    Returns:
        Respuesta con el resultado y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = integrate_expression(
        request.expression,
        variable=request.variable,
    )
    return build_success(data, trace_id=trace_id)


@router.post(
    "/definite_integral",
    response_model=DefiniteIntegralResponse,
    summary="Calcula una integral definida",
    description=(
        "Calcula la integral definida de una expresión entre dos límites. "
        "Soporta integrales impropias con límites infinitos. "
        "Conforme a ME-009 sección 6.3."
    ),
)
async def definite_integral_endpoint(
    request: DefiniteIntegralRequest,
) -> dict[str, Any]:
    """
    Calcula una integral definida.

    Args:
        request: Solicitud con la expresión, variable y límites.

    Returns:
        Respuesta con el resultado y la verificación.
    """
    trace_id = str(uuid.uuid4())
    data = definite_integral_expression(
        request.expression,
        variable=request.variable,
        lower=request.lower,
        upper=request.upper,
    )
    return build_success(data, trace_id=trace_id)

@router.post(
    "/plot",
    response_model=PlotResponse,
    summary="Genera datos para graficar una expresión",
    description="Calcula una serie de puntos (x, y) para graficar una función.",
)
async def plot_endpoint(request: PlotRequest) -> dict[str, Any]:
    trace_id = str(uuid.uuid4())
    data = generate_plot_data(
        expression=request.expression,
        variable=request.variable,
        min_x=request.min_x,
        max_x=request.max_x,
        is_periodic=request.is_periodic,
        period_start=request.period_start,
        period_end=request.period_end,
    )
    return build_success(data, trace_id=trace_id)


