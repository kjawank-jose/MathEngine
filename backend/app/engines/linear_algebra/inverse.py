# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de cálculo de matriz inversa.

Implementa la operación `inverse` del módulo ME-M06 (Álgebra lineal).

Flujo:
1. Validación de la matriz (dimensiones, tamaño máximo).
2. Detección de matrices singulares (determinante = 0).
3. Cálculo de la inversa con límite de tiempo.
4. Verificación por multiplicación (A · A⁻¹ = I).
5. Devolución del resultado estructurado conforme a ME-009.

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
    """
    Calcula la inversa de una matriz cuadrada.

    Args:
        matrix: Matriz representada como lista de listas.

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009:
        - input: matriz original.
        - size: dimensión de la matriz.
        - result: matriz inversa como lista de listas.
        - result_latex: matriz inversa en LaTeX.
        - exact: True.
        - steps: pasos de resolución.
        - verification: método y resultado de verificación.

    Raises:
        InputError: Si la matriz no es válida (E-ENT-01 a E-ENT-06).
        NoSolutionError: Si la matriz es singular (E-CAL-03).
        CalculationTimeoutError: Si el cálculo excede el tiempo (ME-010).
    """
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

    # 4. Calcular la inversa con límite de tiempo.
    inverse = run_with_timeout(
        sp_matrix.inv,
        timeout_seconds=15,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 5. Verificación por multiplicación.
    verification = _verify_by_multiplication(sp_matrix, inverse)

    # 6. Construcción del resultado.
    result_list = _matrix_to_list(inverse)
    result_latex = sp.latex(inverse)

    return {
        "input": matrix,
        "size": size,
        "result": result_list,
        "result_latex": result_latex,
        "exact": True,
        "steps": _build_steps(size, inverse),
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Validación de la matriz
# ---------------------------------------------------------------------------


def _validate_matrix(matrix: list[list[str | int | float]]) -> int:
    """
    Valida que la matriz sea cuadrada, no vacía y no exceda el tamaño máximo.

    Args:
        matrix: Matriz a validar.

    Returns:
        Dimensión de la matriz (n).

    Raises:
        InputError: Si la matriz no cumple las condiciones.
    """
    if not matrix:
        raise InputError(
            code="E-ENT-01",
            message="La matriz está vacía.",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    if not all(isinstance(row, list) for row in matrix):
        raise InputError(
            code="E-ENT-04",
            message="La matriz debe ser una lista de listas.",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    rows = len(matrix)
    cols_set = {len(row) for row in matrix}

    if len(cols_set) != 1:
        raise InputError(
            code="E-ENT-04",
            message="Todas las filas de la matriz deben tener el mismo número de columnas.",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    cols = cols_set.pop()

    if rows != cols:
        raise InputError(
            code="E-ENT-04",
            message="La matriz debe ser cuadrada.",
            details=f"Dimensiones recibidas: {rows}x{cols}",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    if rows > MAX_SIZE:
        raise InputError(
            code="E-ENT-02",
            message="La matriz excede el tamaño máximo permitido.",
            details=f"Tamaño máximo: {MAX_SIZE}x{MAX_SIZE}. Tamaño recibido: {rows}x{cols}",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    return rows


# ---------------------------------------------------------------------------
# Conversión de matriz a lista
# ---------------------------------------------------------------------------


def _matrix_to_list(matrix: sp.Matrix) -> list[list[str]]:
    """
    Convierte una matriz de SymPy a una lista de listas de strings.

    Args:
        matrix: Matriz de SymPy.

    Returns:
        Lista de listas con cada elemento como string.
    """
    rows, cols = matrix.shape
    return [[str(matrix[i, j]) for j in range(cols)] for i in range(rows)]


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_multiplication(
    original: sp.Matrix,
    inverse: sp.Matrix,
) -> dict[str, Any]:
    """
    Verifica la inversa multiplicando A · A⁻¹ y comprobando que sea la identidad.

    Args:
        original: Matriz original.
        inverse: Matriz inversa calculada.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
    try:
        product = original * inverse
        identity = sp.eye(original.shape[0])
        difference = sp.simplify(product - identity)
        passed = bool(difference.is_zero_matrix)
        return {
            "method": "multiply",
            "passed": passed,
            "details": (
                None
                if passed
                else "El producto A · A⁻¹ no es la matriz identidad."
            ),
        }
    except (ValueError, TypeError) as exc:
        return {
            "method": "multiply",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(size: int, inverse: sp.Matrix) -> list[dict[str, Any]]:
    """Construye la lista de pasos de resolución."""
    return [
        {
            "index": 1,
            "description": (
                f"Calcular la inversa de una matriz de {size}x{size} "
                "usando eliminación de Gauss-Jordan."
            ),
            "expression": sp.latex(inverse),
        }
    ]
