# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de integración simbólica (integral indefinida).

Implementa la operación `integrate` del módulo ME-M03 (Cálculo integral).

Flujo:
1. Parseo seguro de la expresión con safe_parser (ME-010 sección 4).
2. Integración con límite de tiempo con limits (ME-010 sección 7).
3. Verificación del resultado por derivación (ME-010 sección 8).
4. Devolución del resultado estructurado conforme a ME-009.

Conforme a ME-M03, ME-009, ME-010 y ME-011.
"""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.engines.common.limits import run_with_timeout
from app.engines.common.safe_parser import parse_expression

# ---------------------------------------------------------------------------
# Constantes del módulo
# ---------------------------------------------------------------------------

MODULE_ID = "calculus"
OPERATION_ID = "integrate"


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def integrate_expression(
    expression: str,
    *,
    variable: str = "x",
) -> dict[str, Any]:
    """
    Calcula la integral indefinida de una expresión.

    Args:
        expression: Expresión a integrar.
        variable: Variable de integración. Por defecto `x`.

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009:
        - input: expresión original.
        - variable: variable de integración.
        - type: siempre "indefinite".
        - result: integral como cadena (incluye + C).
        - result_latex: integral en LaTeX.
        - exact: siempre True.
        - steps: pasos de resolución.
        - verification: método y resultado de verificación.

    Raises:
        InputError: Si la expresión o la variable no son válidas.
        CalculationTimeoutError: Si el cálculo excede el tiempo (ME-010).
    """
    # 1. Parseo seguro.
    tree = parse_expression(
        expression,
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 2. Integración con límite de tiempo.
    symbol = sp.Symbol(variable)
    integral = run_with_timeout(
        sp.integrate,
        tree,
        symbol,
        timeout_seconds=10,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 3. Verificación por derivación.
    verification = _verify_by_differentiation(
        original=tree,
        integral=integral,
        symbol=symbol,
    )

    # 4. Construcción del resultado.
    result_with_c = f"{integral} + C"
    result_latex_with_c = f"{sp.latex(integral)} + C"

    return {
        "input": expression,
        "variable": variable,
        "type": "indefinite",
        "result": result_with_c,
        "result_latex": result_latex_with_c,
        "exact": True,
        "steps": _build_steps(variable, integral),
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_differentiation(
    original: sp.Expr,
    integral: sp.Expr,
    symbol: sp.Symbol,
) -> dict[str, Any]:
    """
    Verifica el resultado derivando la integral y comparando con el original.

    Args:
        original: Integrando original.
        integral: Resultado de la integración.
        symbol: Variable de integración.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
    try:
        derivative = sp.diff(integral, symbol)
        difference = sp.simplify(original - derivative)
        passed = bool(difference == 0)
        return {
            "method": "differentiate",
            "passed": passed,
            "details": (
                None
                if passed
                else "La derivada de la integral no coincide con el integrando."
            ),
        }
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        return {
            "method": "differentiate",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(variable: str, integral: sp.Expr) -> list[dict[str, Any]]:
    """Construye la lista de pasos de resolución."""
    return [
        {
            "index": 1,
            "description": (
                f"Integrar la expresión respecto de '{variable}' "
                "usando reglas de integración."
            ),
            "expression": str(integral),
        }
    ]
