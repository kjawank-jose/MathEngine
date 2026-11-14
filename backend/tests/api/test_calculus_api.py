# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas de los endpoints REST del módulo de cálculo.

Cubre:
- POST /api/v1/calculus/differentiate
- POST /api/v1/calculus/limit
- POST /api/v1/calculus/integrate
- POST /api/v1/calculus/definite_integral
- Manejo uniforme de errores (ME-009 sección 4).

Conforme a ME-011 sección 4.3 y sección 7.1.
"""

from __future__ import annotations

from fastapi.testclient import TestClient

# ===========================================================================
# POST /calculus/differentiate
# ===========================================================================


def test_differentiate_endpoint_returns_200(client: TestClient) -> None:
    """Verifica que differentiate devuelve 200 y el resultado correcto."""
    response = client.post(
        "/api/v1/calculus/differentiate",
        json={"expression": "x^3 + 2*x"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["error"] is None
    assert data["data"]["result"] == "3*x**2 + 2"
    assert data["data"]["variable"] == "x"
    assert data["data"]["order"] == 1
    assert data["data"]["verification"]["passed"] is True
    assert data["trace_id"] is not None


def test_differentiate_endpoint_with_order(client: TestClient) -> None:
    """Verifica que differentiate acepta un orden de derivada."""
    response = client.post(
        "/api/v1/calculus/differentiate",
        json={"expression": "x^3", "order": 2},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == "6*x"
    assert data["data"]["order"] == 2


def test_differentiate_endpoint_with_custom_variable(
    client: TestClient,
) -> None:
    """Verifica que differentiate acepta una variable distinta de x."""
    response = client.post(
        "/api/v1/calculus/differentiate",
        json={"expression": "t^2", "variable": "t"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == "2*t"


def test_differentiate_endpoint_empty_expression_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una expresión vacía devuelve 400."""
    response = client.post(
        "/api/v1/calculus/differentiate",
        json={"expression": ""},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["ok"] is False
    assert data["error"]["code"] == "E-ENT-01"


def test_differentiate_endpoint_dangerous_input_returns_400(
    client: TestClient,
) -> None:
    """Verifica que `__import__` devuelve 400."""
    response = client.post(
        "/api/v1/calculus/differentiate",
        json={"expression": "__import__"},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["error"]["code"] in {"E-ENT-03", "E-ENT-05"}


def test_differentiate_endpoint_invalid_order_returns_400(
    client: TestClient,
) -> None:
    """Verifica que order=0 o negativo devuelve 400."""
    response = client.post(
        "/api/v1/calculus/differentiate",
        json={"expression": "x^2", "order": 0},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["ok"] is False
    assert data["error"]["code"] == "E-ENT-01"


# ===========================================================================
# POST /calculus/limit
# ===========================================================================


def test_limit_endpoint_returns_200(client: TestClient) -> None:
    """Verifica que limit devuelve 200 y el resultado correcto."""
    response = client.post(
        "/api/v1/calculus/limit",
        json={"expression": "sin(x)/x", "point": "0"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["error"] is None
    assert data["data"]["result"] == "1"
    assert data["data"]["direction"] == "+-"
    assert data["data"]["verification"]["passed"] is True


def test_limit_endpoint_at_infinity(client: TestClient) -> None:
    """Verifica que limit acepta punto al infinito."""
    response = client.post(
        "/api/v1/calculus/limit",
        json={"expression": "1/x", "point": "oo"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == "0"


def test_limit_endpoint_one_sided(client: TestClient) -> None:
    """Verifica que limit acepta dirección lateral."""
    response = client.post(
        "/api/v1/calculus/limit",
        json={"expression": "1/x", "point": "0", "direction": "+"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == "oo"
    assert data["data"]["direction"] == "+"


def test_limit_endpoint_invalid_direction_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una dirección inválida devuelve 400."""
    response = client.post(
        "/api/v1/calculus/limit",
        json={"expression": "x", "point": "0", "direction": "x"},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["ok"] is False


def test_limit_endpoint_empty_expression_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una expresión vacía devuelve 400."""
    response = client.post(
        "/api/v1/calculus/limit",
        json={"expression": "", "point": "0"},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["error"]["code"] == "E-ENT-01"


# ===========================================================================
# POST /calculus/integrate
# ===========================================================================


def test_integrate_endpoint_returns_200(client: TestClient) -> None:
    """Verifica que integrate devuelve 200 y el resultado correcto."""
    response = client.post(
        "/api/v1/calculus/integrate",
        json={"expression": "x^2"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["error"] is None
    assert data["data"]["result"] == "x**3/3 + C"
    assert data["data"]["type"] == "indefinite"
    assert data["data"]["verification"]["passed"] is True


def test_integrate_endpoint_trigonometric(client: TestClient) -> None:
    """Verifica la integral de una función trigonométrica."""
    response = client.post(
        "/api/v1/calculus/integrate",
        json={"expression": "cos(x)"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == "sin(x) + C"


def test_integrate_endpoint_custom_variable(client: TestClient) -> None:
    """Verifica que integrate acepta una variable distinta de x."""
    response = client.post(
        "/api/v1/calculus/integrate",
        json={"expression": "t^2", "variable": "t"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == "t**3/3 + C"
    assert data["data"]["variable"] == "t"


def test_integrate_endpoint_empty_expression_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una expresión vacía devuelve 400."""
    response = client.post(
        "/api/v1/calculus/integrate",
        json={"expression": ""},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["error"]["code"] == "E-ENT-01"


# ===========================================================================
# POST /calculus/definite_integral
# ===========================================================================


def test_definite_integral_endpoint_returns_200(
    client: TestClient,
) -> None:
    """Verifica que definite_integral devuelve 200 y el resultado correcto."""
    response = client.post(
        "/api/v1/calculus/definite_integral",
        json={"expression": "x^2", "lower": "0", "upper": "1"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["error"] is None
    assert data["data"]["result"] == "1/3"
    assert data["data"]["type"] == "definite"
    assert data["data"]["lower"] == "0"
    assert data["data"]["upper"] == "1"
    assert data["data"]["verification"]["passed"] is True


def test_definite_integral_endpoint_improper(client: TestClient) -> None:
    """Verifica una integral impropia con límite superior infinito."""
    response = client.post(
        "/api/v1/calculus/definite_integral",
        json={"expression": "exp(-x)", "lower": "0", "upper": "oo"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == "1"


def test_definite_integral_endpoint_trigonometric(
    client: TestClient,
) -> None:
    """Verifica la integral definida de sin(x) en [0, pi]."""
    response = client.post(
        "/api/v1/calculus/definite_integral",
        json={"expression": "sin(x)", "lower": "0", "upper": "pi"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == "2"


def test_definite_integral_endpoint_equal_limits(
    client: TestClient,
) -> None:
    """Verifica que límites iguales devuelven 0."""
    response = client.post(
        "/api/v1/calculus/definite_integral",
        json={"expression": "x^2", "lower": "1", "upper": "1"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["result"] == "0"
    assert data["data"]["steps"] == []


def test_definite_integral_endpoint_empty_expression_returns_400(
    client: TestClient,
) -> None:
    """Verifica que una expresión vacía devuelve 400."""
    response = client.post(
        "/api/v1/calculus/definite_integral",
        json={"expression": "", "lower": "0", "upper": "1"},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["error"]["code"] == "E-ENT-01"


# ===========================================================================
# Contrato uniforme de respuesta (ME-009 sección 4)
# ===========================================================================


def test_calculus_error_response_has_uniform_structure(
    client: TestClient,
) -> None:
    """Verifica que los errores siguen la estructura uniforme de ME-009."""
    response = client.post(
        "/api/v1/calculus/differentiate",
        json={"expression": ""},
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


def test_calculus_success_response_has_uniform_structure(
    client: TestClient,
) -> None:
    """Verifica que los éxitos siguen la estructura uniforme de ME-009."""
    response = client.post(
        "/api/v1/calculus/differentiate",
        json={"expression": "x^2"},
    )
    data = response.json()
    assert set(data.keys()) == {"ok", "data", "error", "warnings", "trace_id"}
    assert data["ok"] is True
    assert data["error"] is None
    assert isinstance(data["warnings"], list)
    assert isinstance(data["trace_id"], str)
