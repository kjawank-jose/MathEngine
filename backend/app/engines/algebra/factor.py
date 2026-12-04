# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de factorización algebraica con pasos detallados.

Implementa la operación `factor` del módulo ME-M01 (Álgebra).
Utiliza `factor_list` de SymPy para extraer los factores y generar el procedimiento.

Conforme a ME-M01, ME-009, ME-010 y ME-011.
"""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.engines.common.limits import run_with_timeout
from app.engines.common.safe_parser import parse_expression

# ---------------------------------------------------------------------------
# Constantes del módulo
# ---------------------------------------------------------------------------

MODULE_ID = "algebra"
OPERATION_ID = "factor"


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def factor_expression(
    expression: str,
    *,
    variable: str | None = None,
) -> dict[str, Any]:
    """
    Factoriza una expresión algebraica y muestra los pasos.
    """
    # 1. Parseo seguro
    tree = parse_expression(
        expression,
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 2. Factorización con límite de tiempo
    factored = run_with_timeout(
        sp.factor,
        tree,
        timeout_seconds=10,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 3. Verificación por expansión
    verification = _verify_by_expansion(tree, factored)

    # 4. Generación de pasos
    steps = _build_steps(tree, factored, variable)

    return {
        "input": expression,
        "result": str(factored),
        "result_latex": sp.latex(factored),
        "exact": True,
        "steps": steps,
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Generación de pasos
# ---------------------------------------------------------------------------


def _build_steps(
    original: sp.Expr,
    factored: sp.Expr,
    variable: str | None,
) -> list[dict[str, Any]]:
    """Genera los pasos de la factorización."""
    if original == factored:
        return []

    steps: list[dict[str, Any]] = []
    var = sp.Symbol(variable) if variable else list(original.free_symbols)[0] if original.free_symbols else sp.Symbol("x")

    try:
        # factor_list devuelve (constante, [(factor_1, exponente_1), (factor_2, exponente_2)...])
        const, factors = sp.factor_list(original, var)
    except Exception:
        return [{"index": 1, "description": "Factorizar la expresión.", "expression": sp.latex(factored)}]

    # Paso 1: Factor común (si la constante no es 1 o hay término común)
    if const != 1:
        steps.append({
            "index": len(steps) + 1,
            "description": f"Extraer el factor constante {const}.",
            "expression": f"{const} \\cdot \\left( \\text{{...}} \\right)"
        })

    # Paso 2: Identificar los factores
    for i, (factor, exp) in enumerate(factors):
        if exp == 1:
            steps.append({
                "index": len(steps) + 1,
                "description": f"Identificar el factor {sp.latex(factor)}.",
                "expression": sp.latex(factor)
            })
        else:
            steps.append({
                "index": len(steps) + 1,
                "description": f"Identificar el factor {sp.latex(factor)} elevado a la {exp}.",
                "expression": f"\\left( {sp.latex(factor)} \\right)^{{{exp}}}"
            })

    # Paso 3: Unir los factores
    if steps:
        steps.append({
            "index": len(steps) + 1,
            "description": "Multiplicar los factores encontrados para obtener el resultado final.",
            "expression": sp.latex(factored)
        })

    return steps


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_expansion(original: sp.Expr, factored: sp.Expr) -> dict[str, Any]:
    """Verifica el resultado expandiendo la factorización y comparando."""
    try:
        expanded = sp.expand(factored)
        difference = sp.simplify(original - expanded)
        passed = bool(difference == 0)
        return {
            "method": "expand",
            "passed": passed,
            "details": None if passed else "La expansión no coincide con el original.",
        }
    except (ValueError, TypeError) as exc:
        return {
            "method": "expand",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }