# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas de las 4 operaciones de álgebra.

Cubre:
- simplify_expression (con verificación por sustitución).
- factor_expression (con verificación por expansión).
- expand_expression (con verificación por factorización).
- solve_equation (con clasificación y verificación de soluciones).

Conforme a ME-011 sección 7.1.
"""

from __future__ import annotations

import pytest
from app.core.errors import InputError, NoSolutionError
from app.engines.algebra.expand import expand_expression
from app.engines.algebra.factor import factor_expression
from app.engines.algebra.simplify import simplify_expression
from app.engines.algebra.solve import solve_equation

# ===========================================================================
# simplify
# ===========================================================================


def test_simplify_returns_correct_result() -> None:
    """Verifica que simplify simplifica correctamente una expresión."""
    result = simplify_expression("(x^2 - 1)/(x - 1)")
    assert result["result"] == "x + 1"
    assert result["exact"] is True
    assert result["verification"]["passed"] is True


def test_simplify_returns_input_as_given() -> None:
    """Verifica que el campo input refleja la expresión original."""
    result = simplify_expression("(x^2 - 1)/(x - 1)")
    assert result["input"] == "(x^2 - 1)/(x - 1)"


def test_simplify_includes_step_when_changed() -> None:
    """Verifica que hay un paso cuando la expresión cambia."""
    result = simplify_expression("(x^2 - 1)/(x - 1)")
    assert len(result["steps"]) == 1


def test_simplify_no_steps_when_unchanged() -> None:
    """Verifica que no hay pasos cuando la expresión no cambia."""
    result = simplify_expression("x + 1")
    assert result["steps"] == []


def test_simplify_empty_expression_raises_input_error() -> None:
    """Verifica que una expresión vacía produce InputError."""
    with pytest.raises(InputError) as exc_info:
        simplify_expression("")
    assert exc_info.value.code == "E-ENT-01"


# ===========================================================================
# factor
# ===========================================================================


def test_factor_quadratic_returns_correct_result() -> None:
    """Verifica que factor factoriza una cuadrática."""
    result = factor_expression("x^2 - 5*x + 6")
    assert result["result"] in {"(x - 2)*(x - 3)", "(x - 3)*(x - 2)"}
    assert result["exact"] is True
    assert result["verification"]["passed"] is True


def test_factor_cubic_difference() -> None:
    """Verifica que factor factoriza una diferencia de cubos."""
    result = factor_expression("x^3 - 1")
    assert "x - 1" in result["result"]
    assert result["verification"]["passed"] is True


def test_factor_unchanged_expression_has_no_steps() -> None:
    """Verifica que no hay pasos cuando la expresión ya no se factoriza."""
    result = factor_expression("x + 1")
    assert result["steps"] == []


def test_factor_changed_expression_has_steps() -> None:
    """Verifica que hay pasos cuando la expresión se factoriza."""
    result = factor_expression("x^2 - 5*x + 6")
    assert len(result["steps"]) == 1


# ===========================================================================
# expand
# ===========================================================================


def test_expand_binomial_cube() -> None:
    """Verifica que expand expande (x+1)^3 correctamente."""
    result = expand_expression("(x + 1)^3")
    assert result["result"] == "x**3 + 3*x**2 + 3*x + 1"
    assert result["exact"] is True
    assert result["verification"]["passed"] is True


def test_expand_binomial_product() -> None:
    """Verifica que expand expande un producto de binomios."""
    result = expand_expression("(x + 2)*(x - 3)")
    assert result["result"] == "x**2 - x - 6"
    assert result["verification"]["passed"] is True


def test_expand_unchanged_expression_has_no_steps() -> None:
    """Verifica que no hay pasos cuando la expresión no cambia."""
    result = expand_expression("x + 1")
    assert result["steps"] == []


def test_expand_changed_expression_has_steps() -> None:
    """Verifica que hay pasos cuando la expresión se expande."""
    result = expand_expression("(x + 1)^3")
    assert len(result["steps"]) == 1


# ===========================================================================
# solve
# ===========================================================================


def test_solve_quadratic_returns_two_solutions() -> None:
    """Verifica que solve resuelve una cuadrática con dos soluciones."""
    result = solve_equation("x^2 - 5*x + 6 = 0")
    assert set(result["solutions"]) == {"2", "3"}
    assert result["solution_type"] == "multiple"
    assert result["verification"]["passed"] is True


def test_solve_linear_returns_one_solution() -> None:
    """Verifica que solve resuelve una lineal con una solución."""
    result = solve_equation("2*x + 4 = 0")
    assert result["solutions"] == ["-2"]
    assert result["solution_type"] == "unique"
    assert result["verification"]["passed"] is True


def test_solve_without_equals_raises_input_error() -> None:
    """Verifica que una ecuación sin '=' produce InputError."""
    with pytest.raises(InputError) as exc_info:
        solve_equation("x^2 - 5*x + 6")
    assert exc_info.value.code == "E-ENT-04"


def test_solve_complex_solutions() -> None:
    """Verifica que solve devuelve soluciones complejas cuando corresponde."""
    result = solve_equation("x^2 + 1 = 0")
    assert set(result["solutions"]) == {"-I", "I"}
    assert result["solution_type"] == "multiple"


def test_solve_no_solution_raises_error() -> None:
    """Verifica que solve lanza NoSolutionError cuando no hay solución."""
    # Una ecuación inconsistente (x = x + 1) no tiene solución.
    with pytest.raises(NoSolutionError) as exc_info:
        solve_equation("x = x + 1")
    assert exc_info.value.code == "E-CAL-03"
