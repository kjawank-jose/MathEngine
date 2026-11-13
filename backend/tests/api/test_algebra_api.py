# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas de los endpoints REST del módulo de álgebra.

Cubre:
- POST /api/v1/algebra/simplify
- POST /api/v1/algebra/factor
- POST /api/v1/algebra/expand
- POST /api/v1/algebra/solve
- Manejo uniforme de errores (ME-009 sección 4).

Conforme a ME-011 sección 4.3 y sección 7.1.
"""

from __future__ import annotations

from fastapi.testclient import TestClient

# ===========================================================================
# Health (sanity check)
# ===========================================================================


def test_health_returns_ok(client: TestClient) -> None:
    """Verifica que el endpoint /health responde correctamente."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["data"]["status"] == "ok"
    assert data["error"] is None
    assert data["trace_id"] is not None


# ===========================================================================
# POST /algebra/simplify
# ===========================================================================


def test_simplify_endpoint_returns_200(
    client: TestClient, valid_simplify_input: dict[str, str]
) -> None:
    """Verifica que simplify devuelve 200 y el resultado correcto."""
    response = client.post("/api/v1/algebra/simplify", json=valid_simplify_input)
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["error"] is None
    assert data["data"]["result"] == "x + 1"
    assert data["data"]["exact"] is True
    assert data["data"]["verification"]["passed"] is True
    assert data["trace_id"] is not None


def test_simplify_endpoint_empty_expression_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una expresión vacía devuelve 400 con E-ENT-01."""
    response = client.post(
        "/api/v1/algebra/simplify",
        json={"expression": ""},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["ok"] is False
    assert data["error"] is not None
    assert data["error"]["code"] == "E-ENT-01"


def test_simplify_endpoint_dangerous_input_returns_400(
    client: TestClient,
) -> None:
    """Verifica que `__import__` devuelve 400 con E-ENT-03 o E-ENT-05."""
    response = client.post(
        "/api/v1/algebra/simplify",
        json={"expression": "__import__"},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["ok"] is False
    assert data["error"]["code"] in {"E-ENT-03", "E-ENT-05"}


def test_simplify_endpoint_missing_field_returns_400(
    client: TestClient,
) -> None:
    """Verifica que un body sin `expression` devuelve 400."""
    response = client.post("/api/v1/algebra/simplify", json={})
    assert response.status_code == 400
    data = response.json()
    assert data["ok"] is False
    assert data["error"]["code"] == "E-ENT-01"


# ===========================================================================
# POST /algebra/factor
# ===========================================================================


def test_factor_endpoint_returns_200(
    client: TestClient, valid_factor_input: dict[str, str]
) -> None:
    """Verifica que factor devuelve 200 y el resultado correcto."""
    response = client.post("/api/v1/algebra/factor", json=valid_factor_input)
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert "(x - 2)" in data["data"]["result"] or "(x - 3)" in data["data"]["result"]
    assert data["data"]["exact"] is True


# ===========================================================================
# POST /algebra/expand
# ===========================================================================


def test_expand_endpoint_returns_200(
    client: TestClient, valid_expand_input: dict[str, str]
) -> None:
    """Verifica que expand devuelve 200 y el resultado correcto."""
    response = client.post("/api/v1/algebra/expand", json=valid_expand_input)
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["data"]["result"] == "x**3 + 3*x**2 + 3*x + 1"
    assert data["data"]["exact"] is True


# ===========================================================================
# POST /algebra/solve
# ===========================================================================


def test_solve_endpoint_returns_200(
    client: TestClient, valid_solve_input: dict[str, str]
) -> None:
    """Verifica que solve devuelve 200 y las soluciones correctas."""
    response = client.post("/api/v1/algebra/solve", json=valid_solve_input)
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert set(data["data"]["solutions"]) == {"2", "3"}
    assert data["data"]["solution_type"] == "multiple"


def test_solve_endpoint_without_equals_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una ecuación sin '=' devuelve 400 con E-ENT-04."""
    response = client.post(
        "/api/v1/algebra/solve",
        json={"equation": "x^2 - 5*x + 6"},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["ok"] is False
    assert data["error"]["code"] == "E-ENT-04"


# ===========================================================================
# Contrato uniforme de respuesta (ME-009 sección 4)
# ===========================================================================


def test_error_response_has_uniform_structure(
    client: TestClient,
) -> None:
    """Verifica que los errores siguen la estructura uniforme de ME-009."""
    response = client.post(
        "/api/v1/algebra/simplify",
        json={"expression": ""},
    )
    data = response.json()
    assert set(data.keys()) == {"ok", "data", "error", "warnings", "trace_id"}
    assert data["ok"] is False
    assert data["data"] is None
    assert data["error"] is not None
    assert set(data["error"].keys()) == {
        "code",
        "message",
        "details",
        "module",
        "operation",
    }
    assert isinstance(data["warnings"], list)
    assert isinstance(data["trace_id"], str)


def test_success_response_has_uniform_structure(
    client: TestClient, valid_simplify_input: dict[str, str]
) -> None:
    """Verifica que los éxitos siguen la estructura uniforme de ME-009."""
    response = client.post("/api/v1/algebra/simplify", json=valid_simplify_input)
    data = response.json()
    assert set(data.keys()) == {"ok", "data", "error", "warnings", "trace_id"}
    assert data["ok"] is True
    assert data["error"] is None
    assert isinstance(data["warnings"], list)
    assert isinstance(data["trace_id"], str)
