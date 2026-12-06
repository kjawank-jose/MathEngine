# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import JSON, Column, DateTime, Integer, String

from app.core.database import Base


class HistoryItem(Base):
    """
    Representa una operación matemática guardada en el historial.
    """
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    trace_id = Column(String, index=True, nullable=False)
    module = Column(String, index=True, nullable=False)      # ej. "algebra"
    operation = Column(String, index=True, nullable=False)   # ej. "simplify"
    input_str = Column(String, nullable=False)               # La expresión original
    result_str = Column(String, nullable=False)              # El resultado final
    steps_json = Column(JSON, nullable=True)                 # Los pasos (guardados como JSON)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )