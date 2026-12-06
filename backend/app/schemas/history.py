# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Modelos de datos para el historial de operaciones.

Conforme a ME-T03 (Historial y gestión de ejercicios) y ME-009.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Modelos de entrada (Request)
# ---------------------------------------------------------------------------

class HistoryCreateRequest(BaseModel):
    """Datos para guardar una operación en el historial."""
    
    trace_id: str = Field(..., description="ID único de la operación original.")
    module: str = Field(..., description="Módulo utilizado (ej. algebra, calculus).")
    operation: str = Field(..., description="Operación realizada (ej. simplify, integrate).")
    input_str: str = Field(..., description="Expresión original introducida por el usuario.")
    result_str: str = Field(..., description="Resultado final obtenido.")
    steps_json: list[dict[str, Any]] | None = Field(
        default=None, 
        description="Pasos de resolución (opcional)."
    )


# ---------------------------------------------------------------------------
# Modelos de salida (Response)
# ---------------------------------------------------------------------------

class HistoryItemResponse(BaseModel):
    """Un elemento del historial devuelto al frontend."""
    
    id: int
    trace_id: str
    module: str
    operation: str
    input_str: str
    result_str: str
    steps_json: list[dict[str, Any]] | None = None
    created_at: datetime

    # Permite que Pydantic lea objetos de SQLAlchemy
    model_config = {"from_attributes": True}


class HistoryListResponse(BaseModel):
    """Lista de elementos del historial."""
    
    items: list[HistoryItemResponse]
    total: int