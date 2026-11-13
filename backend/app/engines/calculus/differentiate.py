# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de derivación simbólica.

Implementa la operación `differentiate` del módulo ME-M02 (Cálculo diferencial).

Flujo:
1. Parseo seguro de la expresión con safe_parser (ME-010 sección 4).
2. Derivación con límite de tiempo con limits (ME-010 sección 7).
3. Verificación del resultado por integración (ME-010 sección 8).
4. Devolución del resultado estructurado conforme a ME-009.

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
    Deriva una expresión simbólica.

    Args:
        expression: Expresión matemática introducida por el usuario.
        variable: Variable de derivación. Por defecto `x`.
        order: Orden de la derivada (1 = primera derivada). Por defecto 1.

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009:
        - input: expresión original.
        - variable: variable de derivación.
        - order: orden de la derivada.
        - result: derivada como cadena.
        - result_latex: derivada en LaTeX.
        - exact: siempre True.
        - steps: pasos de resolución.
        - verification: método y resultado de verificación.

    Raises:
        InputError: Si la expresión, la variable o el orden no son válidos.
        CalculationTimeoutError: Si el cálculo excede el tiempo (ME-010).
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

    # 2. Parseo seguro
    tree = parse_expression(
        expression,
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 3. Derivación con límite de tiempo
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

    # 4. Verificación por integración
    verification = _verify_by_integration(
        original=tree,
        derivative=derivative,
        symbol=symbol,
        order=order,
    )

    # 5. Construcción del resultado
    return {
        "input": expression,
        "variable": variable,
        "order": order,
        "result": str(derivative),
        "result_latex": sp.latex(derivative),
        "exact": True,
        "steps": _build_steps(expression, variable, order, derivative),
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_integration(
    original: sp.Expr,
    derivative: sp.Expr,
    symbol: sp.Symbol,
    order: int,
) -> dict[str, Any]:
    """
    Verifica el resultado integrando la derivada y comparando con el original.

    Para una derivada de orden n, se integra n veces y se compara con la
    expresión original (salvo constantes de integración).

    Args:
        original: Expresión original.
        derivative: Derivada calculada.
        symbol: Variable de derivación.
        order: Orden de la derivada.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
    try:
        integrated = derivative
        for _ in range(order):
            integrated = sp.integrate(integrated, symbol)

        # La integral de la derivada debe coincidir con la original salvo
        # una constante. Comparamos las derivadas de ambas para eliminar
        # la ambigüedad de la constante de integración.
        difference = sp.simplify(original - integrated)
        if sp.simplify(sp.diff(difference, symbol)) == 0:
            return {
                "method": "integrate",
                "passed": True,
                "details": None,
            }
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


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(
    expression: str,
    variable: str,
    order: int,
    derivative: sp.Expr,
) -> list[dict[str, Any]]:
    """Construye la lista de pasos de resolución."""
    if order == 1:
        description = (
            f"Derivar la expresión respecto de '{variable}' "
            "usando reglas de derivación."
        )
    else:
        description = (
            f"Derivar la expresión {order} veces respecto de '{variable}' "
            "usando reglas de derivación."
        )

    return [
        {
            "index": 1,
            "description": description,
            "expression": str(derivative),
        }
    ]
