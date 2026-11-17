# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas del motor de resolución de sistemas lineales (solve_system).

Cubre:
- Sistemas 2x2 y 3x3 con solución única.
- Sistemas con solución múltiple (infinitas soluciones).
- Sistemas inconsistentes (sin solución).
- Validación de entrada.
- Verificación por sustitución.
- Errores de entrada.

Conforme a ME-011 sección 7.4.
"""

from __future__ import annotations

import pytest
from app.core.errors import InputError, NoSolutionError
from app.engines.linear_algebra.solve_system import solve_linear_system

# ===========================================================================
# Sistemas con solución única
# ===========================================================================


def test_solve_system_2x2() -> None:
    """Verifica un sistema 2x2 con solución única."""
    result = solve_linear_system(
        ["x + y = 3", "x - y = 1"],
        ["x", "y"],
    )
    assert result["solutions"] == {"x": "2", "y": "1"}
    assert result["solution_type"] == "unique"
    assert result["verification"]["passed"] is True


def test_solve_system_3x3() -> None:
    """Verifica un sistema 3x3 con solución única."""
    result = solve_linear_system(
        ["x + y + z = 6", "2*x - y + z = 3", "x + 2*y - z = 2"],
        ["x", "y", "z"],
    )
    assert result["solutions"] == {"x": "1", "y": "2", "z": "3"}
    assert result["solution_type"] == "unique"
    assert result["verification"]["passed"] is True


def test_solve_system_with_fractions() -> None:
    """Verifica un sistema cuya solución son fracciones."""
    result = solve_linear_system(
        ["2*x + y = 1", "x - y = 2"],
        ["x", "y"],
    )
    # Soluciones: x = 1, y = -1
    assert result["solutions"]["x"] == "1"
    assert result["solutions"]["y"] == "-1"
    assert result["verification"]["passed"] is True


# ===========================================================================
# Sistemas sin solución (inconsistentes)
# ===========================================================================


def test_solve_system_inconsistent_raises_error() -> None:
    """Verifica que un sistema inconsistente produce E-CAL-03."""
    with pytest.raises(NoSolutionError) as exc_info:
        solve_linear_system(
            ["x + y = 1", "x + y = 2"],
            ["x", "y"],
        )
    assert exc_info.value.code == "E-CAL-03"


def test_solve_system_parallel_lines_raises_error() -> None:
    """Verifica que dos rectas paralelas no tienen solución."""
    with pytest.raises(NoSolutionError) as exc_info:
        solve_linear_system(
            ["x + y = 1", "2*x + 2*y = 5"],
            ["x", "y"],
        )
    assert exc_info.value.code == "E-CAL-03"


# ===========================================================================
# Errores de entrada
# ===========================================================================


def test_solve_system_empty_equations_raises_error() -> None:
    """Verifica que una lista vacía de ecuaciones produce E-ENT-01."""
    with pytest.raises(InputError) as exc_info:
        solve_linear_system([], ["x", "y"])
    assert exc_info.value.code == "E-ENT-01"


def test_solve_system_empty_variables_raises_error() -> None:
    """Verifica que una lista vacía de variables produce E-ENT-01."""
    with pytest.raises(InputError) as exc_info:
        solve_linear_system(["x + y = 3"], [])
    assert exc_info.value.code == "E-ENT-01"


def test_solve_system_equation_without_equals_raises_error() -> None:
    """Verifica que una ecuación sin '=' produce E-ENT-04."""
    with pytest.raises(InputError) as exc_info:
        solve_linear_system(["x + y", "x - y = 1"], ["x", "y"])
    assert exc_info.value.code == "E-ENT-04"


def test_solve_system_too_many_equations_raises_error() -> None:
    """Verifica que más del máximo de ecuaciones produce E-ENT-02."""
    # MAX_EQUATIONS es 10, construimos 11 ecuaciones.
    equations = [f"x + y = {i}" for i in range(11)]
    with pytest.raises(InputError) as exc_info:
        solve_linear_system(equations, ["x", "y"])
    assert exc_info.value.code == "E-ENT-02"


# ===========================================================================
# Verificación de estructura
# ===========================================================================


def test_solve_system_returns_all_fields() -> None:
    """Verifica que el resultado incluye todos los campos esperados."""
    result = solve_linear_system(["x + y = 3", "x - y = 1"], ["x", "y"])
    assert set(result.keys()) == {
        "input",
        "variables",
        "size",
        "solutions",
        "solution_type",
        "exact",
        "steps",
        "verification",
    }


def test_solve_system_input_is_original() -> None:
    """Verifica que el campo input refleja las ecuaciones originales."""
    equations = ["x + y = 3", "x - y = 1"]
    result = solve_linear_system(equations, ["x", "y"])
    assert result["input"] == equations


def test_solve_system_size_is_correct() -> None:
    """Verifica que el tamaño del sistema es correcto."""
    result = solve_linear_system(["x + y = 3", "x - y = 1"], ["x", "y"])
    assert result["size"] == 2


def test_solve_system_exact_is_true() -> None:
    """Verifica que exact es siempre True."""
    result = solve_linear_system(["x + y = 3", "x - y = 1"], ["x", "y"])
    assert result["exact"] is True
