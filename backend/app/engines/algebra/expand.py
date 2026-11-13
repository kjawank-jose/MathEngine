# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de expansión algebraica.

Implementa la operación `expand` del módulo ME-M01 (Álgebra).

Flujo:
1. Parseo seguro de la expresión con safe_parser (ME-010 sección 4).
2. Ejecución con límite de tiempo con limits (ME-010 sección 7).
3. Verificación del resultado por factorización (ME-010 sección 8).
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
OPERATION_ID = "expand"


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def expand_expression(
    expression: str,
    *,
    variable: str | None = None,
) -> dict[str, Any]:
    """
    Expande una expresión algebraica.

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

    # 2. Expansión con límite de tiempo
    expanded = run_with_timeout(
        sp.expand,
        tree,
        timeout_seconds=10,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 3. Verificación por factorización
    verification = _verify_by_factor(original=tree, expanded=expanded)

    # 4. Construcción del resultado
    return {
        "input": expression,
        "result": str(expanded),
        "result_latex": sp.latex(expanded),
        "exact": True,
        "steps": _build_steps(original=tree, expanded=expanded),
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_factor(original: sp.Expr, expanded: sp.Expr) -> dict[str, Any]:
    """
    Verifica el resultado factorizando la expresión expandida y comparando.

    Args:
        original: Expresión original.
        expanded: Expresión expandida.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
    try:
        factored = sp.factor(expanded)
        difference = sp.simplify(original - factored)
        passed = bool(difference == 0)
        return {
            "method": "factor",
            "passed": passed,
            "details": (
                None if passed else "La factorización no coincide con el original."
            ),
        }
    except (ValueError, TypeError) as exc:
        return {
            "method": "factor",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(original: sp.Expr, expanded: sp.Expr) -> list[dict[str, Any]]:
    """Construye la lista de pasos de resolución."""
    # Si el resultado es idéntico al árbol original, no hubo expansión.
    if original == expanded:
        return []

    # Si la expresión expandida tiene las mismas operaciones que la original,
    # tampoco hubo expansión real.
    if str(original) == str(expanded):
        return []

    return [
        {
            "index": 1,
            "description": "Expandir la expresión usando reglas algebraicas.",
            "expression": str(expanded),
        }
    ]
