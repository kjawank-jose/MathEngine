# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas del motor de cálculo de determinantes (determinant).

Cubre:
- Determinantes de matrices 1x1, 2x2, 3x3, 4x4.
- Determinantes de matrices identidad y nulas.
- Verificación por método alternativo.
- Validación de dimensiones.
- Errores de entrada.

Conforme a ME-011 sección 7.4.
"""

from __future__ import annotations

import pytest
from app.core.errors import InputError
from app.engines.linear_algebra.determinant import determinant_matrix

# ===========================================================================
# Determinantes de distintos tamaños
# ===========================================================================


def test_determinant_1x1() -> None:
    """Verifica el determinante de una matriz 1x1."""
    result = determinant_matrix([[5]])
    assert result["result"] == "5"
    assert result["size"] == 1
    assert result["verification"]["passed"] is True


def test_determinant_2x2() -> None:
    """Verifica el determinante de una matriz 2x2."""
    result = determinant_matrix([[1, 2], [3, 4]])
    assert result["result"] == "-2"
    assert result["size"] == 2
    assert result["verification"]["passed"] is True


def test_determinant_3x3() -> None:
    """Verifica el determinante de una matriz 3x3."""
    result = determinant_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 10]])
    assert result["result"] == "-3"
    assert result["size"] == 3


def test_determinant_4x4() -> None:
    """Verifica el determinante de una matriz 4x4."""
    result = determinant_matrix(
        [
            [1, 0, 0, 0],
            [0, 2, 0, 0],
            [0, 0, 3, 0],
            [0, 0, 0, 4],
        ]
    )
    assert result["result"] == "24"


# ===========================================================================
# Determinantes especiales
# ===========================================================================


def test_determinant_identity() -> None:
    """Verifica que el determinante de la identidad es 1."""
    result = determinant_matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    assert result["result"] == "1"


def test_determinant_zero_matrix() -> None:
    """Verifica que el determinante de la matriz nula es 0."""
    result = determinant_matrix([[0, 0], [0, 0]])
    assert result["result"] == "0"


def test_determinant_singular() -> None:
    """Verifica que el determinante de una matriz singular es 0."""
    result = determinant_matrix([[1, 2], [2, 4]])
    assert result["result"] == "0"


def test_determinant_negative() -> None:
    """Verifica un determinante negativo."""
    result = determinant_matrix([[0, 1], [1, 0]])
    assert result["result"] == "-1"


# ===========================================================================
# Errores de entrada
# ===========================================================================


def test_determinant_empty_matrix_raises_error() -> None:
    """Verifica que una matriz vacía produce E-ENT-01."""
    with pytest.raises(InputError) as exc_info:
        determinant_matrix([])
    assert exc_info.value.code == "E-ENT-01"


def test_determinant_non_square_raises_error() -> None:
    """Verifica que una matriz no cuadrada produce E-ENT-04."""
    with pytest.raises(InputError) as exc_info:
        determinant_matrix([[1, 2, 3], [4, 5, 6]])
    assert exc_info.value.code == "E-ENT-04"


def test_determinant_irregular_rows_raises_error() -> None:
    """Verifica que filas con distinto tamaño producen E-ENT-04."""
    with pytest.raises(InputError) as exc_info:
        determinant_matrix([[1, 2], [3]])
    assert exc_info.value.code == "E-ENT-04"


def test_determinant_too_large_raises_error() -> None:
    """Verifica que una matriz mayor al máximo produce E-ENT-02."""
    # MAX_SIZE es 10, construimos una matriz 11x11.
    matrix = [[1 if i == j else 0 for j in range(11)] for i in range(11)]
    with pytest.raises(InputError) as exc_info:
        determinant_matrix(matrix)
    assert exc_info.value.code == "E-ENT-02"


# ===========================================================================
# Verificación de estructura
# ===========================================================================


def test_determinant_returns_all_fields() -> None:
    """Verifica que el resultado incluye todos los campos esperados."""
    result = determinant_matrix([[1, 2], [3, 4]])
    assert set(result.keys()) == {
        "input",
        "size",
        "result",
        "result_latex",
        "exact",
        "steps",
        "verification",
    }


def test_determinant_input_is_original() -> None:
    """Verifica que el campo input refleja la matriz original."""
    matrix = [[1, 2], [3, 4]]
    result = determinant_matrix(matrix)
    assert result["input"] == matrix


def test_determinant_exact_is_true() -> None:
    """Verifica que exact es siempre True."""
    result = determinant_matrix([[1, 2], [3, 4]])
    assert result["exact"] is True
