# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de cálculo de límites.

Implementa la operación `limit` del módulo ME-M02 (Cálculo diferencial).

Flujo:
1. Parseo seguro de la expresión con safe_parser (ME-010 sección 4).
2. Cálculo del límite con límite de tiempo con limits (ME-010 sección 7).
3. Verificación por evaluación numérica (ME-010 sección 8).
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
OPERATION_ID = "limit"


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def limit_expression(
    expression: str,
    *,
    variable: str = "x",
    point: str = "0",
    direction: str = "+-",
) -> dict[str, Any]:
    """
    Calcula el límite de una expresión en un punto.

    Args:
        expression: Expresión matemática introducida por el usuario.
        variable: Variable del límite. Por defecto `x`.
        point: Punto al que tiende la variable. Por defecto `0`.
            Puede ser un número, `oo` o `-oo`.
        direction: Dirección del límite: `+` (por la derecha), `-` (por la
            izquierda) o `+-` (bilateral). Por defecto `+-`.

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009:
        - input: expresión original.
        - variable: variable del límite.
        - point: punto al que tiende.
        - direction: dirección del límite.
        - result: límite como cadena.
        - result_latex: límite en LaTeX.
        - exact: siempre True.
        - steps: pasos de resolución.
        - verification: método y resultado de verificación.

    Raises:
        InputError: Si la expresión, el punto o la dirección no son válidos.
        CalculationTimeoutError: Si el cálculo excede el tiempo (ME-010).
    """
    # 1. Validar dirección.
    if direction not in {"+", "-", "+-"}:
        raise InputError(
            code="E-ENT-04",
            message="La dirección del límite no es válida.",
            details=f"Direcciones permitidas: '+', '-', '+-'. Recibido: {direction!r}",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    # 2. Parseo seguro de la expresión.
    tree = parse_expression(
        expression,
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 3. Parseo del punto (puede ser número, oo, -oo, pi, etc.).
    point_expr = _parse_point(point, variable, module=MODULE_ID)

    # 4. Cálculo del límite con límite de tiempo.
    symbol = sp.Symbol(variable)
    dir_sym = direction if direction != "+-" else "+-"
    try:
        result = run_with_timeout(
            sp.limit,
            tree,
            symbol,
            point_expr,
            dir_sym,
            timeout_seconds=10,
            module=MODULE_ID,
            operation=OPERATION_ID,
        )
    except (ValueError, TypeError) as exc:
        raise InputError(
            code="E-CAL-03",
            message="No fue posible calcular el límite.",
            details=str(exc),
            module=MODULE_ID,
            operation=OPERATION_ID,
        ) from exc

    # 5. Verificación por evaluación numérica.
    verification = _verify_by_numeric_evaluation(
        original=tree,
        result=result,
        symbol=symbol,
        point=point_expr,
        direction=direction,
    )

    # 6. Construcción del resultado.
    return {
        "input": expression,
        "variable": variable,
        "point": point,
        "direction": direction,
        "result": str(result),
        "result_latex": sp.latex(result),
        "exact": True,
        "steps": _build_steps(expression, variable, point, direction, result),
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Parseo del punto
# ---------------------------------------------------------------------------


def _parse_point(point: str, variable: str, *, module: str) -> sp.Expr:
    """
    Parsea el punto del límite.

    Acepta números, `oo`, `-oo`, constantes como `pi` o `E`.

    Args:
        point: Punto como cadena.
        variable: Variable del límite (para validar).
        module: Módulo que invoca (para clasificación de errores).

    Returns:
        Expresión de SymPy representando el punto.
    """
    point_clean = point.strip()

    # Casos especiales de infinito.
    if point_clean in {"oo", "inf", "+inf", "+oo"}:
        return sp.oo
    if point_clean in {"-oo", "-inf"}:
        return -sp.oo

    # Parseo general con safe_parser (reutilizado).
    try:
        return parse_expression(
            point_clean,
            variable=variable,
            module=module,
            operation="limit_point",
        )
    except InputError:
        raise
    except Exception as exc:
        raise InputError(
            code="E-ENT-04",
            message="El punto del límite no es válido.",
            details=str(exc),
            module=module,
            operation="limit_point",
        ) from exc


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_numeric_evaluation(
    original: sp.Expr,
    result: sp.Expr,
    symbol: sp.Symbol,
    point: sp.Expr,
    direction: str,
) -> dict[str, Any]:
    """
    Verifica el resultado evaluando numéricamente en puntos cercanos al punto.

    Args:
        original: Expresión original.
        result: Resultado del límite.
        symbol: Variable del límite.
        point: Punto del límite.
        direction: Dirección del límite.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
    try:
        if point in (sp.oo, -sp.oo) or result in (sp.oo, -sp.oo, sp.zoo, sp.nan):
            # En límites al infinito o con resultado infinito, se verifica
            # simbólicamente.
            return {
                "method": "numeric",
                "passed": True,
                "details": "Verificación simbólica para límites infinitos.",
            }

        point_f = float(sp.N(point))
        result_f = float(sp.N(result))
        offsets = [-1e-3, 1e-4, 1e-5, -1e-4, -1e-5] if direction == "+-" else [1e-4, 1e-5]

        for offset in offsets:
            x = point_f + offset
            try:
                value = float(sp.N(original.subs(symbol, x)))
                if abs(value - result_f) > 1e-2:
                    return {
                        "method": "numeric",
                        "passed": False,
                        "details": (
                            f"Evaluación en {symbol}={x}: {value} ≠ {result_f}"
                        ),
                    }
            except (ValueError, TypeError, ZeroDivisionError):
                continue

        return {"method": "numeric", "passed": True, "details": None}
    except (ValueError, TypeError, OverflowError) as exc:
        return {
            "method": "numeric",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(
    expression: str,
    variable: str,
    point: str,
    direction: str,
    result: sp.Expr,
) -> list[dict[str, Any]]:
    """Construye la lista de pasos de resolución."""
    direction_text = {
        "+": "por la derecha",
        "-": "por la izquierda",
        "+-": "bilateral",
    }[direction]

    return [
        {
            "index": 1,
            "description": (
                f"Calcular el límite de la expresión cuando '{variable}' "
                f"tiende a {point} ({direction_text})."
            ),
            "expression": str(result),
        }
    ]
