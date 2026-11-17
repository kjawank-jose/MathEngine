# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas de los endpoints REST del módulo de álgebra lineal.

Cubre:
- POST /api/v1/linear_algebra/determinant
- POST /api/v1/linear_algebra/inverse
- POST /api/v1/linear_algebra/solve_system
- Manejo uniforme de errores (ME-009 sección 4).

Conforme a ME-011 sección 4.3 y sección 7.1.
"""

from __future__ import annotations

from fastapi.testclient import TestClient

# ===========================================================================
# POST /linear_algebra/determinant
# ===========================================================================


def test_determinant_endpoint_returns_200(client: TestClient) -> None:
    """Verifica que determinant devuelve 200 y el resultado correcto."""
    response = client.post(
        "/api/v1/linear_algebra/determinant",
        json={"matrix": [[1, 2], [3, 4]]},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["error"] is None
    assert data["data"]["result"] == "-2"
    assert data["data"]["size"] == 2
    assert data["data"]["verification"]["passed"] is True
    assert data["trace_id"] is not None


def test_determinant_endpoint_3x3(client: TestClient) -> None:
    """Verifica que determinant acepta una matriz 3x3."""
    response = client.post(
        "/api/v1/linear_algebra/determinant",
        json={"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 10]]},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == "-3"
    assert data["data"]["size"] == 3


def test_determinant_endpoint_empty_matrix_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una matriz vacía devuelve 400."""
    response = client.post(
        "/api/v1/linear_algebra/determinant",
        json={"matrix": []},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["ok"] is False
    assert data["error"]["code"] == "E-ENT-01"


def test_determinant_endpoint_non_square_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una matriz no cuadrada devuelve 400."""
    response = client.post(
        "/api/v1/linear_algebra/determinant",
        json={"matrix": [[1, 2, 3], [4, 5, 6]]},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["ok"] is False
    assert data["error"]["code"] == "E-ENT-04"


# ===========================================================================
# POST /linear_algebra/inverse
# ===========================================================================


def test_inverse_endpoint_returns_200(client: TestClient) -> None:
    """Verifica que inverse devuelve 200 y el resultado correcto."""
    response = client.post(
        "/api/v1/linear_algebra/inverse",
        json={"matrix": [[1, 2], [3, 4]]},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["error"] is None
    assert data["data"]["result"] == [["-2", "1"], ["3/2", "-1/2"]]
    assert data["data"]["size"] == 2
    assert data["data"]["verification"]["passed"] is True


def test_inverse_endpoint_identity(client: TestClient) -> None:
    """Verifica que la inversa de la identidad es la identidad."""
    response = client.post(
        "/api/v1/linear_algebra/inverse",
        json={"matrix": [[1, 0], [0, 1]]},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == [["1", "0"], ["0", "1"]]


def test_inverse_endpoint_singular_returns_422(
    client: TestClient,
) -> None:
    """Verifica que una matriz singular devuelve 422 con E-CAL-03."""
    response = client.post(
        "/api/v1/linear_algebra/inverse",
        json={"matrix": [[1, 2], [2, 4]]},
    )
    assert response.status_code == 422
    data = response.json()
    assert data["ok"] is False
    assert data["error"]["code"] == "E-CAL-03"


def test_inverse_endpoint_empty_matrix_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una matriz vacía devuelve 400."""
    response = client.post(
        "/api/v1/linear_algebra/inverse",
        json={"matrix": []},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["error"]["code"] == "E-ENT-01"


# ===========================================================================
# POST /linear_algebra/solve_system
# ===========================================================================


def test_solve_system_endpoint_returns_200(client: TestClient) -> None:
    """Verifica que solve_system devuelve 200 y las soluciones correctas."""
    response = client.post(
        "/api/v1/linear_algebra/solve_system",
        json={
            "equations": ["x + y = 3", "x - y = 1"],
            "variables": ["x", "y"],
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["error"] is None
    assert data["data"]["solutions"] == {"x": "2", "y": "1"}
    assert data["data"]["solution_type"] == "unique"
    assert data["data"]["verification"]["passed"] is True


def test_solve_system_endpoint_3x3(client: TestClient) -> None:
    """Verifica que solve_system acepta un sistema 3x3."""
    response = client.post(
        "/api/v1/linear_algebra/solve_system",
        json={
            "equations": [
                "x + y + z = 6",
                "2*x - y + z = 3",
                "x + 2*y - z = 2",
            ],
            "variables": ["x", "y", "z"],
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["solutions"] == {"x": "1", "y": "2", "z": "3"}
    assert data["data"]["size"] == 3


def test_solve_system_endpoint_inconsistent_returns_422(
    client: TestClient,
) -> None:
    """Verifica que un sistema inconsistente devuelve 422."""
    response = client.post(
        "/api/v1/linear_algebra/solve_system",
        json={
            "equations": ["x + y = 1", "x + y = 2"],
            "variables": ["x", "y"],
        },
    )
    assert response.status_code == 422
    data = response.json()
    assert data["ok"] is False
    assert data["error"]["code"] == "E-CAL-03"


def test_solve_system_endpoint_missing_equals_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una ecuación sin '=' devuelve 400."""
    response = client.post(
        "/api/v1/linear_algebra/solve_system",
        json={
            "equations": ["x + y", "x - y = 1"],
            "variables": ["x", "y"],
        },
    )
    assert response.status_code == 400
    data = response.json()
    assert data["ok"] is False
    assert data["error"]["code"] == "E-ENT-04"


# ===========================================================================
# Contrato uniforme de respuesta (ME-009 sección 4)
# ===========================================================================


def test_linear_algebra_error_response_has_uniform_structure(
    client: TestClient,
) -> None:
    """Verifica que los errores siguen la estructura uniforme de ME-009."""
    response = client.post(
        "/api/v1/linear_algebra/determinant",
        json={"matrix": []},
    )
    data = response.json()
    assert set(data.keys()) == {"ok", "data", "error", "warnings", "trace_id"}
    assert data["ok"] is False
    assert data["error"] is not None
    assert set(data["error"].keys()) == {
        "code",
        "message",
        "details",
        "module",
        "operation",
    }


def test_linear_algebra_success_response_has_uniform_structure(
    client: TestClient,
) -> None:
    """Verifica que los éxitos siguen la estructura uniforme de ME-009."""
    response = client.post(
        "/api/v1/linear_algebra/determinant",
        json={"matrix": [[1, 2], [3, 4]]},
    )
    data = response.json()
    assert set(data.keys()) == {"ok", "data", "error", "warnings", "trace_id"}
    assert data["ok"] is True
    assert data["error"] is None
    assert isinstance(data["warnings"], list)
    assert isinstance(data["trace_id"], str)
