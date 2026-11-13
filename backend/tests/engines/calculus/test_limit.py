# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas del motor de cálculo de límites (limit).

Cubre:
- Límites notables.
- Límites polinómicos.
- Límites al infinito.
- Límites laterales.
- Verificación numérica.
- Errores de entrada.

Conforme a ME-011 sección 7.2.
"""

from __future__ import annotations

import pytest
from app.core.errors import InputError
from app.engines.calculus.limit import limit_expression

# ===========================================================================
# Límites notables
# ===========================================================================


def test_limit_sin_x_over_x() -> None:
    """Verifica el límite notable sin(x)/x cuando x→0."""
    result = limit_expression("sin(x)/x", variable="x", point="0")
    assert result["result"] == "1"
    assert result["exact"] is True
    assert result["verification"]["passed"] is True


def test_limit_one_minus_cos_over_x_squared() -> None:
    """Verifica (1-cos(x))/x^2 cuando x→0."""
    result = limit_expression("(1 - cos(x))/x^2", variable="x", point="0")
    assert result["result"] == "1/2"


# ===========================================================================
# Límites polinómicos
# ===========================================================================


def test_limit_polynomial_at_point() -> None:
    """Verifica el límite de un polinomio en un punto."""
    result = limit_expression("x^2 + 2*x", variable="x", point="3")
    assert result["result"] == "15"
    assert result["verification"]["passed"] is True


def test_limit_constant() -> None:
    """Verifica el límite de una constante."""
    result = limit_expression("5", variable="x", point="0")
    assert result["result"] == "5"


# ===========================================================================
# Límites al infinito
# ===========================================================================


def test_limit_one_over_x_at_infinity() -> None:
    """Verifica el límite de 1/x cuando x→∞."""
    result = limit_expression("1/x", variable="x", point="oo")
    assert result["result"] == "0"


def test_limit_polynomial_at_infinity() -> None:
    """Verifica el límite de un polinomio cuando x→∞."""
    result = limit_expression("x^2", variable="x", point="oo")
    assert result["result"] == "oo"


def test_limit_one_over_x_at_negative_infinity() -> None:
    """Verifica el límite de 1/x cuando x→-∞."""
    result = limit_expression("1/x", variable="x", point="-oo")
    assert result["result"] == "0"


# ===========================================================================
# Límites laterales
# ===========================================================================


def test_limit_right_side() -> None:
    """Verifica un límite por la derecha."""
    result = limit_expression("1/x", variable="x", point="0", direction="+")
    assert result["result"] == "oo"


def test_limit_left_side() -> None:
    """Verifica un límite por la izquierda."""
    result = limit_expression("1/x", variable="x", point="0", direction="-")
    assert result["result"] == "-oo"


# ===========================================================================
# Validación de dirección
# ===========================================================================


def test_limit_invalid_direction_raises_error() -> None:
    """Verifica que una dirección inválida produce InputError."""
    with pytest.raises(InputError) as exc_info:
        limit_expression("x", variable="x", point="0", direction="x")
    assert exc_info.value.code == "E-ENT-04"


# ===========================================================================
# Errores de entrada
# ===========================================================================


def test_limit_empty_expression_raises_error() -> None:
    """Verifica que una expresión vacía produce E-ENT-01."""
    with pytest.raises(InputError) as exc_info:
        limit_expression("")
    assert exc_info.value.code == "E-ENT-01"


def test_limit_invalid_variable_raises_error() -> None:
    """Verifica que una variable no permitida produce E-ENT-06."""
    with pytest.raises(InputError) as exc_info:
        limit_expression("x + 1", variable="q")
    assert exc_info.value.code == "E-ENT-06"


# ===========================================================================
# Verificación de estructura
# ===========================================================================


def test_limit_returns_all_fields() -> None:
    """Verifica que el resultado incluye todos los campos esperados."""
    result = limit_expression("sin(x)/x", variable="x", point="0")
    assert set(result.keys()) == {
        "input",
        "variable",
        "point",
        "direction",
        "result",
        "result_latex",
        "exact",
        "steps",
        "verification",
    }


def test_limit_input_is_original() -> None:
    """Verifica que el campo input refleja la expresión original."""
    result = limit_expression("sin(x)/x", variable="x", point="0")
    assert result["input"] == "sin(x)/x"
