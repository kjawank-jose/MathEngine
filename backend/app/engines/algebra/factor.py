# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de factorización algebraica.

Implementa la operación `factor` del módulo ME-M01 (Álgebra).

Flujo:
1. Parseo seguro de la expresión con safe_parser (ME-010 sección 4).
2. Ejecución con límite de tiempo con limits (ME-010 sección 7).
3. Verificación del resultado por expansión (ME-010 sección 8).
4. Devolución del resultado estructurado conforme a ME-009.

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
    Factoriza una expresión algebraica.

    Args:
        expression: Expresión matemática introducida por el usuario.
        variable: Variable principal (opcional).

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009.

    Raises:
        InputError: Si la expresión no es válida (ME-010).
        CalculationTimeoutError: Si el cálculo excede el tiempo (ME-010).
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

    # 4. Construcción del resultado
    return {
        "input": expression,
        "result": str(factored),
        "result_latex": sp.latex(factored),
        "exact": True,
        "steps": _build_steps(tree, factored),
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_expansion(original: sp.Expr, factored: sp.Expr) -> dict[str, Any]:
    """
    Verifica el resultado expandiendo la factorización y comparando.

    Args:
        original: Expresión original.
        factored: Expresión factorizada.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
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


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(original: sp.Expr, factored: sp.Expr) -> list[dict[str, Any]]:
    """Construye la lista de pasos de resolución."""
    if sp.expand(factored) == factored:
        return []

    return [
        {
            "index": 1,
            "description": "Factorizar la expresión usando reglas algebraicas.",
            "expression": str(factored),
        }
    ]
