# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas del parser seguro de expresiones (safe_parser).

Cubre las validaciones en capas de ME-010 sección 4:
- Capa 1: validación de formato y tamaño (E-ENT-01, E-ENT-02, E-ENT-03).
- Capa 2: parseo controlado con lista blanca (E-ENT-04, E-ENT-05).
- Capa 3: verificación de símbolos (E-ENT-06).

Conforme a ME-011 sección 7.5.
"""

from __future__ import annotations

import pytest
from app.core.errors import InputError
from app.engines.common.safe_parser import parse_expression

# ---------------------------------------------------------------------------
# Pruebas de resultado correcto
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "expression",
    [
        "x + 1",
        "x^2 + 2*x",
        "sin(x) + cos(x)",
        "(x^2 - 1)/(x - 1)",
        "sqrt(x) + exp(x)",
        "2^3",
    ],
)
def test_parse_expression_valid_inputs(expression: str) -> None:
    """Verifica que expresiones válidas se parsean correctamente."""
    result = parse_expression(expression)
    assert result is not None


def test_parse_expression_interprets_caret_as_power() -> None:
    """Verifica que `^` se interpreta como potencia (convert_xor)."""
    result = parse_expression("x^2")
    assert str(result) == "x**2"


def test_parse_expression_returns_expr() -> None:
    """Verifica que el resultado es una expresión de SymPy."""
    import sympy as sp

    result = parse_expression("x + 1")
    assert isinstance(result, sp.Expr)


# ---------------------------------------------------------------------------
# Capa 1: validación de formato y tamaño
# ---------------------------------------------------------------------------


def test_parse_empty_expression_raises_e_ent_01() -> None:
    """Verifica que una expresión vacía produce E-ENT-01."""
    with pytest.raises(InputError) as exc_info:
        parse_expression("")
    assert exc_info.value.code == "E-ENT-01"


def test_parse_whitespace_only_raises_e_ent_01() -> None:
    """Verifica que una expresión con solo espacios produce E-ENT-01."""
    with pytest.raises(InputError) as exc_info:
        parse_expression("   ")
    assert exc_info.value.code == "E-ENT-01"


def test_parse_too_long_expression_raises_e_ent_02() -> None:
    """Verifica que una expresión demasiado larga produce E-ENT-02."""
    long_expression = "x" * 2000
    with pytest.raises(InputError) as exc_info:
        parse_expression(long_expression)
    assert exc_info.value.code == "E-ENT-02"


def test_parse_invalid_characters_raises_e_ent_03() -> None:
    """Verifica que caracteres no permitidos producen E-ENT-03."""
    with pytest.raises(InputError) as exc_info:
        parse_expression("x @ y")
    assert exc_info.value.code == "E-ENT-03"


def test_parse_sql_injection_attempt_raises_e_ent_03() -> None:
    """Verifica que intentos de inyección producen E-ENT-03."""
    with pytest.raises(InputError) as exc_info:
        parse_expression("'; DROP TABLE users;--")
    assert exc_info.value.code == "E-ENT-03"


# ---------------------------------------------------------------------------
# Capa 2: parseo controlado y lista blanca
# ---------------------------------------------------------------------------


def test_parse_dangerous_keyword_raises_input_error() -> None:
    """Verifica que `__import__` es rechazado (E-ENT-03 o E-ENT-05)."""
    with pytest.raises(InputError) as exc_info:
        parse_expression("__import__")
    assert exc_info.value.code in {"E-ENT-03", "E-ENT-05"}


def test_parse_eval_keyword_raises_input_error() -> None:
    """Verifica que `eval` es rechazado."""
    with pytest.raises(InputError) as exc_info:
        parse_expression("eval(x)")
    assert exc_info.value.code in {"E-ENT-03", "E-ENT-05"}


def test_parse_exec_keyword_raises_input_error() -> None:
    """Verifica que `exec` es rechazado."""
    with pytest.raises(InputError) as exc_info:
        parse_expression("exec(x)")
    assert exc_info.value.code in {"E-ENT-03", "E-ENT-05"}


def test_parse_lambda_raises_input_error() -> None:
    """Verifica que `lambda` es rechazado."""
    with pytest.raises(InputError) as exc_info:
        parse_expression("lambda x: x")
    assert exc_info.value.code in {"E-ENT-03", "E-ENT-05"}


def test_parse_invalid_syntax_raises_e_ent_04() -> None:
    """Verifica que una sintaxis inválida produce E-ENT-04."""
    with pytest.raises(InputError) as exc_info:
        parse_expression("x +* 2")
    assert exc_info.value.code in {"E-ENT-04", "E-ENT-05"}


# ---------------------------------------------------------------------------
# Capa 3: verificación de símbolos
# ---------------------------------------------------------------------------


def test_parse_invalid_variable_parameter_raises_e_ent_06() -> None:
    """Verifica que una variable no permitida produce E-ENT-06."""
    with pytest.raises(InputError) as exc_info:
        parse_expression("x + 1", variable="q")
    assert exc_info.value.code == "E-ENT-06"


@pytest.mark.parametrize("variable", ["x", "y", "z", "t", "n", "a", "b"])
def test_parse_allowed_variable_parameter(variable: str) -> None:
    """Verifica que las variables permitidas se aceptan."""
    result = parse_expression(f"{variable} + 1", variable=variable)
    assert result is not None
