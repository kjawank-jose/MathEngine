# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de derivación simbólica con pasos detallados.

Implementa la operación `differentiate` del módulo ME-M02 (Cálculo diferencial).
Utiliza un recorrido del árbol de expresión (AST) para generar el procedimiento paso a paso.

Conforme a ME-M02, ME-009, ME-010 y ME-011.
"""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.core.errors import InputError
from app.engines.common.limits import run_with_timeout
from app.engines.common.safe_parser import parse_expression

# ---------------------------------------------------------------------------
# Constantes del módulo
# ---------------------------------------------------------------------------

MODULE_ID = "calculus"
OPERATION_ID = "differentiate"
MAX_ORDER = 10


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def differentiate_expression(
    expression: str,
    *,
    variable: str = "x",
    order: int = 1,
) -> dict[str, Any]:
    """
    Deriva una expresión simbólica y muestra los pasos detallados.
    """
    # 1. Validar el orden de la derivada.
    if order < 1:
        raise InputError(
            code="E-ENT-04",
            message="El orden de la derivada debe ser mayor o igual a 1.",
            details=f"Orden recibido: {order}",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )
    if order > MAX_ORDER:
        raise InputError(
            code="E-ENT-04",
            message="El orden de la derivada excede el máximo permitido.",
            details=f"Orden máximo: {MAX_ORDER}. Orden recibido: {order}",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    # 2. Parseo seguro.
    tree = parse_expression(
        expression,
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 3. Derivación con límite de tiempo.
    symbol = sp.Symbol(variable)
    derivative = run_with_timeout(
        sp.diff,
        tree,
        symbol,
        order,
        timeout_seconds=10,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 4. Verificación por integración (si es de primer orden).
    verification = _verify_by_integration(
        original=tree,
        derivative=derivative,
        symbol=symbol,
        order=order,
    )

    # 5. Construcción del resultado con pasos.
    steps = _build_steps(tree, variable, order, derivative)

    return {
        "input": expression,
        "variable": variable,
        "order": order,
        "result": str(derivative),
        "result_latex": sp.latex(derivative),
        "exact": True,
        "steps": steps,
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Generación de pasos (AST Traversal)
# ---------------------------------------------------------------------------


def _build_steps(
    tree: sp.Expr, variable: str, order: int, derivative: sp.Expr
) -> list[dict[str, Any]]:
    """
    Genera los pasos de resolución recorriendo el árbol de expresión.
    """
    if order > 1:
        return [
            {
                "index": 1,
                "description": f"Calcular la derivada de orden {order} aplicando el proceso {order} veces.",
                "expression": sp.latex(derivative),
            }
        ]

    steps_data: list[dict[str, str]] = []
    var = sp.Symbol(variable)

    def traverse(node: sp.Expr) -> None:
        if not node.has(var):
            return

        if isinstance(node, sp.Add):
            steps_data.append({
                "description": "Aplicar la regla de la suma: derivar cada término de la expresión.",
                "expression": f"\\frac{{d}}{{d{variable}}} \\left( {sp.latex(node)} \\right)"
            })
            for arg in node.args:
                traverse(arg)

        elif isinstance(node, sp.Mul):
            consts = [arg for arg in node.args if not arg.has(var)]
            vars_ = [arg for arg in node.args if arg.has(var)]
            if consts:
                steps_data.append({
                    "description": "Aplicar la regla del múltiplo constante: extraer la constante.",
                    "expression": f"{sp.latex(sp.Mul(*consts))} \\cdot \\frac{{d}}{{d{variable}}} \\left( {sp.latex(sp.Mul(*vars_))} \\right)"
                })
            else:
                steps_data.append({
                    "description": "Aplicar la regla del producto para derivar el producto de funciones.",
                    "expression": f"\\frac{{d}}{{d{variable}}} \\left( {sp.latex(node)} \\right)"
                })
            for arg in node.args:
                traverse(arg)

        elif isinstance(node, sp.Pow):
            base, exp = node.args
            if base.has(var) and not exp.has(var):
                steps_data.append({
                    "description": f"Aplicar la regla de la potencia a {sp.latex(base)}.",
                    "expression": f"{sp.latex(exp)} \\cdot {sp.latex(base)}^{{{sp.latex(exp-1)}}}"
                })
                traverse(base)
            elif exp.has(var):
                steps_data.append({
                    "description": f"Aplicar la regla de la cadena y exponencial a {sp.latex(node)}.",
                    "expression": f"\\frac{{d}}{{d{variable}}} \\left( {sp.latex(node)} \\right)"
                })
                traverse(base)
                traverse(exp)

        elif isinstance(node, sp.Function):
            steps_data.append({
                "description": f"Derivar la función {sp.latex(node)} aplicando su regla correspondiente.",
                "expression": f"\\frac{{d}}{{d{variable}}} \\left( {sp.latex(node)} \\right)"
            })
            for arg in node.args:
                traverse(arg)

    traverse(tree)

    if not steps_data:
        steps_data.append({
            "description": "Aplicar las reglas básicas de derivación.",
            "expression": sp.latex(derivative)
        })

    return [
        {"index": i, "description": s["description"], "expression": s["expression"]}
        for i, s in enumerate(steps_data, start=1)
    ]


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_integration(
    original: sp.Expr,
    derivative: sp.Expr,
    symbol: sp.Symbol,
    order: int,
) -> dict[str, Any]:
    """Verifica el resultado integrando la derivada."""
    try:
        integrated = derivative
        for _ in range(order):
            integrated = sp.integrate(integrated, symbol)

        difference = sp.simplify(original - integrated)
        if sp.simplify(sp.diff(difference, symbol)) == 0:
            return {"method": "integrate", "passed": True, "details": None}
        return {
            "method": "integrate",
            "passed": False,
            "details": "La integral de la derivada no coincide con el original.",
        }
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        return {
            "method": "integrate",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }