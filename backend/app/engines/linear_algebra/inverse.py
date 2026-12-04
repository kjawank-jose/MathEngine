# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de cálculo de matriz inversa con pasos detallados.

Implementa la operación `inverse` del módulo ME-M06 (Álgebra lineal).
Explica el procedimiento mediante determinante y matriz adjunta.

Conforme a ME-M06, ME-009, ME-010 y ME-011.
"""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.core.errors import InputError, NoSolutionError
from app.engines.common.limits import run_with_timeout

# ---------------------------------------------------------------------------
# Constantes del módulo
# ---------------------------------------------------------------------------

MODULE_ID = "linear_algebra"
OPERATION_ID = "inverse"
MAX_SIZE = 8


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def inverse_matrix(
    matrix: list[list[str | int | float]],
) -> dict[str, Any]:
    """Calcula la inversa de una matriz cuadrada con pasos."""
    # 1. Validar dimensiones.
    size = _validate_matrix(matrix)

    # 2. Construir la matriz de SymPy.
    sp_matrix = sp.Matrix(matrix)

    # 3. Detectar matriz singular.
    det = run_with_timeout(
        sp_matrix.det,
        timeout_seconds=10,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )
    if det == 0:
        raise NoSolutionError(
            message="La matriz es singular y no tiene inversa.",
            details=f"El determinante es 0 (matriz {size}x{size}).",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    # 4. Calcular la inversa.
    inverse = run_with_timeout(
        sp_matrix.inv,
        timeout_seconds=15,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 5. Verificación.
    verification = _verify_by_multiplication(sp_matrix, inverse)

    # 6. Generar pasos.
    steps = _build_steps(sp_matrix, inverse, det)

    result_list = _matrix_to_list(inverse)
    result_latex = sp.latex(inverse)

    return {
        "input": matrix,
        "size": size,
        "result": result_list,
        "result_latex": result_latex,
        "exact": True,
        "steps": steps,
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Validación de la matriz
# ---------------------------------------------------------------------------


def _validate_matrix(matrix: list[list[str | int | float]]) -> int:
    if not matrix:
        raise InputError(code="E-ENT-01", message="La matriz está vacía.", module=MODULE_ID, operation=OPERATION_ID)
    if not all(isinstance(row, list) for row in matrix):
        raise InputError(code="E-ENT-04", message="La matriz debe ser una lista de listas.", module=MODULE_ID, operation=OPERATION_ID)
    
    rows = len(matrix)
    cols_set = {len(row) for row in matrix}
    if len(cols_set) != 1:
        raise InputError(code="E-ENT-04", message="Todas las filas deben tener el mismo número de columnas.", module=MODULE_ID, operation=OPERATION_ID)
    
    cols = cols_set.pop()
    if rows != cols:
        raise InputError(code="E-ENT-04", message="La matriz debe ser cuadrada.", details=f"Dimensiones: {rows}x{cols}", module=MODULE_ID, operation=OPERATION_ID)
    if rows > MAX_SIZE:
        raise InputError(code="E-ENT-02", message="La matriz excede el tamaño máximo permitido.", details=f"Máximo: {MAX_SIZE}x{MAX_SIZE}", module=MODULE_ID, operation=OPERATION_ID)
    
    return rows


# ---------------------------------------------------------------------------
# Generación de pasos
# ---------------------------------------------------------------------------


def _build_steps(matrix: sp.Matrix, inverse: sp.Matrix, det: sp.Expr) -> list[dict[str, Any]]:
    """Genera los pasos del cálculo de la inversa."""
    steps: list[dict[str, Any]] = []

    steps.append({
        "index": 1,
        "description": "Identificar la matriz original.",
        "expression": sp.latex(matrix)
    })

    steps.append({
        "index": 2,
        "description": "Calcular el determinante de la matriz (si es 0, no hay inversa).",
        "expression": f"\\det(A) = {sp.latex(det)}"
    })

    # Intentar calcular la matriz adjunta para mostrar el paso intermedio
    try:
        adj = matrix.adjugate()
        steps.append({
            "index": 3,
            "description": "Calcular la matriz adjunta (transpuesta de la matriz de cofactores).",
            "expression": sp.latex(adj)
        })
    except Exception:
        steps.append({
            "index": 3,
            "description": "Calcular la matriz adjunta.",
            "expression": "\\text{Adj}(A)"
        })

    steps.append({
        "index": 4,
        "description": "Aplicar la fórmula de la inversa utilizando el determinante y la matriz adjunta:",
        "expression": f"A^{{-1}} = \\frac{{1}}{{\\det(A)}} \\cdot \\text{{Adj}}(A) = \\frac{{1}}{{{sp.latex(det)}}} \\cdot \\text{{Adj}}(A)"
    })

    steps.append({
        "index": 5,
        "description": "Obtener la matriz inversa final.",
        "expression": sp.latex(inverse)
    })

    return steps


# ---------------------------------------------------------------------------
# Conversión de matriz a lista
# ---------------------------------------------------------------------------


def _matrix_to_list(matrix: sp.Matrix) -> list[list[str]]:
    rows, cols = matrix.shape
    return [[str(matrix[i, j]) for j in range(cols)] for i in range(rows)]


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_multiplication(original: sp.Matrix, inverse: sp.Matrix) -> dict[str, Any]:
    try:
        product = original * inverse
        identity = sp.eye(original.shape[0])
        difference = sp.simplify(product - identity)
        passed = bool(difference.is_zero_matrix)
        return {
            "method": "multiply",
            "passed": passed,
            "details": None if passed else "El producto A · A⁻¹ no es la identidad.",
        }
    except (ValueError, TypeError) as exc:
        return {
            "method": "multiply",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }