# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Punto de entrada del backend de MathEngine.

Responsabilidades:
- Crear la aplicación FastAPI.
- Configurar CORS conforme a ME-009 sección 11.
- Registrar los manejadores globales de excepciones conforme a ME-009 sección 4
  y ME-010 sección 9.
- Montar el router de la versión 1 de la API bajo el prefijo configurado.

La lógica de negocio vive en `app/api/`, `app/services/` y `app/engines/`.
La configuración vive en `app/core/config.py`.
El manejo de errores vive en `app/core/errors.py`.
Los modelos de datos viven en `app/schemas/`.

Conforme a ME-007 sección 3 y ME-008 sección 5.
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from app.core.database import Base, engine
from app.models import history

from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.errors import (
    MathEngineError,
    global_exception_handler,
    math_engine_exception_handler,
    validation_exception_handler,
)

# ---------------------------------------------------------------------------
# Aplicación
# ---------------------------------------------------------------------------

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "Plataforma de resolución matemática y científica para ingeniería. "
        "Conforme a ME-009."
    ),
    docs_url="/api/docs",
    redoc_url=None,
    openapi_url="/api/openapi.json",
)
# Crear las tablas en la base de datos al iniciar

Base.metadata.create_all(bind=engine)

# ---------------------------------------------------------------------------
# CORS (ME-009 sección 11, ME-013 sección 8)
# ---------------------------------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


# ---------------------------------------------------------------------------
# Manejadores globales de excepciones (ME-009 sección 4, ME-010 sección 9)
# ---------------------------------------------------------------------------

# Los # type: ignore[arg-type] son necesarios por falsos positivos de
# Starlette: add_exception_handler acepta handlers específicos por tipo de
# excepción, pero su firma tipada exige Callable[[Request, Exception], ...].
app.add_exception_handler(
    MathEngineError,
    math_engine_exception_handler,  # type: ignore[arg-type]
)
app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler,  # type: ignore[arg-type]
)
app.add_exception_handler(Exception, global_exception_handler)


# ---------------------------------------------------------------------------
# Routers (ME-009 sección 6)
# ---------------------------------------------------------------------------

app.include_router(api_router, prefix=settings.api_prefix)
