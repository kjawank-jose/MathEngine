# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de cálculo de determinantes con pasos detallados.

Implementa la operación `determinant` del módulo ME-M06 (Álgebra lineal).
Genera un procedimiento adaptado según el tamaño de la matriz.

Conforme a ME-M06, ME-009, ME-010 y ME-011.
"""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.core.errors import InputError
from app.engines.common.limits import run_with_timeout

# ---------------------------------------------------------------------------
# Constantes del módulo
# ---------------------------------------------------------------------------

MODULE_ID = "linear_algebra"
OPERATION_ID = "determinant"
MAX_SIZE = 10


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def determinant_matrix(
    matrix: list[list[str | int | float]],
) -> dict[str, Any]:
    """Calcula el determinante de una matriz cuadrada con pasos."""
    # 1. Validar dimensiones.
    size = _validate_matrix(matrix)

    # 2. Construir la matriz de SymPy.
    sp_matrix = sp.Matrix(matrix)

    # 3. Calcular el determinante con límite de tiempo.
    det = run_with_timeout(
        sp_matrix.det,
        timeout_seconds=10,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 4. Verificación con método alternativo.
    verification = _verify_by_alternative_method(sp_matrix, det)

    # 5. Generar pasos.
    steps = _build_steps(sp_matrix, det)

    return {
        "input": matrix,
        "size": size,
        "result": str(det),
        "result_latex": sp.latex(det),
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


def _build_steps(matrix: sp.Matrix, det: sp.Expr) -> list[dict[str, Any]]:
    """Genera los pasos del cálculo del determinante."""
    steps: list[dict[str, Any]] = []
    n = matrix.shape[0]

    steps.append({
        "index": 1,
        "description": "Identificar la matriz de coeficientes.",
        "expression": sp.latex(matrix)
    })

    if n == 2:
        a, b = matrix[0, 0], matrix[0, 1]
        c, d = matrix[1, 0], matrix[1, 1]
        steps.append({
            "index": 2,
            "description": "Aplicar la regla para el determinante de 2x2: (a*d) - (b*c).",
            "expression": f"({sp.latex(a)} \\cdot {sp.latex(d)}) - ({sp.latex(b)} \\cdot {sp.latex(c)})"
        })
    elif n == 3:
        steps.append({
            "index": 2,
            "description": "Aplicar la expansión por cofactores (Regla de Sarrus) a lo largo de la primera fila.",
            "expression": "\\det(A) = a_{11}C_{11} + a_{12}C_{12} + a_{13}C_{13}"
        })
    else:
        steps.append({
            "index": 2,
            "description": f"Calcular el determinante de la matriz {n}x{n} usando expansión por cofactores.",
            "expression": "\\det(A)"
        })

    steps.append({
        "index": len(steps) + 1,
        "description": "Obtener el valor numérico del determinante.",
        "expression": sp.latex(det)
    })

    return steps


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_alternative_method(matrix: sp.Matrix, expected: sp.Expr) -> dict[str, Any]:
    try:
        det_berkowitz = sp.Matrix(matrix).det(method="berkowitz")
        det_bareiss = sp.Matrix(matrix).det(method="bareiss")
        passed = bool(sp.simplify(det_berkowitz - det_bareiss) == 0) and bool(sp.simplify(det_berkowitz - expected) == 0)
        return {
            "method": "alternative",
            "passed": passed,
            "details": None if passed else f"Métodos no coinciden: berkowitz={det_berkowitz}, bareiss={det_bareiss}",
        }
    except (ValueError, TypeError) as exc:
        return {
            "method": "alternative",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }