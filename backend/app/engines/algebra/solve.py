# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de resolución de ecuaciones algebraicas.

Implementa la operación `solve` del módulo ME-M01 (Álgebra).

Flujo:
1. Parseo seguro de la ecuación con safe_parser (ME-010 sección 4).
2. Resolución con límite de tiempo con limits (ME-010 sección 7).
3. Clasificación del tipo de solución (única, múltiple, sin solución).
4. Verificación por sustitución (ME-010 sección 8).
5. Devolución del resultado estructurado conforme a ME-009.

Conforme a ME-M01, ME-009, ME-010 y ME-011.
"""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.core.errors import NoSolutionError
from app.engines.common.limits import run_with_timeout
from app.engines.common.safe_parser import parse_expression

# ---------------------------------------------------------------------------
# Constantes del módulo
# ---------------------------------------------------------------------------

MODULE_ID = "algebra"
OPERATION_ID = "solve"


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def solve_equation(
    equation: str,
    *,
    variable: str = "x",
) -> dict[str, Any]:
    """
    Resuelve una ecuación algebraica.

    Args:
        equation: Ecuación matemática introducida por el usuario.
            Debe contener el signo `=` (por ejemplo, `x^2 - 5*x + 6 = 0`).
        variable: Variable a despejar. Por defecto `x`.

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009:
        - input: ecuación original.
        - variable: variable despejada.
        - solutions: lista de soluciones como cadenas.
        - solutions_latex: lista de soluciones en LaTeX.
        - solution_type: "unique", "multiple" o "none".
        - exact: True.
        - steps: pasos de resolución.
        - verification: método y resultado de verificación.

    Raises:
        InputError: Si la ecuación no es válida (ME-010).
        NoSolutionError: Si no se encuentra solución (E-CAL-03).
        CalculationTimeoutError: Si el cálculo excede el tiempo (ME-010).
    """
    # 1. Validar que la ecuación tenga el signo "=".
    if "=" not in equation:
        from app.core.errors import InputError

        raise InputError(
            code="E-ENT-04",
            message="La ecuación debe contener el signo igual (=).",
            details="Ejemplo: x^2 - 5*x + 6 = 0",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    # 2. Separar los lados de la ecuación.
    left_str, right_str = equation.split("=", 1)
    left = parse_expression(
        left_str.strip(),
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )
    right = parse_expression(
        right_str.strip(),
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 3. Construir la ecuación como expresión (lado izquierdo - lado derecho).
    expr = left - right

    # 4. Resolver con límite de tiempo.
    symbol = sp.Symbol(variable)
    raw_solutions = run_with_timeout(
        sp.solve,
        expr,
        symbol,
        timeout_seconds=10,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 5. Clasificar el resultado.
    solutions_list = list(raw_solutions) if raw_solutions else []
    if not solutions_list:
        raise NoSolutionError(
            message="No se encontró solución dentro de las condiciones dadas.",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    # 6. Clasificar tipo de solución.
    solution_type = "unique" if len(solutions_list) == 1 else "multiple"

    # 7. Verificación por sustitución.
    verification = _verify_solutions(expr, symbol, solutions_list)

    # 8. Construcción del resultado.
    return {
        "input": equation,
        "variable": variable,
        "solutions": [str(sol) for sol in solutions_list],
        "solutions_latex": [sp.latex(sol) for sol in solutions_list],
        "solution_type": solution_type,
        "exact": True,
        "steps": _build_steps(equation, variable, solutions_list),
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_solutions(
    expr: sp.Expr,
    symbol: sp.Symbol,
    solutions: list[sp.Expr],
) -> dict[str, Any]:
    """
    Verifica las soluciones sustituyéndolas en la ecuación original.

    Args:
        expr: Expresión a la que se iguala a cero.
        symbol: Variable de la ecuación.
        solutions: Lista de soluciones a verificar.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
    try:
        for sol in solutions:
            value = sp.simplify(expr.subs(symbol, sol))
            if value != 0:
                return {
                    "method": "substitution",
                    "passed": False,
                    "details": (
                        f"La solución {sol} no anula la ecuación "
                        f"(resultado: {value})."
                    ),
                }
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        return {
            "method": "substitution",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }

    return {"method": "substitution", "passed": True, "details": None}


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(
    equation: str,
    variable: str,
    solutions: list[sp.Expr],
) -> list[dict[str, Any]]:
    """Construye la lista de pasos de resolución."""
    return [
        {
            "index": 1,
            "description": f"Resolver la ecuación para la variable '{variable}'.",
            "expression": str(solutions),
        }
    ]
