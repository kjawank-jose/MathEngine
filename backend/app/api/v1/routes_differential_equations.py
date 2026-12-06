# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Endpoints para Ecuaciones Diferenciales.
Conforme a ME-M05 y ME-009.
"""

from __future__ import annotations

import uuid
from typing import Any

from fastapi import APIRouter

from app.engines.differential_equations.solve_ode import solve_ode_expression
from app.schemas.differential_equations import OdeRequest, OdeResponse
from app.schemas.common import build_success

router = APIRouter(prefix="/differential_equations", tags=["Differential Equations"])

@router.post(
    "/solve",
    response_model=OdeResponse,
    summary="Resuelve una Ecuación Diferencial Ordinaria",
    description="Resuelve una EDO de primer o segundo orden simbólicamente.",
)
async def solve_ode_endpoint(request: OdeRequest) -> dict[str, Any]:
    trace_id = str(uuid.uuid4())
    data = solve_ode_expression(
        request.equation,
        function_name=request.function,
        variable_name=request.variable,
    )
    return build_success(data, trace_id=trace_id)