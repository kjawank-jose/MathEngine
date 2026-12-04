# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de resolución de sistemas de ecuaciones lineales con pasos detallados.

Implementa la operación `solve_system` del módulo ME-M06 (Álgebra lineal).
Explica el procedimiento paso a paso usando la eliminación de Gauss-Jordan.

Conforme a ME-M06, ME-009, ME-010 y ME-011.
"""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.core.errors import InputError, NoSolutionError
from app.engines.common.limits import run_with_timeout
from app.engines.common.safe_parser import parse_expression

# ---------------------------------------------------------------------------
# Constantes del módulo
# ---------------------------------------------------------------------------

MODULE_ID = "linear_algebra"
OPERATION_ID = "solve_system"
MAX_EQUATIONS = 10


# ---------------------------------------------------------------------------
# Función pública
# ---------------------------------------------------------------------------


def solve_linear_system(
    equations: list[str],
    variables: list[str],
) -> dict[str, Any]:
    """Resuelve un sistema de ecuaciones lineales y muestra los pasos."""
    # 1. Validar entrada.
    _validate_input(equations, variables)

    # 2. Parsear cada ecuación.
    expressions = _parse_equations(equations, variables)

    # 3. Crear símbolos.
    symbols = [sp.Symbol(v) for v in variables]

    # 4. Resolver el sistema.
    solutions_dict = run_with_timeout(
        sp.solve,
        expressions,
        symbols,
        dict=True,
        timeout_seconds=15,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    if not solutions_dict:
        raise NoSolutionError(
            message="El sistema no tiene solución o es inconsistente.",
            details=f"Sistema de {len(equations)} ecuaciones con {len(variables)} variables.",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    solution = solutions_dict[0]
    solution_type = "unique" if len(solutions_dict) == 1 and len(solution) == len(variables) else "multiple"

    solutions_str = {var: str(solution.get(sp.Symbol(var), "no determinado")) for var in variables}
    verification = _verify_by_substitution(expressions, symbols, solution)

    # 5. Generar pasos.
    steps = _build_steps(expressions, symbols, variables, solution)
    
    # Reindexar los pasos para asegurar una numeración perfecta
    for i, step in enumerate(steps, start=1):
        step["index"] = i

    return {
        "input": equations,
        "variables": variables,
        "size": len(equations),
        "solutions": solutions_str,
        "solution_type": solution_type,
        "exact": True,
        "steps": steps,
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Validación
# ---------------------------------------------------------------------------


def _validate_input(equations: list[str], variables: list[str]) -> None:
    if not equations:
        raise InputError(code="E-ENT-01", message="La lista de ecuaciones está vacía.", module=MODULE_ID, operation=OPERATION_ID)
    if not variables:
        raise InputError(code="E-ENT-01", message="La lista de variables está vacía.", module=MODULE_ID, operation=OPERATION_ID)
    if len(equations) > MAX_EQUATIONS:
        raise InputError(code="E-ENT-02", message="Número de ecuaciones excede el máximo permitido.", details=f"Máximo: {MAX_EQUATIONS}", module=MODULE_ID, operation=OPERATION_ID)
    for eq in equations:
        if "=" not in eq:
            raise InputError(code="E-ENT-04", message="Cada ecuación debe contener el signo igual (=).", details=f"Ecuación inválida: {eq!r}", module=MODULE_ID, operation=OPERATION_ID)


# ---------------------------------------------------------------------------
# Parseo de ecuaciones
# ---------------------------------------------------------------------------


def _parse_equations(equations: list[str], variables: list[str]) -> list[sp.Expr]:
    expressions: list[sp.Expr] = []
    for eq in equations:
        left_str, right_str = eq.split("=", 1)
        primary_var = variables[0]
        left = parse_expression(left_str.strip(), variable=primary_var, module=MODULE_ID, operation=OPERATION_ID)
        right = parse_expression(right_str.strip(), variable=primary_var, module=MODULE_ID, operation=OPERATION_ID)
        expressions.append(left - right)
    return expressions


# ---------------------------------------------------------------------------
# Formateo de matriz aumentada en LaTeX
# ---------------------------------------------------------------------------


def _latex_augmented(A: sp.Matrix, b: sp.Matrix) -> str:
    """Genera el LaTeX de una matriz aumentada con una línea divisoria vertical."""
    rows = []
    for i in range(A.rows):
        row_elems = [sp.latex(A[i, j]) for j in range(A.cols)]
        row_elems.append(sp.latex(b[i, 0]))
        rows.append(" & ".join(row_elems))
    
    col_format = "c" * A.cols + "|c"
    return "\\left[\\begin{array}{" + col_format + "}\n" + " \\\\\n".join(rows) + "\n\\end{array}\\right]"


# ---------------------------------------------------------------------------
# Generación de pasos
# ---------------------------------------------------------------------------


def _build_steps(expressions: list[sp.Expr], symbols: list[sp.Symbol], variables: list[str], solution: dict[sp.Symbol, sp.Expr]) -> list[dict[str, Any]]:
    """Genera los pasos usando la matriz aumentada y Gauss-Jordan."""
    steps: list[dict[str, Any]] = []

    try:
        # Construir la matriz aumentada
        A, b = sp.linear_eq_to_matrix(expressions, symbols)
        augmented = A.row_join(b)

        # Paso 1: Matriz inicial
        steps.append({
            "description": "Escribir el sistema en forma de matriz aumentada [A | b].",
            "expression": _latex_augmented(A, b)
        })

        # Pasos de Gauss-Jordan
        gauss_steps = _gauss_jordan_steps(augmented, A.cols)
        steps.extend(gauss_steps)

        # Paso final 1: Mostrar la matriz en su Forma Escalonada Reducida (RREF)
        rref_matrix, _ = augmented.rref()
        rref_A = rref_matrix[:, :A.cols]
        rref_b = rref_matrix[:, A.cols:]
        
        steps.append({
            "description": "La matriz en su forma escalonada reducida (Matriz Identidad a la izquierda) es:",
            "expression": _latex_augmented(rref_A, rref_b)
        })

        # Paso final 2: Interpretar las soluciones
        sol_latex = ", ".join([f"{var} = {sp.latex(solution.get(sp.Symbol(var), sp.Symbol('?')))}" for var in variables])
        steps.append({
            "description": "Leer los valores de las variables directamente de la última columna de la matriz:",
            "expression": sol_latex
        })
    except Exception:
        steps.append({
            "description": "Resolver el sistema utilizando métodos de álgebra lineal.",
            "expression": "\\text{Resolver sistema}"
        })

    return steps


def _gauss_jordan_steps(M: sp.Matrix, num_vars: int) -> list[dict[str, Any]]:
    """Genera los pasos de la eliminación de Gauss-Jordan."""
    steps: list[dict[str, Any]] = []
    rows, cols = M.shape
    M_work = M.copy()

    pivot_row = 0
    for j in range(num_vars):
        # 1. Buscar el pivote
        pivot = None
        for i in range(pivot_row, rows):
            if M_work[i, j] != 0:
                pivot = i
                break
        if pivot is None:
            continue

        # 2. Intercambiar filas si es necesario
        if pivot != pivot_row:
            M_work.row_swap(pivot_row, pivot)
            steps.append({
                "description": f"Intercambiar la fila {pivot_row + 1} con la fila {pivot + 1}.",
                "expression": _latex_augmented(M_work[:, :num_vars], M_work[:, num_vars:])
            })

        # 3. Hacer que el pivote sea 1
        val = M_work[pivot_row, j]
        if val != 1:
            M_work[pivot_row, :] = M_work[pivot_row, :] / val
            steps.append({
                "description": f"Dividir la fila {pivot_row + 1} entre {sp.latex(val)}.",
                "expression": _latex_augmented(M_work[:, :num_vars], M_work[:, num_vars:])
            })

        # 4. Eliminar los demás elementos de la columna
        for i in range(rows):
            if i != pivot_row:
                factor = M_work[i, j]
                if factor != 0:
                    if factor == 1:
                        desc = f"Restar la fila {pivot_row + 1} de la fila {i + 1}."
                    elif factor == -1:
                        desc = f"Sumar la fila {pivot_row + 1} a la fila {i + 1}."
                    else:
                        desc = f"Restar {sp.latex(factor)} veces la fila {pivot_row + 1} de la fila {i + 1}."
                    
                    M_work[i, :] = M_work[i, :] - factor * M_work[pivot_row, :]
                    steps.append({
                        "description": desc,
                        "expression": _latex_augmented(M_work[:, :num_vars], M_work[:, num_vars:])
                    })

        pivot_row += 1
        if pivot_row >= rows:
            break

    return steps


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_substitution(expressions: list[sp.Expr], symbols: list[sp.Symbol], solution: dict[sp.Symbol, sp.Expr]) -> dict[str, Any]:
    try:
        for i, expr in enumerate(expressions):
            substituted = expr.subs(solution)
            value = sp.simplify(substituted)
            if value != 0:
                return {
                    "method": "substitution",
                    "passed": False,
                    "details": f"La ecuación {i + 1} no se satisface (resultado: {value}).",
                }
        return {"method": "substitution", "passed": True, "details": None}
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        return {
            "method": "substitution",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }