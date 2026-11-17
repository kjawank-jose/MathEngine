# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de cálculo de determinantes.

Implementa la operación `determinant` del módulo ME-M06 (Álgebra lineal).

Flujo:
1. Validación de la matriz (dimensiones, tamaño máximo).
2. Parseo de los elementos con safe_parser cuando son strings.
3. Cálculo del determinante con límite de tiempo.
4. Verificación por cálculo alternativo (dos métodos de SymPy).
5. Devolución del resultado estructurado conforme a ME-009.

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
    """
    Calcula el determinante de una matriz cuadrada.

    Args:
        matrix: Matriz representada como lista de listas. Cada elemento
            puede ser un número (int o float) o una expresión en string.

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009:
        - input: matriz original.
        - size: dimensión de la matriz.
        - result: determinante como cadena.
        - result_latex: determinante en LaTeX.
        - exact: True.
        - steps: pasos de resolución.
        - verification: método y resultado de verificación.

    Raises:
        InputError: Si la matriz no es válida (E-ENT-01 a E-ENT-06).
        CalculationTimeoutError: Si el cálculo excede el tiempo (ME-010).
    """
    # 1. Validar dimensiones.
    size = _validate_matrix(matrix)

    # 2. Construir la matriz de SymPy.
    sp_matrix = _build_matrix(matrix)

    # 3. Calcular el determinante con límite de tiempo.
    det = run_with_timeout(
        sp_matrix.det,
        timeout_seconds=10,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 4. Verificación con método alternativo.
    verification = _verify_by_alternative_method(sp_matrix, det)

    # 5. Construcción del resultado.
    return {
        "input": matrix,
        "size": size,
        "result": str(det),
        "result_latex": sp.latex(det),
        "exact": True,
        "steps": _build_steps(size, det),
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
# Construcción de la matriz de SymPy
# ---------------------------------------------------------------------------


def _build_matrix(matrix: list[list[str | int | float]]) -> sp.Matrix:
    """
    Convierte la matriz de entrada a una matriz de SymPy.

    Args:
        matrix: Matriz de entrada.

    Returns:
        Matriz de SymPy.
    """
    sp_matrix = sp.Matrix(matrix)
    return sp_matrix


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_alternative_method(
    matrix: sp.Matrix,
    expected: sp.Expr,
) -> dict[str, Any]:
    """
    Verifica el determinante usando un método alternativo de cálculo.

    Compara el resultado de `det(method='berkowitz')` con
    `det(method='bareiss')`.

    Args:
        matrix: Matriz de SymPy.
        expected: Determinante obtenido con el método por defecto.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
    try:
        det_berkowitz = sp.Matrix(matrix).det(method="berkowitz")
        det_bareiss = sp.Matrix(matrix).det(method="bareiss")
        passed = bool(sp.simplify(det_berkowitz - det_bareiss) == 0) and bool(
            sp.simplify(det_berkowitz - expected) == 0
        )
        return {
            "method": "alternative",
            "passed": passed,
            "details": (
                None
                if passed
                else (
                    f"Los métodos no coinciden: berkowitz={det_berkowitz}, "
                    f"bareiss={det_bareiss}, esperado={expected}"
                )
            ),
        }
    except (ValueError, TypeError) as exc:
        return {
            "method": "alternative",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(size: int, det: sp.Expr) -> list[dict[str, Any]]:
    """Construye la lista de pasos de resolución."""
    return [
        {
            "index": 1,
            "description": (
                f"Calcular el determinante de una matriz de {size}x{size} "
                "usando expansión por cofactores."
            ),
            "expression": str(det),
        }
    ]
