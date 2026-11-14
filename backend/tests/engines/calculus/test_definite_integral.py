# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas del motor de integración definida (definite_integral).

Cubre:
- Integrales definidas en intervalos finitos.
- Integrales impropias con límites infinitos.
- Verificación por primitiva.
- Límites iguales.
- Errores de entrada.

Conforme a ME-011 sección 7.3.
"""

from __future__ import annotations

import pytest
from app.core.errors import InputError
from app.engines.calculus.definite_integral import definite_integral_expression

# ===========================================================================
# Integrales definidas en intervalos finitos
# ===========================================================================


def test_definite_integral_polynomial() -> None:
    """Verifica la integral definida de x^2 en [0,1]."""
    result = definite_integral_expression("x^2", lower="0", upper="1")
    assert result["result"] == "1/3"
    assert result["exact"] is True
    assert result["verification"]["passed"] is True


def test_definite_integral_sine() -> None:
    """Verifica la integral definida de sin(x) en [0, pi]."""
    result = definite_integral_expression("sin(x)", lower="0", upper="pi")
    assert result["result"] == "2"
    assert result["verification"]["passed"] is True


def test_definite_integral_constant() -> None:
    """Verifica la integral definida de una constante."""
    result = definite_integral_expression("3", lower="0", upper="2")
    assert result["result"] == "6"


def test_definite_integral_linear() -> None:
    """Verifica la integral definida de una función lineal."""
    result = definite_integral_expression("2*x", lower="0", upper="3")
    assert result["result"] == "9"


# ===========================================================================
# Integrales impropias
# ===========================================================================


def test_definite_integral_improper_gaussian_tail() -> None:
    """Verifica la integral impropia de exp(-x) en [0, oo]."""
    result = definite_integral_expression("exp(-x)", lower="0", upper="oo")
    assert result["result"] == "1"
    assert result["verification"]["passed"] is True


def test_definite_integral_improper_one_over_x_squared() -> None:
    """Verifica la integral impropia de 1/x^2 en [1, oo]."""
    result = definite_integral_expression("1/x^2", lower="1", upper="oo")
    assert result["result"] == "1"


def test_definite_integral_improper_negative_infinity() -> None:
    """Verifica la integral impropia de exp(x) en [-oo, 0]."""
    result = definite_integral_expression("exp(x)", lower="-oo", upper="0")
    assert result["result"] == "1"


# ===========================================================================
# Límites iguales
# ===========================================================================


def test_definite_integral_equal_limits_returns_zero() -> None:
    """Verifica que límites iguales devuelven 0."""
    result = definite_integral_expression("x^2", lower="1", upper="1")
    assert result["result"] == "0"
    assert result["steps"] == []


# ===========================================================================
# Variable personalizada
# ===========================================================================


def test_definite_integral_custom_variable() -> None:
    """Verifica la integral respecto de una variable distinta de x."""
    result = definite_integral_expression("t^2", variable="t", lower="0", upper="1")
    assert result["result"] == "1/3"
    assert result["variable"] == "t"


# ===========================================================================
# Errores de entrada
# ===========================================================================


def test_definite_integral_empty_expression_raises_error() -> None:
    """Verifica que una expresión vacía produce E-ENT-01."""
    with pytest.raises(InputError) as exc_info:
        definite_integral_expression("", lower="0", upper="1")
    assert exc_info.value.code == "E-ENT-01"


def test_definite_integral_invalid_variable_raises_error() -> None:
    """Verifica que una variable no permitida produce E-ENT-06."""
    with pytest.raises(InputError) as exc_info:
        definite_integral_expression("x + 1", variable="q", lower="0", upper="1")
    assert exc_info.value.code == "E-ENT-06"


# ===========================================================================
# Verificación de estructura
# ===========================================================================


def test_definite_integral_returns_all_fields() -> None:
    """Verifica que el resultado incluye todos los campos esperados."""
    result = definite_integral_expression("x^2", lower="0", upper="1")
    assert set(result.keys()) == {
        "input",
        "variable",
        "type",
        "lower",
        "upper",
        "result",
        "result_latex",
        "exact",
        "steps",
        "verification",
    }


def test_definite_integral_input_is_original() -> None:
    """Verifica que el campo input refleja la expresión original."""
    result = definite_integral_expression("x^2 + 2*x", lower="0", upper="1")
    assert result["input"] == "x^2 + 2*x"


def test_definite_integral_type_is_definite() -> None:
    """Verifica que el tipo es siempre 'definite'."""
    result = definite_integral_expression("x^2", lower="0", upper="1")
    assert result["type"] == "definite"
