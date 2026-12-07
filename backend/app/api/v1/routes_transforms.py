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

from app.engines.transforms.laplace import laplace_transform_expression
from app.engines.transforms.fourier import fourier_transform_expression, fourier_series_expression
from app.schemas.transforms import (
    LaplaceRequest,
    LaplaceResponse,
    FourierRequest,
    FourierResponse,
    FourierSeriesRequest,
    FourierSeriesResponse,
)

router = APIRouter(prefix="/transforms", tags=["Transforms"])

@router.post(
    "/fourier",
    response_model=FourierResponse,
    summary="Calcula la Transformada de Fourier (directa o inversa)",
    description="Calcula la transformada de Fourier de una función.",
)
async def fourier_endpoint(request: FourierRequest) -> dict[str, Any]:
    trace_id = str(uuid.uuid4())
    data = fourier_transform_expression(
        request.expression,
        time_var=request.time_variable,
        freq_var=request.freq_variable,
        inverse=request.inverse,
    )
    return build_success(data, trace_id=trace_id)


@router.post(
    "/fourier_series",
    response_model=FourierSeriesResponse,
    summary="Calcula la Serie de Fourier",
    description="Expande una función en su Serie de Fourier en un intervalo dado.",
)
async def fourier_series_endpoint(request: FourierSeriesRequest) -> dict[str, Any]:
    trace_id = str(uuid.uuid4())
    data = fourier_series_expression(
        request.expression,
        variable=request.variable,
        lower=request.lower,
        upper=request.upper,
    )
    return build_success(data, trace_id=trace_id)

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

@router.post(
    "/fourier_series",
    response_model=FourierSeriesResponse,
    summary="Calcula la Serie de Fourier",
    description="Expande una función en su Serie de Fourier en un intervalo dado.",
)
async def fourier_series_endpoint(request: FourierSeriesRequest) -> dict[str, Any]:
    trace_id = str(uuid.uuid4())
    data = fourier_series_expression(
        request.expression,
        variable=request.variable,
        lower=request.lower,
        upper=request.upper,
        n_terms=request.n_terms,  # <--- Añadir esta línea
    )
    return build_success(data, trace_id=trace_id)

