# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de generación de datos para graficación.
Soporta extensión periódica de funciones.
"""

from __future__ import annotations

from typing import Any

import numpy as np
import sympy as sp

from app.engines.common.safe_parser import parse_expression

MODULE_ID = "calculus"
OPERATION_ID = "plot"

def generate_plot_data(
    expression: str,
    variable: str = "x",
    min_x: float = -10.0,
    max_x: float = 10.0,
    num_points: int = 400,
    is_periodic: bool = False,
    period_start: float = -3.141592653589793,
    period_end: float = 3.141592653589793,
) -> dict[str, Any]:
    """
    Genera los puntos (x, y) para graficar una expresión.
    """
    tree = parse_expression(
        expression,
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )
    
    # Forzamos la expansión de la expresión
    tree = sp.expand(tree)

    symbol = sp.Symbol(variable)
    try:
        # Le pasamos el diccionario de NumPy para que convierta 'pi' correctamente
        f = sp.lambdify(symbol, tree, modules=["numpy", "math"])
    except Exception as e:
        raise ValueError(f"No se pudo compilar la función para graficar: {str(e)}")

    x_vals = np.linspace(min_x, max_x, num_points)

    if is_periodic:
        period = period_end - period_start
        x_eval = (x_vals - period_start) % period + period_start
    else:
        x_eval = x_vals

    try:
        with np.errstate(divide='ignore', invalid='ignore'):
            y_vals = f(x_eval)
            if np.isscalar(y_vals):
                y_vals = np.full_like(x_eval, float(y_vals), dtype=np.float64)
            else:
                y_vals = np.asarray(y_vals, dtype=np.float64)
                if y_vals.ndim == 0:
                    y_vals = np.full_like(x_eval, float(y_vals))
            y_vals = np.real(y_vals)
            y_vals = np.where(np.isfinite(y_vals), y_vals, np.nan)
            
       

    except Exception as e:
        print(f"ERROR GRAFICANDO: {e}")
        y_vals = np.full_like(x_eval, np.nan)

    return {
        "x": x_vals.tolist(),
        "y": y_vals.tolist()
    }