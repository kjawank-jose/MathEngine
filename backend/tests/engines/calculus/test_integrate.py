# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas del motor de integración indefinida (integrate).

Cubre:
- Integrales de funciones elementales.
- Verificación por derivación.
- Variable personalizada.
- Errores de entrada.

Conforme a ME-011 sección 7.3.
"""

from __future__ import annotations

import pytest
from app.core.errors import InputError
from app.engines.calculus.integrate import integrate_expression

# ===========================================================================
# Integrales de funciones elementales
# ===========================================================================


def test_integrate_polynomial() -> None:
    """Verifica la integral de x^2."""
    result = integrate_expression("x^2")
    assert result["result"] == "x**3/3 + C"
    assert result["exact"] is True
    assert result["verification"]["passed"] is True


def test_integrate_constant() -> None:
    """Verifica la integral de una constante."""
    result = integrate_expression("5")
    assert result["result"] == "5*x + C"


def test_integrate_sine() -> None:
    """Verifica la integral de sin(x)."""
    result = integrate_expression("sin(x)")
    assert result["result"] == "-cos(x) + C"
    assert result["verification"]["passed"] is True


def test_integrate_cosine() -> None:
    """Verifica la integral de cos(x)."""
    result = integrate_expression("cos(x)")
    assert result["result"] == "sin(x) + C"
    assert result["verification"]["passed"] is True


def test_integrate_exponential() -> None:
    """Verifica la integral de exp(x)."""
    result = integrate_expression("exp(x)")
    assert result["result"] == "exp(x) + C"
    assert result["verification"]["passed"] is True


def test_integrate_one_over_x() -> None:
    """Verifica la integral de 1/x."""
    result = integrate_expression("1/x")
    assert "log(x)" in result["result"]
    assert result["verification"]["passed"] is True


# ===========================================================================
# Variable personalizada
# ===========================================================================


def test_integrate_custom_variable() -> None:
    """Verifica la integral respecto de una variable distinta de x."""
    result = integrate_expression("t^2", variable="t")
    assert result["result"] == "t**3/3 + C"
    assert result["variable"] == "t"


# ===========================================================================
# Errores de entrada
# ===========================================================================


def test_integrate_empty_expression_raises_error() -> None:
    """Verifica que una expresión vacía produce E-ENT-01."""
    with pytest.raises(InputError) as exc_info:
        integrate_expression("")
    assert exc_info.value.code == "E-ENT-01"


def test_integrate_invalid_variable_raises_error() -> None:
    """Verifica que una variable no permitida produce E-ENT-06."""
    with pytest.raises(InputError) as exc_info:
        integrate_expression("x + 1", variable="q")
    assert exc_info.value.code == "E-ENT-06"


# ===========================================================================
# Verificación de estructura
# ===========================================================================


def test_integrate_returns_all_fields() -> None:
    """Verifica que el resultado incluye todos los campos esperados."""
    result = integrate_expression("x^2")
    assert set(result.keys()) == {
        "input",
        "variable",
        "type",
        "result",
        "result_latex",
        "exact",
        "steps",
        "verification",
    }


def test_integrate_input_is_original() -> None:
    """Verifica que el campo input refleja la expresión original."""
    result = integrate_expression("x^2 + 2*x")
    assert result["input"] == "x^2 + 2*x"


def test_integrate_type_is_indefinite() -> None:
    """Verifica que el tipo es siempre 'indefinite'."""
    result = integrate_expression("x^2")
    assert result["type"] == "indefinite"
