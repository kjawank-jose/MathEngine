# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de simplificación algebraica.

Implementa la operación `simplify` del módulo ME-M01 (Álgebra).

Flujo:
1. Parseo seguro de la expresión con safe_parser (ME-010 sección 4).
2. Ejecución con límite de tiempo con limits (ME-010 sección 7).
3. Verificación del resultado por sustitución numérica (ME-010 sección 8).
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
OPERATION_ID = "simplify"


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def simplify_expression(
    expression: str,
    *,
    variable: str | None = None,
) -> dict[str, Any]:
    """
    Simplifica una expresión algebraica.

    Args:
        expression: Expresión matemática introducida por el usuario.
        variable: Variable principal (opcional).

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009:
        - input: expresión original.
        - result: resultado simplificado como cadena.
        - result_latex: resultado en LaTeX.
        - exact: siempre True para simplify.
        - steps: pasos de resolución.
        - verification: método y resultado de verificación.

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

    # 2. Simplificación con límite de tiempo
    simplified = run_with_timeout(
        sp.simplify,
        tree,
        timeout_seconds=10,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 3. Verificación por sustitución numérica
    verification = _verify_by_substitution(tree, simplified, variable)

    # 4. Construcción del resultado
    return {
        "input": expression,
        "result": str(simplified),
        "result_latex": sp.latex(simplified),
        "exact": True,
        "steps": _build_steps(tree, simplified),
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_substitution(
    original: sp.Expr,
    simplified: sp.Expr,
    variable: str | None,
) -> dict[str, Any]:
    """
    Verifica el resultado por sustitución numérica.

    Evalúa la expresión original y la simplificada en puntos de prueba y
    compara los resultados con tolerancia numérica.

    Args:
        original: Expresión original.
        simplified: Expresión simplificada.
        variable: Variable principal.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
    # Determinar la variable a usar para la sustitución.
    if variable is not None:
        symbol = sp.Symbol(variable)
    else:
        symbols = list(original.free_symbols)
        if not symbols:
            # Sin variables, la comparación es trivial.
            return {"method": "substitution", "passed": True}
        symbol = symbols[0]

    # Puntos de prueba que evitan singularidades comunes.
    test_points = [sp.Rational(7, 3), sp.Rational(-5, 2), sp.Rational(11, 4)]

    try:
        for value in test_points:
            original_value = sp.N(original.subs(symbol, value))
            simplified_value = sp.N(simplified.subs(symbol, value))
            if not _approximately_equal(original_value, simplified_value):
                return {
                    "method": "substitution",
                    "passed": False,
                    "details": (
                        f"Discrepancia en {symbol}={value}: "
                        f"original={original_value}, simplificado={simplified_value}"
                    ),
                }
    except (ValueError, ZeroDivisionError, TypeError):
        # Si no se puede evaluar en algún punto (singularidad), se considera
        # que la verificación no es concluyente.
        return {
            "method": "substitution",
            "passed": False,
            "details": "No fue posible evaluar en todos los puntos de prueba.",
        }

    return {"method": "substitution", "passed": True}


def _approximately_equal(a: sp.Expr, b: sp.Expr, tolerance: float = 1e-10) -> bool:
    """Compara dos valores numéricos con tolerancia."""
    try:
        return bool(abs(complex(a) - complex(b)) < tolerance)
    except (ValueError, TypeError):
        # Si no son comparables como complejos (por ejemplo, infinitos),
        # se comparan simbólicamente.
        return bool(sp.simplify(a - b) == 0)


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(original: sp.Expr, simplified: sp.Expr) -> list[dict[str, Any]]:
    """
    Construye la lista de pasos de resolución.

    Para simplify, solo se documenta el paso de simplificación.
    En versiones futuras se pueden añadir pasos intermedios.
    """
    if sp.count_ops(original) == sp.count_ops(simplified):
        return []

    return [
        {
            "index": 1,
            "description": "Simplificar la expresión usando reglas algebraicas.",
            "expression": str(simplified),
        }
    ]
