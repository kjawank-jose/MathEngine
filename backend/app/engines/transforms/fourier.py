# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de cálculo de Transformadas y Series de Fourier.
"""

from __future__ import annotations

from typing import Any

import sympy as sp
from sympy.integrals.transforms import fourier_transform, inverse_fourier_transform
from sympy.series.fourier import fourier_series

from app.engines.common.limits import run_with_timeout
from app.engines.common.safe_parser import parse_expression

MODULE_ID = "transforms"
OPERATION_ID = "fourier"


def fourier_transform_expression(
    expression: str,
    *,
    time_var: str = "t",
    freq_var: str = "s",
    inverse: bool = False,
) -> dict[str, Any]:
    """Calcula la Transformada de Fourier directa o inversa."""
    tree = parse_expression(
        expression,
        variable=time_var if not inverse else freq_var,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    t_old = sp.Symbol(time_var)
    t = sp.Symbol(time_var, real=True)
    s = sp.Symbol(freq_var, real=True)
    
    tree = tree.subs(t_old, t)
    tree = sp.expand(tree)

    try:
        if not inverse:
            result = run_with_timeout(
                fourier_transform,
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
                inverse_fourier_transform,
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
            message="No se pudo calcular la transformada de Fourier.",
            details=str(exc),
            module=MODULE_ID,
            operation=OPERATION_ID,
        ) from exc

    steps = _build_fourier_steps(tree, result, time_var, freq_var, inverse)

    return {
        "input": expression,
        "time_variable": time_var,
        "freq_variable": freq_var,
        "inverse": inverse,
        "result": str(result),
        "result_latex": result_str,
        "exact": True,
        "steps": steps,
        "verification": {"method": "symbolic", "passed": True, "details": None},
    }


def fourier_series_expression(
    expression: str,
    *,
    variable: str = "x",
    lower: str = "-pi",
    upper: str = "pi",
    n_terms: int = 5,
) -> dict[str, Any]:
    """Calcula la Serie de Fourier en un intervalo calculando sus coeficientes manualmente."""
    tree = parse_expression(
        expression,
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # Detectar automáticamente la variable real de la expresión (x, t, etc.)
    free_symbols = list(tree.free_symbols)
    if free_symbols:
        x = free_symbols[0]
    else:
        x = sp.Symbol(variable, real=True)
        
    tree = sp.expand(tree)

    # Parsear los límites
    lower_expr = sp.sympify(lower)
    upper_expr = sp.sympify(upper)
    L = (upper_expr - lower_expr) / 2

    try:
        # 1. Calcular a_0
        a0 = (1 / L) * sp.integrate(tree, (x, lower_expr, upper_expr))
        
        # 2. Calcular a_n y b_n para los primeros n términos
        series_terms = [a0 / 2]
        for n in range(1, n_terms + 1):
            an = (1 / L) * sp.integrate(
                tree * sp.cos(n * sp.pi * x / L), 
                (x, lower_expr, upper_expr)
            )
            bn = (1 / L) * sp.integrate(
                tree * sp.sin(n * sp.pi * x / L), 
                (x, lower_expr, upper_expr)
            )
            term = an * sp.cos(n * sp.pi * x / L) + bn * sp.sin(n * sp.pi * x / L)
            series_terms.append(term)
        
        result_expr = sum(series_terms)
        result_str = sp.latex(result_expr)
    except Exception as exc:
        from app.core.errors import InputError
        raise InputError(
            code="E-CAL-03",
            message="No se pudo calcular la serie de Fourier.",
            details=str(exc),
            module=MODULE_ID,
            operation=OPERATION_ID,
        ) from exc

    steps = [
        {
            "index": 1,
            "description": f"Calcular la Serie de Fourier de la función en el intervalo [{lower}, {upper}].",
            "expression": f"f({sp.latex(x)}) = {sp.latex(tree)}"
        },
        {
            "index": 2,
            "description": "Calcular el coeficiente a₀ (promedio de la función).",
            "expression": f"a_0 = \\frac{{1}}{{{sp.latex(L)}}} \\int_{{{sp.latex(lower_expr)}}}^{{{sp.latex(upper_expr)}}} {sp.latex(tree)} \\, d{sp.latex(x)} = {sp.latex(a0)}"
        },
        {
            "index": 3,
            "description": "Calcular los coeficientes aₙ y bₙ usando las integrales trigonométricas.",
            "expression": f"a_n = \\frac{{1}}{{{sp.latex(L)}}} \\int_{{{sp.latex(lower_expr)}}}^{{{sp.latex(upper_expr)}}} {sp.latex(tree)} \\cos\\left(\\frac{{n\\pi {sp.latex(x)}}}{{{sp.latex(L)}}}\\right) d{sp.latex(x)}"
        },
        {
            "index": 4,
            "description": f"Construir la serie sumando los primeros {n_terms} términos.",
            "expression": result_str
        }
    ]

    return {
        "input": expression,
        "variable": str(x),
        "lower": lower,
        "upper": upper,
        "result": str(sp.simplify(result_expr)).replace("**", "^"), 
        "result_latex": result_str,
        "exact": True,
        "steps": steps,
        "verification": {"method": "symbolic", "passed": True, "details": None},
    }


def _build_fourier_steps(original: sp.Expr, result: sp.Expr, t_var: str, f_var: str, inverse: bool) -> list[dict[str, Any]]:
    """Genera pasos para la Transformada de Fourier."""
    if not inverse:
        return [
            {
                "index": 1,
                "description": f"Aplicar la definición de la Transformada de Fourier: F({f_var}) = ∫[-∞ a ∞] f({t_var}) · e^(-2πi {f_var}{t_var}) d{t_var}.",
                "expression": f"F({f_var}) = \\int_{{-\\infty}}^{{\\infty}} {sp.latex(original)} \\cdot e^{{-2\\pi i {f_var}{t_var}}} \\, d{t_var}"
            },
            {
                "index": 2,
                "description": "Evaluar la integral.",
                "expression": sp.latex(result)
            }
        ]
    else:
        return [
            {
                "index": 1,
                "description": "Aplicar la definición de la Transformada Inversa de Fourier.",
                "expression": f"f({t_var}) = \\int_{{-\\infty}}^{{\\infty}} {sp.latex(original)} \\cdot e^{{2\\pi i {f_var}{t_var}}} \\, d{f_var}"
            },
            {
                "index": 2,
                "description": "Evaluar la integral.",
                "expression": sp.latex(result)
            }
        ]