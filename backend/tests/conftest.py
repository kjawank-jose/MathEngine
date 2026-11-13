# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Configuración compartida de pruebas para MathEngine.

Define fixtures comunes para todas las pruebas del backend.

Conforme a ME-011 sección 4.
"""

from __future__ import annotations

from collections.abc import Iterator

import pytest
from app.main import app
from fastapi.testclient import TestClient

# ---------------------------------------------------------------------------
# Fixtures de API
# ---------------------------------------------------------------------------


@pytest.fixture(scope="session")
def client() -> Iterator[TestClient]:
    """
    Cliente de pruebas de FastAPI.

    Se reutiliza durante toda la sesión de pruebas para evitar levantar
    el servidor en cada test.

    Yields:
        TestClient configurado con la aplicación FastAPI.
    """
    with TestClient(app) as test_client:
        yield test_client


# ---------------------------------------------------------------------------
# Fixtures de datos
# ---------------------------------------------------------------------------


@pytest.fixture
def valid_simplify_input() -> dict[str, str]:
    """Datos válidos para el endpoint /algebra/simplify."""
    return {"expression": "(x^2 - 1)/(x - 1)"}


@pytest.fixture
def valid_factor_input() -> dict[str, str]:
    """Datos válidos para el endpoint /algebra/factor."""
    return {"expression": "x^2 - 5*x + 6"}


@pytest.fixture
def valid_expand_input() -> dict[str, str]:
    """Datos válidos para el endpoint /algebra/expand."""
    return {"expression": "(x + 1)^3"}


@pytest.fixture
def valid_solve_input() -> dict[str, str]:
    """Datos válidos para el endpoint /algebra/solve."""
    return {"equation": "x^2 - 5*x + 6 = 0"}
