# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de resolución de ecuaciones algebraicas con pasos detallados.

Implementa la operación `solve` del módulo ME-M01 (Álgebra).
Analiza el grado del polinomio para generar un procedimiento adaptado
(despeje lineal, fórmula cuadrática o método general).

Conforme a ME-M01, ME-009, ME-010 y ME-011.
"""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.core.errors import InputError, NoSolutionError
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
    Resuelve una ecuación algebraica y muestra los pasos.
    """
    if "=" not in equation:
        raise InputError(
            code="E-ENT-04",
            message="La ecuación debe contener el signo igual (=).",
            details="Ejemplo: x^2 - 5*x + 6 = 0",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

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

    expr = left - right
    symbol = sp.Symbol(variable)

    # Resolver
    raw_solutions = run_with_timeout(
        sp.solve,
        expr,
        symbol,
        timeout_seconds=10,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    solutions_list = list(raw_solutions) if raw_solutions else []
    if not solutions_list:
        raise NoSolutionError(
            message="No se encontró solución dentro de las condiciones dadas.",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    solution_type = "unique" if len(solutions_list) == 1 else "multiple"
    verification = _verify_solutions(expr, symbol, solutions_list)

    # Generar pasos
    steps = _build_steps(expr, symbol, variable, solutions_list)

    return {
        "input": equation,
        "variable": variable,
        "solutions": [str(sol) for sol in solutions_list],
        "solutions_latex": [sp.latex(sol) for sol in solutions_list],
        "solution_type": solution_type,
        "exact": True,
        "steps": steps,
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Generación de pasos
# ---------------------------------------------------------------------------


def _build_steps(
    expr: sp.Expr,
    symbol: sp.Symbol,
    variable: str,
    solutions: list[sp.Expr],
) -> list[dict[str, Any]]:
    """Genera los pasos de resolución según el grado de la ecuación."""
    steps: list[dict[str, Any]] = []

    # Paso 1: Forma estándar (igualar a cero)
    steps.append({
        "index": len(steps) + 1,
        "description": "Reescribir la ecuación igualando todos los términos a cero.",
        "expression": f"{sp.latex(expr)} = 0"
    })

    # Intentar identificar el grado del polinomio
    try:
        poly = sp.Poly(expr, symbol)
        degree = poly.degree()

        if degree == 1:
            # Ecuación lineal: ax + b = 0
            a, b = poly.all_coeffs()
            steps.append({
                "index": len(steps) + 1,
                "description": "Identificar la ecuación como lineal de la forma $ax + b = 0$.",
                "expression": f"{sp.latex(a)}{variable} + {sp.latex(b)} = 0"
            })
            steps.append({
                "index": len(steps) + 1,
                "description": "Despejar el término con la variable pasando la constante al otro lado.",
                "expression": f"{sp.latex(a)}{variable} = {sp.latex(-b)}"
            })
            steps.append({
                "index": len(steps) + 1,
                "description": f"Dividir ambos lados entre {sp.latex(a)} para obtener la solución.",
                "expression": f"{variable} = {sp.latex(-b/a)}"
            })

        elif degree == 2:
            # Ecuación cuadrática: ax^2 + bx + c = 0
            a, b, c = poly.all_coeffs()
            steps.append({
                "index": len(steps) + 1,
                "description": "Identificar los coeficientes de la ecuación cuadrática.",
                "expression": f"a = {sp.latex(a)}, \\quad b = {sp.latex(b)}, \\quad c = {sp.latex(c)}"
            })
            delta = b**2 - 4*a*c
            steps.append({
                "index": len(steps) + 1,
                "description": "Calcular el discriminante (b^2 - 4ac).",
                "expression": f"\\Delta = ({sp.latex(b)})^2 - 4({sp.latex(a)})({sp.latex(c)}) = {sp.latex(delta)}"
            })
            steps.append({
                "index": len(steps) + 1,
                "description": "Aplicar la fórmula general cuadrática.",
                "expression": f"{variable} = \\frac{{-({sp.latex(b)}) \\pm \\sqrt{{{sp.latex(delta)}}}}}{{2({sp.latex(a)})}}"
            })

        else:
            # Grado superior o no polinómico
            steps.append({
                "index": len(steps) + 1,
                "description": f"Resolver la ecuación de grado {degree} utilizando factorización o métodos algebraicos.",
                "expression": f"{sp.latex(expr)} = 0"
            })

    except Exception:
        # Fallback si no es un polinomio estándar (ej. trigonométrico, exponencial)
        steps.append({
            "index": len(steps) + 1,
            "description": "Resolver la ecuación utilizando métodos de álgebra simbólica.",
            "expression": f"{sp.latex(expr)} = 0"
        })

    # Paso final: mostrar las soluciones
    sol_latex = ", ".join([f"{variable} = {sp.latex(s)}" for s in solutions])
    steps.append({
        "index": len(steps) + 1,
        "description": "Obtener las soluciones finales de la ecuación.",
        "expression": sol_latex
    })

    return steps


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_solutions(
    expr: sp.Expr,
    symbol: sp.Symbol,
    solutions: list[sp.Expr],
) -> dict[str, Any]:
    """Verifica las soluciones sustituyéndolas en la ecuación original."""
    try:
        for sol in solutions:
            value = sp.simplify(expr.subs(symbol, sol))
            if value != 0:
                return {
                    "method": "substitution",
                    "passed": False,
                    "details": f"La solución {sol} no anula la ecuación (resultado: {value}).",
                }
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        return {
            "method": "substitution",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }
    return {"method": "substitution", "passed": True, "details": None}