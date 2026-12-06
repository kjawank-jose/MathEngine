# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Endpoints del historial de operaciones.

Conforme a ME-T03 (Historial y gestión de ejercicios).
"""

from __future__ import annotations

import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select, delete

from app.core.database import get_db
from app.models.history import HistoryItem
from app.schemas.history import HistoryCreateRequest, HistoryItemResponse, HistoryListResponse
from app.schemas.common import build_success

router = APIRouter(prefix="/history", tags=["History"])

# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------

@router.post(
    "",
    response_model=dict,
    summary="Guardar una operación en el historial",
    description="Guarda el resultado de una operación matemática para consultarla después.",
)
async def create_history(
    request: HistoryCreateRequest,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    trace_id = str(uuid.uuid4())
    
    # Crear el registro en la base de datos
    item = HistoryItem(
        trace_id=request.trace_id,
        module=request.module,
        operation=request.operation,
        input_str=request.input_str,
        result_str=request.result_str,
        steps_json=request.steps_json,
    )
    db.add(item)
    db.commit()
    db.refresh(item)

    data = HistoryItemResponse.model_validate(item).model_dump()
    return build_success(data, trace_id=trace_id)


@router.get(
    "",
    response_model=dict,
    summary="Listar el historial",
    description="Devuelve una lista de las operaciones guardadas, ordenadas por fecha descendente.",
)
async def list_history(
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    trace_id = str(uuid.uuid4())
    
    # Obtener total
    total = db.query(HistoryItem).count()
    
    # Obtener los items con paginación
    stmt = select(HistoryItem).order_by(HistoryItem.created_at.desc()).offset(skip).limit(limit)
    items_db = db.scalars(stmt).all()
    
    items = [HistoryItemResponse.model_validate(i) for i in items_db]
    data = HistoryListResponse(items=items, total=total).model_dump()

    return build_success(data, trace_id=trace_id)


@router.delete(
    "/{item_id}",
    response_model=dict,
    summary="Eliminar un elemento del historial",
)
async def delete_history_item(
    item_id: int,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    trace_id = str(uuid.uuid4())
    
    item = db.get(HistoryItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Elemento no encontrado")
        
    db.delete(item)
    db.commit()

    return build_success({"deleted": item_id}, trace_id=trace_id)


@router.delete(
    "",
    response_model=dict,
    summary="Borrar todo el historial",
)
async def clear_history(
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    trace_id = str(uuid.uuid4())
    
    stmt = delete(HistoryItem)
    db.execute(stmt)
    db.commit()

    return build_success({"message": "Historial borrado"}, trace_id=trace_id)