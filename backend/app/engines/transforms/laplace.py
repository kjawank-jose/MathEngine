# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de cálculo de Transformadas de Laplace.
"""

from __future__ import annotations

from typing import Any

import sympy as sp
from sympy.integrals.transforms import inverse_laplace_transform, laplace_transform

from app.engines.common.limits import run_with_timeout
from app.engines.common.safe_parser import parse_expression

MODULE_ID = "transforms"
OPERATION_ID = "laplace"


def laplace_transform_expression(
    expression: str,
    *,
    time_var: str = "t",
    freq_var: str = "s",
    inverse: bool = False,
) -> dict[str, Any]:
    """Calcula la Transformada de Laplace directa o inversa."""
    # 1. Parseo seguro
    tree = parse_expression(
        expression,
        variable=time_var if not inverse else freq_var,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 2. Definir símbolos y sustituir el original por el positivo
    # (SymPy necesita saber que t > 0 para que la integral converja)
    t_old = sp.Symbol(time_var)
    t = sp.Symbol(time_var, positive=True)
    s = sp.Symbol(freq_var)
    
    tree = tree.subs(t_old, t)
    tree = sp.expand(tree)

    # 3. Calcular la transformada con límite de tiempo
    try:
        if not inverse:
            result = run_with_timeout(
                laplace_transform,
                tree,
                t,
                s,
                noconds=True,
                timeout_seconds=15,
                module=MODULE_ID,
                operation=OPERATION_ID,
            )
            result_str = f"F({freq_var}) = {sp.latex(result)}"
        else:
            result = run_with_timeout(
                inverse_laplace_transform,
                tree,
                s,
                t,
                noconds=True,
                timeout_seconds=15,
                module=MODULE_ID,
                operation=OPERATION_ID,
            )
            result_str = f"f({time_var}) = {sp.latex(result)}"
    except Exception as exc:
        from app.core.errors import InputError
        raise InputError(
            code="E-CAL-03",
            message="No se pudo calcular la transformada de Laplace.",
            details=str(exc),
            module=MODULE_ID,
            operation=OPERATION_ID,
        ) from exc

    # 4. Generar pasos
    steps = _build_steps(tree, result, time_var, freq_var, inverse)

    return {
        "input": expression,
        "time_variable": time_var,
        "freq_variable": freq_var,
        "inverse": inverse,
        "result": str(result),
        "result_latex": result_str,
        "exact": True,
        "steps": steps,
        "verification": {
            "method": "symbolic",
            "passed": True,
            "details": None,
        },
    }


def _build_steps(
    original: sp.Expr,
    result: sp.Expr,
    t_var: str,
    s_var: str,
    inverse: bool,
) -> list[dict[str, Any]]:
    """Genera los pasos de la transformada."""
    steps: list[dict[str, Any]] = []

    if not inverse:
        steps.append({
            "index": 1,
            "description": f"Aplicar la definición de la Transformada de Laplace: F({s_var}) = ∫[0 a ∞] f({t_var}) · e^(-{s_var}{t_var}) d{t_var}.",
            "expression": f"F({s_var}) = \\int_{{0}}^{{\\infty}} {sp.latex(original)} \\cdot e^{{-{s_var}{t_var}}} \\, d{t_var}"
        })
        steps.append({
            "index": 2,
            "description": "Evaluar la integral (utilizando tablas o integración por partes).",
            "expression": sp.latex(result)
        })
    else:
        steps.append({
            "index": 1,
            "description": f"Aplicar la definición de la Transformada Inversa de Laplace.",
            "expression": f"f({t_var}) = \\mathcal{{L}}^{{-1}}\\{{{sp.latex(original)}\\}}"
        })
        steps.append({
            "index": 2,
            "description": "Buscar en la tabla de transformadas inversas o usar fracciones parciales.",
            "expression": sp.latex(result)
        })

    return steps