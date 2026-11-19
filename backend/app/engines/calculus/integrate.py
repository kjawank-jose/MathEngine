# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de integración simbólica (integral indefinida) con pasos detallados.

Implementa la operación `integrate` del módulo ME-M03 (Cálculo integral).
Utiliza `manualintegrate` de SymPy para generar el procedimiento paso a paso.

Flujo:
1. Parseo seguro de la expresión con safe_parser (ME-010 sección 4).
2. Evaluación del árbol para que manualintegrate pueda procesarlo.
3. Integración con límite de tiempo con limits (ME-010 sección 7).
4. Extracción de pasos con `integral_steps` y traducción a texto legible.
5. Verificación del resultado por derivación (ME-010 sección 8).
6. Devolución del resultado estructurado conforme a ME-009.

Conforme a ME-M03, ME-009, ME-010 y ME-011.
"""

from __future__ import annotations

from typing import Any

import sympy as sp
from sympy.integrals.manualintegrate import integral_steps, manualintegrate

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
    Calcula la integral indefinida de una expresión con pasos detallados.

    Args:
        expression: Expresión a integrar.
        variable: Variable de integración. Por defecto `x`.

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009.
    """
    # 1. Parseo seguro.
    tree = parse_expression(
        expression,
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 2. Evaluar el árbol para que manualintegrate pueda procesarlo.
    tree_evaluated = sp.expand(tree)

    # 3. Integración con límite de tiempo.
    symbol = sp.Symbol(variable)

    try:
        integral = run_with_timeout(
            manualintegrate,
            tree_evaluated,
            symbol,
            timeout_seconds=10,
            module=MODULE_ID,
            operation=OPERATION_ID,
        )
        steps_data = run_with_timeout(
            integral_steps,
            tree_evaluated,
            symbol,
            timeout_seconds=10,
            module=MODULE_ID,
            operation=OPERATION_ID,
        )
        steps = _build_steps_from_rules(steps_data)
    except Exception:
        # Fallback si manualintegrate falla (integrales muy complejas).
        integral = run_with_timeout(
            sp.integrate,
            tree_evaluated,
            symbol,
            timeout_seconds=10,
            module=MODULE_ID,
            operation=OPERATION_ID,
        )
        steps = [
            {
                "index": 1,
                "description": (
                    "Integrar usando reglas automáticas de SymPy. "
                    "No se pudo generar el desarrollo detallado para esta expresión."
                ),
                "expression": str(integral),
            }
        ]

    # 4. Verificación por derivación.
    verification = _verify_by_differentiation(
        original=tree_evaluated,
        integral=integral,
        symbol=symbol,
    )

    # 5. Construcción del resultado.
    result_with_c = f"{integral} + C"
    result_latex_with_c = f"{sp.latex(integral)} + C"

    return {
        "input": expression,
        "variable": variable,
        "type": "indefinite",
        "result": result_with_c,
        "result_latex": result_latex_with_c,
        "exact": True,
        "steps": steps,
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Traducción de reglas de integración a pasos legibles
# ---------------------------------------------------------------------------


def _build_steps_from_rules(rule: Any) -> list[dict[str, Any]]:
    """
    Recorre el árbol de reglas de integral_steps y genera una lista de pasos.
    """
    steps: list[dict[str, Any]] = []
    _traverse_rule(rule, steps)

    if not steps:
        steps.append(
            {
                "index": 1,
                "description": "Aplicar las reglas básicas de integración.",
                "expression": str(_evaluate_rule(rule)),
            }
        )

    for i, step in enumerate(steps, start=1):
        step["index"] = i

    return steps


def _traverse_rule(rule: Any, steps: list[dict[str, Any]]) -> None:
    """
    Recorre recursivamente el árbol de reglas y añade pasos legibles.
    """
    rule_name = type(rule).__name__
    var = getattr(rule, "variable", sp.Symbol("x"))

    # Regla de constante
    if rule_name == "ConstantRule":
        c = rule.constant
        steps.append(
            {
                "index": 0,
                "description": f"Aplicar la regla de la constante: ∫ {c} d{var} = {c}·{var}.",
                "expression": f"{c}*{var}",
            }
        )
        return

    # Regla de potencia: ∫ x^n dx = x^(n+1)/(n+1)
    if rule_name == "PowerRule":
        base, exp = rule.base, rule.exp
        if exp == -1:
            steps.append(
                {
                    "index": 0,
                    "description": f"Aplicar la regla de la potencia para n = -1: ∫ {base}^(-1) d{var} = ln|{base}|.",
                    "expression": f"log({base})",
                }
            )
        else:
            new_exp = exp + 1
            steps.append(
                {
                    "index": 0,
                    "description": (
                        f"Aplicar la regla de la potencia: "
                        f"∫ {base}^{exp} d{var} = "
                        f"{base}^{new_exp}/{new_exp}."
                    ),
                    "expression": f"{base}**({new_exp})/({new_exp})",
                }
            )
        return

    # Regla de suma: ∫ (f + g) dx = ∫ f dx + ∫ g dx
    if rule_name == "AddRule":
        substeps = getattr(rule, "substeps", [])
        steps.append(
            {
                "index": 0,
                "description": "Separar la integral de la suma en integrales individuales.",
                "expression": " + ".join(
                    f"∫ {sub.integrand} d{var}" for sub in substeps
                ),
            }
        )
        for sub in substeps:
            _traverse_rule(sub, steps)
        return

    # Regla de factor constante: ∫ c·f(x) dx = c·∫ f(x) dx
    if rule_name == "ConstantTimesRule":
        constant = rule.constant
        other = rule.other
        steps.append(
            {
                "index": 0,
                "description": (
                    f"Extraer la constante {constant} fuera de la integral: "
                    f"∫ {constant}·{other} d{var} = "
                    f"{constant}·∫ {other} d{var}."
                ),
                "expression": f"{constant}·∫ {other} d{var}",
            }
        )
        _traverse_rule(rule.substep, steps)
        return

    # Regla de sustitución (u-substitution)
    if rule_name == "URule":
        u_func = rule.u_func
        try:
            du = sp.diff(u_func, var)
        except Exception:
            du = sp.Symbol("du")
        steps.append(
            {
                "index": 0,
                "description": (
                    f"Aplicar sustitución: sea u = {u_func}. "
                    f"Entonces du = {du} d{var}."
                ),
                "expression": f"u = {u_func}",
            }
        )
        _traverse_rule(rule.substep, steps)
        return

    # Regla de integración por partes
    if rule_name == "PartsRule":
        steps.append(
            {
                "index": 0,
                "description": (
                    f"Aplicar integración por partes: sea u = {rule.u}, "
                    f"dv = {rule.dv}."
                ),
                "expression": f"u = {rule.u}, dv = {rule.dv}",
            }
        )
        second = getattr(rule, "second_step", None)
        if second is not None:
            _traverse_rule(second, steps)
        return

    # Regla de reescritura
    if rule_name == "RewriteRule":
        steps.append(
            {
                "index": 0,
                "description": f"Reescribir la expresión como {rule.rewritten}.",
                "expression": str(rule.rewritten),
            }
        )
        substep = getattr(rule, "substep", None)
        if substep is not None:
            _traverse_rule(substep, steps)
        return

    # Regla de multiplicación
    if rule_name == "MulRule":
        steps.append(
            {
                "index": 0,
                "description": "Integrar el producto de funciones.",
                "expression": str(getattr(rule, "integrand", "?")),
            }
        )
        for sub in getattr(rule, "substeps", []):
            _traverse_rule(sub, steps)
        return

    # Regla de división
    if rule_name == "DivRule":
        steps.append(
            {
                "index": 0,
                "description": "Integrar la división de funciones.",
                "expression": str(getattr(rule, "integrand", "?")),
            }
        )
        substep = getattr(rule, "substep", None)
        if substep is not None:
            _traverse_rule(substep, steps)
        return

    # Regla alternativa: intentar simplificar la descripción.
    if rule_name == "AlternativeRule":
        # Intentamos obtener el resultado de esta sub-regla.
        try:
            result = rule.eval()
            steps.append(
                {
                    "index": 0,
                    "description": "Aplicar una regla alternativa de integración.",
                    "expression": str(result),
                }
            )
        except Exception:
            steps.append(
                {
                    "index": 0,
                    "description": "Aplicar una regla alternativa de integración.",
                    "expression": str(getattr(rule, "integrand", "?")),
                }
            )
        # Si hay sub-reglas, las recorremos para enriquecer.
        for sub in getattr(rule, "alternatives", []):
            try:
                _traverse_rule(sub, steps)
                break  # Solo la primera alternativa exitosa.
            except Exception:
                continue
        return


    # Para reglas no reconocidas, intentar evaluar directamente.
    try:
        result = _evaluate_rule(rule)
        steps.append(
            {
                "index": 0,
                "description": f"Aplicar la regla {rule_name}.",
                "expression": str(result),
            }
        )
    except Exception:
        pass


def _evaluate_rule(rule: Any) -> sp.Expr:
    """Evalúa una regla de integración para obtener su resultado simbólico."""
    try:
        return rule.eval()
    except AttributeError:
        try:
            return manualintegrate(rule.integrand, rule.variable)
        except Exception:
            return sp.Symbol("?")


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_differentiation(
    original: sp.Expr,
    integral: sp.Expr,
    symbol: sp.Symbol,
) -> dict[str, Any]:
    """Verifica el resultado derivando la integral y comparando con el original."""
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
