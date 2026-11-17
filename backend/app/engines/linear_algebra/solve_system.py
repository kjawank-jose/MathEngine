# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Módulo de resolución de sistemas de ecuaciones lineales.

Implementa la operación `solve_system` del módulo ME-M06 (Álgebra lineal).

Flujo:
1. Validación de las ecuaciones y variables.
2. Parseo seguro de cada ecuación con safe_parser.
3. Clasificación del sistema (única, múltiple, sin solución).
4. Resolución con límite de tiempo.
5. Verificación por sustitución.
6. Devolución del resultado estructurado conforme a ME-009.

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
    """
    Resuelve un sistema de ecuaciones lineales.

    Args:
        equations: Lista de ecuaciones en formato string. Cada ecuación
            debe contener el signo `=`.
        variables: Lista de variables a despejar.

    Returns:
        Diccionario con el resultado estructurado conforme a ME-009:
        - input: lista de ecuaciones originales.
        - variables: variables del sistema.
        - size: número de ecuaciones.
        - solutions: diccionario {variable: valor} con las soluciones.
        - solution_type: "unique", "multiple" o "none".
        - exact: True.
        - steps: pasos de resolución.
        - verification: método y resultado de verificación.

    Raises:
        InputError: Si las ecuaciones o variables no son válidas.
        NoSolutionError: Si el sistema no tiene solución (E-CAL-03).
        CalculationTimeoutError: Si el cálculo excede el tiempo (ME-010).
    """
    # 1. Validar entrada.
    _validate_input(equations, variables)

    # 2. Parsear cada ecuación y construir la lista de expresiones.
    expressions = _parse_equations(equations, variables)

    # 3. Crear los símbolos.
    symbols = [sp.Symbol(v) for v in variables]

    # 4. Resolver el sistema con límite de tiempo.
    solutions_dict = run_with_timeout(
        sp.solve,
        expressions,
        symbols,
        dict=True,
        timeout_seconds=15,
        module=MODULE_ID,
        operation=OPERATION_ID,
    )

    # 5. Clasificar el resultado.
    if not solutions_dict:
        raise NoSolutionError(
            message="El sistema no tiene solución o es inconsistente.",
            details=f"Sistema de {len(equations)} ecuaciones con {len(variables)} variables.",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    solution = solutions_dict[0]

    # 6. Determinar el tipo de solución.
    if len(solutions_dict) == 1 and len(solution) == len(variables):
        solution_type = "unique"
    else:
        solution_type = "multiple"

    # 7. Convertir soluciones a strings.
    solutions_str = {
        var: str(solution.get(sp.Symbol(var), "no determinado"))
        for var in variables
    }

    # 8. Verificación por sustitución.
    verification = _verify_by_substitution(expressions, symbols, solution)

    # 9. Construcción del resultado.
    return {
        "input": equations,
        "variables": variables,
        "size": len(equations),
        "solutions": solutions_str,
        "solution_type": solution_type,
        "exact": True,
        "steps": _build_steps(len(equations), len(variables), solutions_str),
        "verification": verification,
    }


# ---------------------------------------------------------------------------
# Validación
# ---------------------------------------------------------------------------


def _validate_input(equations: list[str], variables: list[str]) -> None:
    """Valida la entrada del sistema de ecuaciones."""
    if not equations:
        raise InputError(
            code="E-ENT-01",
            message="La lista de ecuaciones está vacía.",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    if not variables:
        raise InputError(
            code="E-ENT-01",
            message="La lista de variables está vacía.",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    if len(equations) > MAX_EQUATIONS:
        raise InputError(
            code="E-ENT-02",
            message="El número de ecuaciones excede el máximo permitido.",
            details=f"Máximo: {MAX_EQUATIONS}. Recibido: {len(equations)}",
            module=MODULE_ID,
            operation=OPERATION_ID,
        )

    for eq in equations:
        if "=" not in eq:
            raise InputError(
                code="E-ENT-04",
                message="Cada ecuación debe contener el signo igual (=).",
                details=f"Ecuación inválida: {eq!r}",
                module=MODULE_ID,
                operation=OPERATION_ID,
            )


# ---------------------------------------------------------------------------
# Parseo de ecuaciones
# ---------------------------------------------------------------------------


def _parse_equations(
    equations: list[str],
    variables: list[str],
) -> list[sp.Expr]:
    """
    Parsea cada ecuación y la convierte a la forma `izq - der = 0`.

    Args:
        equations: Lista de ecuaciones.
        variables: Variables del sistema.

    Returns:
        Lista de expresiones de SymPy.
    """
    expressions: list[sp.Expr] = []
    for eq in equations:
        left_str, right_str = eq.split("=", 1)
        # Usamos la primera variable como variable principal para el parser.
        primary_var = variables[0]
        left = parse_expression(
            left_str.strip(),
            variable=primary_var,
            module=MODULE_ID,
            operation=OPERATION_ID,
        )
        right = parse_expression(
            right_str.strip(),
            variable=primary_var,
            module=MODULE_ID,
            operation=OPERATION_ID,
        )
        expressions.append(left - right)
    return expressions


# ---------------------------------------------------------------------------
# Verificación (ME-010 sección 8)
# ---------------------------------------------------------------------------


def _verify_by_substitution(
    expressions: list[sp.Expr],
    symbols: list[sp.Symbol],
    solution: dict[sp.Symbol, sp.Expr],
) -> dict[str, Any]:
    """
    Verifica la solución sustituyéndola en cada ecuación.

    Args:
        expressions: Lista de expresiones igualadas a cero.
        symbols: Lista de símbolos del sistema.
        solution: Diccionario de soluciones.

    Returns:
        Diccionario con el método de verificación y su resultado.
    """
    try:
        for i, expr in enumerate(expressions):
            substituted = expr.subs(solution)
            value = sp.simplify(substituted)
            if value != 0:
                return {
                    "method": "substitution",
                    "passed": False,
                    "details": (
                        f"La ecuación {i + 1} no se satisface "
                        f"(resultado: {value})."
                    ),
                }
        return {"method": "substitution", "passed": True, "details": None}
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        return {
            "method": "substitution",
            "passed": False,
            "details": f"No fue posible verificar: {exc}",
        }


# ---------------------------------------------------------------------------
# Construcción de pasos
# ---------------------------------------------------------------------------


def _build_steps(
    n_equations: int,
    n_variables: int,
    solutions: dict[str, str],
) -> list[dict[str, Any]]:
    """Construye la lista de pasos de resolución."""
    solution_str = ", ".join(f"{k} = {v}" for k, v in solutions.items())
    return [
        {
            "index": 1,
            "description": (
                f"Resolver el sistema de {n_equations} ecuaciones con "
                f"{n_variables} variables usando eliminación gaussiana."
            ),
            "expression": solution_str,
        }
    ]
