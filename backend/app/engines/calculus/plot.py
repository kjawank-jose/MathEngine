# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de generación de datos para graficación.

Convierte una expresión simbólica en una serie de puntos (x, y)
utilizando NumPy para un cálculo rápido y seguro.

Conforme a ME-M02, ME-009 y ME-010.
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
) -> dict[str, Any]:
    """
    Genera los puntos (x, y) para graficar una expresión.
    """
    # 1. Parseo seguro
    tree = parse_expression(
        expression,
        variable=variable,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 2. Convertir la expresión de SymPy a una función de NumPy
    symbol = sp.Symbol(variable)
    try:
        # Usamos numpy como módulo para que sea rápido
        f = sp.lambdify(symbol, tree, modules=["numpy"])
    except Exception as e:
        raise ValueError(f"No se pudo compilar la función para graficar: {str(e)}")

    # 3. Generar los valores de X
    x_vals = np.linspace(min_x, max_x, num_points)

    # 4. Calcular los valores de Y
    try:
        with np.errstate(divide='ignore', invalid='ignore'):
            y_vals = f(x_vals)
            # Asegurarnos de que sea un array de NumPy (por si la función es constante)
            y_vals = np.asarray(y_vals)
            y_vals = np.real(y_vals)  # Ignorar partes imaginarias (ej. raíces de negativos)
            
            # Reemplazar infinitos y NaN por None para que Plotly corte la línea
            y_vals = np.where(np.isfinite(y_vals), y_vals, np.nan)
    except Exception:
        # Si falla la evaluación (ej. división por cero en toda la línea), devolvemos NaNs
        y_vals = np.full_like(x_vals, np.nan)

    # 5. Convertir a listas para enviar por JSON
    return {
        "x": x_vals.tolist(),
        "y": y_vals.tolist()
    }