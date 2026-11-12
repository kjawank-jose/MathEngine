# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Endpoints de estado del backend de MathEngine.

Implementa:
- GET /health: verifica que el backend está disponible.

Conforme a ME-009 sección 6.1.
"""

from __future__ import annotations

import uuid
from typing import Any

from fastapi import APIRouter

from app.core.config import settings
from app.schemas.common import HealthData, HealthResponse, build_success

router = APIRouter(tags=["Health"])


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Verifica que el backend está disponible",
    description=(
        "Devuelve el estado del backend y la versión actual de la API. "
        "Conforme a ME-009 sección 6.1."
    ),
    responses={
        200: {
            "description": "Backend disponible.",
            "content": {
                "application/json": {
                    "example": {
                        "ok": True,
                        "data": {"status": "ok", "version": "1.0.0"},
                        "error": None,
                        "warnings": [],
                        "trace_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
                    }
                }
            },
        }
    },
)
async def health() -> dict[str, Any]:
    """
    Verifica que el backend está disponible.

    Conforme a ME-009 sección 6.1.

    Returns:
        Diccionario con la estructura uniforme de respuesta exitosa.
    """
    trace_id = str(uuid.uuid4())
    data = HealthData(status="ok", version=settings.app_version)
    return build_success(data.model_dump(), trace_id=trace_id)
