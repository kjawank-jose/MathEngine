# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Pruebas del motor de cálculo de matriz inversa (inverse).

Cubre:
- Inversas de matrices 1x1, 2x2, 3x3.
- Inversa de la matriz identidad.
- Detección de matrices singulares.
- Validación de dimensiones.
- Verificación por multiplicación.
- Errores de entrada.

Conforme a ME-011 sección 7.4.
"""

from __future__ import annotations

import pytest
from app.core.errors import InputError, NoSolutionError
from app.engines.linear_algebra.inverse import inverse_matrix

# ===========================================================================
# Inversas de distintos tamaños
# ===========================================================================


def test_inverse_1x1() -> None:
    """Verifica la inversa de una matriz 1x1."""
    result = inverse_matrix([[4]])
    assert result["result"] == [["1/4"]]
    assert result["size"] == 1
    assert result["verification"]["passed"] is True


def test_inverse_2x2() -> None:
    """Verifica la inversa de una matriz 2x2."""
    result = inverse_matrix([[1, 2], [3, 4]])
    assert result["result"] == [["-2", "1"], ["3/2", "-1/2"]]
    assert result["size"] == 2
    assert result["verification"]["passed"] is True


def test_inverse_3x3() -> None:
    """Verifica la inversa de una matriz 3x3 diagonal."""
    result = inverse_matrix(
        [
            [1, 0, 0],
            [0, 2, 0],
            [0, 0, 4],
        ]
    )
    assert result["result"] == [["1", "0", "0"], ["0", "1/2", "0"], ["0", "0", "1/4"]]
    assert result["size"] == 3


# ===========================================================================
# Inversas especiales
# ===========================================================================


def test_inverse_identity() -> None:
    """Verifica que la inversa de la identidad es la identidad."""
    result = inverse_matrix([[1, 0], [0, 1]])
    assert result["result"] == [["1", "0"], ["0", "1"]]


def test_inverse_negative_entries() -> None:
    """Verifica la inversa de una matriz con entradas negativas."""
    result = inverse_matrix([[-1, 0], [0, -1]])
    assert result["result"] == [["-1", "0"], ["0", "-1"]]


# ===========================================================================
# Matrices singulares (E-CAL-03)
# ===========================================================================


def test_inverse_singular_2x2_raises_error() -> None:
    """Verifica que una matriz singular 2x2 produce E-CAL-03."""
    with pytest.raises(NoSolutionError) as exc_info:
        inverse_matrix([[1, 2], [2, 4]])
    assert exc_info.value.code == "E-CAL-03"


def test_inverse_singular_3x3_raises_error() -> None:
    """Verifica que una matriz singular 3x3 produce E-CAL-03."""
    with pytest.raises(NoSolutionError) as exc_info:
        inverse_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    assert exc_info.value.code == "E-CAL-03"


def test_inverse_zero_matrix_raises_error() -> None:
    """Verifica que la matriz nula produce E-CAL-03."""
    with pytest.raises(NoSolutionError) as exc_info:
        inverse_matrix([[0, 0], [0, 0]])
    assert exc_info.value.code == "E-CAL-03"


# ===========================================================================
# Errores de entrada
# ===========================================================================


def test_inverse_empty_matrix_raises_error() -> None:
    """Verifica que una matriz vacía produce E-ENT-01."""
    with pytest.raises(InputError) as exc_info:
        inverse_matrix([])
    assert exc_info.value.code == "E-ENT-01"


def test_inverse_non_square_raises_error() -> None:
    """Verifica que una matriz no cuadrada produce E-ENT-04."""
    with pytest.raises(InputError) as exc_info:
        inverse_matrix([[1, 2, 3], [4, 5, 6]])
    assert exc_info.value.code == "E-ENT-04"


def test_inverse_too_large_raises_error() -> None:
    """Verifica que una matriz mayor al máximo produce E-ENT-02."""
    # MAX_SIZE es 8, construimos una matriz 9x9.
    matrix = [[1 if i == j else 0 for j in range(9)] for i in range(9)]
    with pytest.raises(InputError) as exc_info:
        inverse_matrix(matrix)
    assert exc_info.value.code == "E-ENT-02"


# ===========================================================================
# Verificación de estructura
# ===========================================================================


def test_inverse_returns_all_fields() -> None:
    """Verifica que el resultado incluye todos los campos esperados."""
    result = inverse_matrix([[1, 2], [3, 4]])
    assert set(result.keys()) == {
        "input",
        "size",
        "result",
        "result_latex",
        "exact",
        "steps",
        "verification",
    }


def test_inverse_input_is_original() -> None:
    """Verifica que el campo input refleja la matriz original."""
    matrix = [[1, 2], [3, 4]]
    result = inverse_matrix(matrix)
    assert result["input"] == matrix


def test_inverse_exact_is_true() -> None:
    """Verifica que exact es siempre True."""
    result = inverse_matrix([[1, 2], [3, 4]])
    assert result["exact"] is True
