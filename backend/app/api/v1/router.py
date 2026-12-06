# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Router principal de la versión 1 de la API de MathEngine.

Agrupa los routers de los distintos módulos y los expone bajo el prefijo
configurado en `settings.api_prefix` (por defecto `/api/v1`).

Conforme a ME-009 sección 3 (versionado) y sección 6 (catálogo de endpoints).
"""

from __future__ import annotations

from fastapi import APIRouter

from app.api.v1 import (
    routes_algebra,
    routes_calculus,
    routes_health,
    routes_linear_algebra,
    routes_history,
    routes_differential_equations,
    routes_transforms,
    )



# ---------------------------------------------------------------------------
# Router de la versión 1
# ---------------------------------------------------------------------------

api_router = APIRouter()

# ---------------------------------------------------------------------------
# Endpoints de estado (ME-009 sección 6.1)
# ---------------------------------------------------------------------------

api_router.include_router(routes_health.router)

# ---------------------------------------------------------------------------
# Endpoints de álgebra (ME-009 sección 6.2)
# ---------------------------------------------------------------------------

api_router.include_router(routes_algebra.router)

# ---------------------------------------------------------------------------
# Endpoints de cálculo (ME-009 sección 6.3)
# ---------------------------------------------------------------------------

api_router.include_router(routes_calculus.router)

# ---------------------------------------------------------------------------
# Endpoints de álgebra lineal (ME-009 sección 6.4)
# ---------------------------------------------------------------------------

api_router.include_router(routes_linear_algebra.router)

# ---------------------------------------------------------------------------
# Endpoints de historial (ME-T03)
# ---------------------------------------------------------------------------
api_router.include_router(routes_history.router)

# ---------------------------------------------------------------------------
# Endpoints de Ecuaciones Diferenciales (ME-M05)
# ---------------------------------------------------------------------------
api_router.include_router(routes_differential_equations.router)

# ---------------------------------------------------------------------------
# Endpoints de Transformadas (ME-M08)
# ---------------------------------------------------------------------------
api_router.include_router(routes_transforms.router)