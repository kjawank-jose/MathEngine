# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Endpoints para Transformadas matemáticas (ME-M08).
"""

from __future__ import annotations

import uuid
from typing import Any

from fastapi import APIRouter

from app.engines.transforms.laplace import laplace_transform_expression
from app.schemas.transforms import LaplaceRequest, LaplaceResponse
from app.schemas.common import build_success

router = APIRouter(prefix="/transforms", tags=["Transforms"])

@router.post(
    "/laplace",
    response_model=LaplaceResponse,
    summary="Calcula la Transformada de Laplace (directa o inversa)",
    description="Calcula la transformada de Laplace de una función en el dominio del tiempo o frecuencia.",
)
async def laplace_endpoint(request: LaplaceRequest) -> dict[str, Any]:
    trace_id = str(uuid.uuid4())
    data = laplace_transform_expression(
        request.expression,
        time_var=request.time_variable,
        freq_var=request.freq_variable,
        inverse=request.inverse,
    )
    return build_success(data, trace_id=trace_id)