# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas del motor de derivación (differentiate).

Cubre:
- Derivadas de funciones elementales.
- Derivadas de orden superior.
- Verificación por integración.
- Validación de orden.
- Errores de entrada.

Conforme a ME-011 sección 7.2.
"""

from __future__ import annotations

import pytest
from app.core.errors import InputError
from app.engines.calculus.differentiate import differentiate_expression

# ===========================================================================
# Derivadas de funciones elementales
# ===========================================================================


def test_differentiate_polynomial() -> None:
    """Verifica la derivada de un polinomio."""
    result = differentiate_expression("x^3 + 2*x")
    assert result["result"] == "3*x**2 + 2"
    assert result["exact"] is True
    assert result["verification"]["passed"] is True


def test_differentiate_sine() -> None:
    """Verifica la derivada de sin(x)."""
    result = differentiate_expression("sin(x)")
    assert result["result"] == "cos(x)"
    assert result["verification"]["passed"] is True


def test_differentiate_cosine() -> None:
    """Verifica la derivada de cos(x)."""
    result = differentiate_expression("cos(x)")
    assert result["result"] == "-sin(x)"
    assert result["verification"]["passed"] is True


def test_differentiate_exponential() -> None:
    """Verifica la derivada de exp(x)."""
    result = differentiate_expression("exp(x)")
    assert result["result"] == "exp(x)"
    assert result["verification"]["passed"] is True


def test_differentiate_logarithm() -> None:
    """Verifica la derivada de log(x)."""
    result = differentiate_expression("log(x)")
    assert result["result"] == "1/x"
    assert result["verification"]["passed"] is True


def test_differentiate_constant() -> None:
    """Verifica la derivada de una constante."""
    result = differentiate_expression("5")
    assert result["result"] == "0"


# ===========================================================================
# Derivadas de orden superior
# ===========================================================================


def test_differentiate_second_order() -> None:
    """Verifica la derivada de segundo orden."""
    result = differentiate_expression("x^3", order=2)
    assert result["result"] == "6*x"
    assert result["order"] == 2
    assert result["verification"]["passed"] is True


def test_differentiate_third_order() -> None:
    """Verifica la derivada de tercer orden."""
    result = differentiate_expression("x^4", order=3)
    assert result["result"] == "24*x"
    assert result["order"] == 3


# ===========================================================================
# Variable personalizada
# ===========================================================================


def test_differentiate_custom_variable() -> None:
    """Verifica la derivada respecto de una variable distinta de x."""
    result = differentiate_expression("t^2", variable="t")
    assert result["result"] == "2*t"
    assert result["variable"] == "t"


# ===========================================================================
# Validación de orden
# ===========================================================================


def test_differentiate_order_zero_raises_error() -> None:
    """Verifica que order=0 produce InputError."""
    with pytest.raises(InputError) as exc_info:
        differentiate_expression("x^2", order=0)
    assert exc_info.value.code == "E-ENT-04"


def test_differentiate_order_negative_raises_error() -> None:
    """Verifica que order negativo produce InputError."""
    with pytest.raises(InputError) as exc_info:
        differentiate_expression("x^2", order=-1)
    assert exc_info.value.code == "E-ENT-04"


def test_differentiate_order_too_large_raises_error() -> None:
    """Verifica que order > MAX_ORDER produce InputError."""
    with pytest.raises(InputError) as exc_info:
        differentiate_expression("x^2", order=100)
    assert exc_info.value.code == "E-ENT-04"


# ===========================================================================
# Errores de entrada
# ===========================================================================


def test_differentiate_empty_expression_raises_error() -> None:
    """Verifica que una expresión vacía produce E-ENT-01."""
    with pytest.raises(InputError) as exc_info:
        differentiate_expression("")
    assert exc_info.value.code == "E-ENT-01"


def test_differentiate_invalid_variable_raises_error() -> None:
    """Verifica que una variable no permitida produce E-ENT-06."""
    with pytest.raises(InputError) as exc_info:
        differentiate_expression("x + 1", variable="q")
    assert exc_info.value.code == "E-ENT-06"


# ===========================================================================
# Verificación de estructura de resultado
# ===========================================================================


def test_differentiate_returns_all_fields() -> None:
    """Verifica que el resultado incluye todos los campos esperados."""
    result = differentiate_expression("x^2")
    assert set(result.keys()) == {
        "input",
        "variable",
        "order",
        "result",
        "result_latex",
        "exact",
        "steps",
        "verification",
    }


def test_differentiate_input_is_original() -> None:
    """Verifica que el campo input refleja la expresión original."""
    result = differentiate_expression("x^3 + 2*x")
    assert result["input"] == "x^3 + 2*x"
