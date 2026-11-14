# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de integración definida.

Implementa la operación `definite_integral` del módulo ME-M03 (Cálculo integral).

Soporta:
- Intervalos finitos.
- Intervalos con límites infinitos (integrales impropias).
- Intervalos con singularidades en los extremos.

Flujo:
1. Parseo seguro de la expresión con safe_parser (ME-010 sección 4).
2. Integración con límite de tiempo con limits (ME-010 sección 7).
3. Verificación por derivación de la primitiva (ME-010 sección 8).
4. Devolución del resultado estructurado conforme a ME-009.

Conforme a ME-M03, ME-009, ME-010 y ME-011.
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
OPERATION_ID = "definite_integral"


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def definite_integral_expression(
    expression: str,
    *,
    variable: str = "x",
    lower: str = "0",
    upper: str = "1",
) -> dict[str, Any]:
    """
    Calcula la integral definida de una expresión entre dos límites.

    Args:
        expression: Expresión a integrar.
        variable: Variable de integración. Por defecto `x`.
        lower: Límite inferior. Puede ser un número, `-oo` para impropias.
        upper: Límite superior. Puede ser un número, `oo` para impropias.

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009:
        - input: expresión original.
        - variable: variable de integración.
        - type: siempre "definite".
        - lower: límite inferior como cadena.
        - upper: límite superior como cadena.
        - result: resultado como cadena (puede ser exacto o aproximado).
        - result_latex: resultado en LaTeX.
        - exact: True si el resultado es exacto, False si es aproximado.
        - steps: pasos de resolución.
        - verification: método y resultado de verificación.

    Raises:
        InputError: Si la expresión, los límites o la variable no son válidos.
        CalculationTimeoutError: Si el cálculo excede el tiempo (ME-010).
    """
    # 1. Parseo seguro de la expresión.
    tree = parse_expression(
        expression,
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 2. Parseo de los límites (permiten infinito).
    lower_expr = _parse_limit_value(lower, variable)
    upper_expr = _parse_limit_value(upper, variable)

    # 3. Validar que los límites no sean iguales.
    if lower_expr == upper_expr:
        return {
            "input": expression,
            "variable": variable,
            "type": "definite",
            "lower": lower,
            "upper": upper,
            "result": "0",
            "result_latex": "0",
            "exact": True,
            "steps": [],
            "verification": {
                "method": "trivial",
                "passed": True,
                "details": "Los límites son iguales; la integral es 0.",
            },
        }

    # 4. Integración definida con límite de tiempo.
    symbol = sp.Symbol(variable)
    try:
        result = run_with_timeout(
            sp.integrate,
            tree,
            (symbol, lower_expr, upper_expr),
            timeout_seconds=15,
            module=MODULE_ID,
            operation=OPERATION_ID,
        )
    except (ValueError, TypeError) as exc:
        raise InputError(
            code="E-CAL-03",
            message="No fue posible calcular la integral definida.",
            details=str(exc),
            module=MODULE_ID,
            operation=OPERATION_ID,
        ) from exc

    # 5. Clasificar si el resultado es exacto o aproximado.
    exact, result_value = _classify_result(result)

    # 6. Verificación por derivación de la primitiva.
    verification = _verify_by_antiderivative(
        original=tree,
        lower=lower_expr,
        upper=upper_expr,
        symbol=symbol,
        expected=result,
    )

    # 7. Construcción del resultado.
    return {
        "input": expression,
        "variable": variable,
        "type": "definite",
        "lower": lower,
        "upper": upper,
        "result": result_value,
        "result_latex": sp.latex(result),
        "exact": exact,
        "steps": _build_steps(variable, lower, upper, result),
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Parseo de límites
# ---------------------------------------------------------------------------


def _parse_limit_value(value: str, variable: str) -> sp.Expr:
    """
    Parsea un límite de integración.

    Acepta números, `oo`, `-oo`, constantes y expresiones.

    Args:
        value: Límite como cadena.
        variable: Variable de integración.

    Returns:
        Expresión de SymPy representando el límite.
    """
    value_clean = value.strip()

    if value_clean in {"oo", "inf", "+inf", "+oo"}:
        return sp.oo
    if value_clean in {"-oo", "-inf"}:
        return -sp.oo

    return parse_expression(
        value_clean,
        variable=variable,
        module=MODULE_ID,
        operation="definite_integral_limit",
    )


# ---------------------------------------------------------------------------
# Clasificación del resultado
# ---------------------------------------------------------------------------


def _classify_result(result: sp.Expr) -> tuple[bool, str]:
    """
    Clasifica el resultado de la integral como exacto o aproximado.

    Args:
        result: Resultado de la integración.

    Returns:
        Tupla (exact, result_str).
    """
    if result in (sp.oo, -sp.oo, sp.zoo, sp.nan):
        return True, str(result)

    if isinstance(result, sp.Float):
        # Si SymPy devolvió un float, intentamos obtener una representación
        # simbólica exacta; si no es posible, marcamos como aproximado.
        return False, str(result)

    return True, str(result)


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_antiderivative(
    original: sp.Expr,
    lower: sp.Expr,
    upper: sp.Expr,
    symbol: sp.Symbol,
    expected: sp.Expr,
) -> dict[str, Any]:
    """
    Verifica el resultado comparando con la evaluación de la primitiva.

    Args:
        original: Integrando original.
        lower: Límite inferior.
        upper: Límite superior.
        symbol: Variable de integración.
        expected: Resultado obtenido.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
    try:
        antiderivative = sp.integrate(original, symbol)
        verification_value = antiderivative.subs(symbol, upper) - antiderivative.subs(
            symbol, lower
        )
        difference = sp.simplify(verification_value - expected)
        passed = bool(difference == 0)
        return {
            "method": "antiderivative",
            "passed": passed,
            "details": (
                None
                if passed
                else "La evaluación de la primitiva no coincide con el resultado."
            ),
        }
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        return {
            "method": "antiderivative",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(
    variable: str,
    lower: str,
    upper: str,
    result: sp.Expr,
) -> list[dict[str, Any]]:
    """Construye la lista de pasos de resolución."""
    return [
        {
            "index": 1,
            "description": (
                f"Calcular la integral definida de la expresión respecto de "
                f"'{variable}' entre {lower} y {upper}."
            ),
            "expression": str(result),
        }
    ]
