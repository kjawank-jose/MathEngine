# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de resolución de Ecuaciones Diferenciales Ordinarias (EDO).
"""

from __future__ import annotations

import re
from typing import Any

import sympy as sp
from sympy.solvers.ode import classify_ode

from app.core.errors import InputError
from app.engines.common.limits import run_with_timeout

MODULE_ID = "differential_equations"
OPERATION_ID = "solve_ode"


def solve_ode_expression(
    equation: str,
    *,
    function_name: str = "y",
    variable_name: str = "x",
) -> dict[str, Any]:
    """Resuelve una EDO de forma simbólica y genera pasos."""
    # 1. Definir los símbolos y la clase de la función
    x = sp.Symbol(variable_name)
    y_func = sp.Function(function_name)  # <-- CORREGIDO: La clase, no la instancia
    y = y_func(x)

    # 2. Parsear la ecuación (reemplazar y' por Derivative(y(x), x))
    eq_parsed = equation.replace(f"{function_name}''", f"Derivative({function_name}({variable_name}), {variable_name}, 2)")
    eq_parsed = eq_parsed.replace(f"{function_name}'", f"Derivative({function_name}({variable_name}), {variable_name})")
    
    # Reemplazar la función sola (ej. 'y' por 'y(x)') sin afectar las derivadas
    eq_parsed = re.sub(rf"(?<![\w\(]){function_name}(?![\w\(])", f"{function_name}({variable_name})", eq_parsed)

    # 3. Separar lados de la ecuación
    if "=" in eq_parsed:
        lhs_str, rhs_str = eq_parsed.split("=", 1)
    else:
        lhs_str, rhs_str = eq_parsed, "0"

    # 4. Parsear usando un diccionario local correcto
    local_vars = {
        variable_name: x,
        function_name: y_func,  # <-- CORREGIDO: Pasamos la clase sp.Function
        "Derivative": sp.Derivative,
    }

    try:
        lhs = sp.parse_expr(lhs_str.strip(), local_dict=local_vars)
        rhs = sp.parse_expr(rhs_str.strip(), local_dict=local_vars)
    except Exception as exc:
        raise InputError(
            code="E-ENT-04",
            message="Sintaxis inválida en la ecuación diferencial.",
            details=str(exc),
            module=MODULE_ID,
            operation=OPERATION_ID,
        ) from exc

    eq = sp.Eq(lhs, rhs)

    # 5. Resolver con límite de tiempo
    try:
        solution = run_with_timeout(
            sp.dsolve,
            eq,
            y,
            timeout_seconds=15,
            module=MODULE_ID,
            operation=OPERATION_ID,
        )
    except Exception as exc:
        raise InputError(
            code="E-CAL-03",
            message="No se pudo resolver la ecuación diferencial.",
            details=str(exc),
            module=MODULE_ID,
            operation=OPERATION_ID,
        ) from exc

    # 6. Clasificar la EDO para los pasos
    steps = _build_steps(eq, y, variable_name, solution)

    # 7. Verificación
    verification = _verify_solution(eq, y, solution)

    return {
        "input": equation,
        "function": function_name,
        "variable": variable_name,
        "result": str(solution),
        "result_latex": sp.latex(solution),
        "exact": True,
        "steps": steps,
        "verification": verification,
    }


def _build_steps(eq: sp.Eq, y: sp.Function, var: str, solution: sp.Eq) -> list[dict[str, Any]]:
    """Genera los pasos basados en la clasificación de la EDO."""
    steps: list[dict[str, Any]] = []
    
    try:
        classifications = classify_ode(eq, y)
        hints = [c for c in classifications if c not in ("1st_linear", "1st_exact", "all", "best", "default")]
        if not hints:
            hints = list(classifications)
        
        hint_text = hints[0].replace("_", " ").title() if hints else "Método general"
        order = sp.ode_order(eq, y)
        
        steps.append({
            "index": 1,
            "description": f"Identificar el tipo de ecuación: EDO de orden {order}.",
            "expression": f"\\text{{Orden {order}}}"
        })
        
        steps.append({
            "index": 2,
            "description": f"Aplicar el método de resolución: {hint_text}.",
            "expression": sp.latex(eq)
        })
        
    except Exception:
        steps.append({
            "index": 1,
            "description": "Resolver la ecuación diferencial utilizando métodos simbólicos.",
            "expression": sp.latex(eq)
        })

    steps.append({
        "index": len(steps) + 1,
        "description": "Obtener la solución general de la ecuación diferencial.",
        "expression": sp.latex(solution)
    })
    
    return steps


def _verify_solution(eq: sp.Eq, y: sp.Function, solution: sp.Eq) -> dict[str, Any]:
    """Verifica la solución sustituyéndola en la EDO."""
    try:
        sol_expr = solution.rhs
        diff_eq = eq.lhs - eq.rhs
        substituted = diff_eq.subs(y, sol_expr)
        simplified = sp.simplify(substituted)
        
        passed = bool(simplified == 0 or sp.simplify(sp.diff(simplified, sp.Symbol('x'))) == 0)
        
        return {
            "method": "substitution",
            "passed": passed,
            "details": None if passed else "La solución no satisface la ecuación original."
        }
    except Exception as exc:
        return {
            "method": "substitution",
            "passed": False,
            "details": f"No fue posible verificar: {exc}"
        }