# MathEngine â€” Developed by BoxStone
# Technical namespace: kjwank
# Â© 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raÃ­z del repositorio.

"""
Parser controlado de expresiones matemÃ¡ticas.

Implementa la validaciÃ³n en capas descrita en ME-010 secciÃ³n 4:
1. ValidaciÃ³n de formato y tamaÃ±o.
2. Parseo controlado con lista blanca.
3. VerificaciÃ³n de sÃ­mbolos, funciones y operaciones permitidas.

Reglas aplicadas:
- No se usa eval ni exec.
- No se usa sympify sobre texto sin control previo.
- Se usa parse_expr con local_dict explÃ­cito y global_dict vacÃ­o.
- Se aplica evaluate=False durante el parseo.
- Se rechaza cualquier nombre fuera de la lista blanca.

Conforme a ME-010 secciones 4 y 5.
"""

from __future__ import annotations

import re

from sympy import (
    Abs,
    Add,
    E,
    Expr,
    Float,
    Function,
    I,
    Integer,
    Mul,
    Pow,
    Rational,
    Symbol,
    Integral,      # <-- AÑADIR
    Derivative,    # <-- AÑADIR
    Limit,         # <-- AÑADIR
    Sum,           # <-- AÑADIR
    Product,       # <-- AÑADIR
    acos,
    acosh,
    acot,
    acsc,
    asec,
    asin,
    asinh,
    atan,
    atanh,
    cbrt,
    ceiling,
    cos,
    cosh,
    cot,
    coth,
    csc,
    csch,
    exp,
    factorial,
    floor,
    gamma,
    log,
    nan,
    oo,
    pi,
    sec,
    sech,
    sign,
    sin,
    sinh,
    sqrt,
    tan,
    tanh,
    zoo,
)
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

from app.core.config import settings
from app.core.errors import InputError

# ---------------------------------------------------------------------------
# Lista blanca de sÃ­mbolos, constantes y funciones (ME-010 secciÃ³n 5)
# ---------------------------------------------------------------------------

_ALLOWED_VARIABLES: tuple[str, ...] = (
    "x",
    "y",
    "z",
    "t",
    "u",
    "v",
    "w",
    "n",
    "k",
    "a",
    "b",
    "c",
    "d",
    "m",
    "s",
)

_SYMBOLS: dict[str, Symbol] = {name: Symbol(name) for name in _ALLOWED_VARIABLES}

_CONSTANTS: dict[str, object] = {
    "pi": pi,
    "E": E,
    "I": I,
    "oo": oo,
    "zoo": zoo,
    "nan": nan,
}

_FUNCTIONS: dict[str, object] = {
    # TrigonomÃ©tricas
    "sin": sin,
    "cos": cos,
    "tan": tan,
    "cot": cot,
    "sec": sec,
    "csc": csc,
    # TrigonomÃ©tricas inversas
    "asin": asin,
    "acos": acos,
    "atan": atan,
    "acot": acot,
    "asec": asec,
    "acsc": acsc,
    # HiperbÃ³licas
    "sinh": sinh,
    "cosh": cosh,
    "tanh": tanh,
    "coth": coth,
    "sech": sech,
    "csch": csch,
    # HiperbÃ³licas inversas
    "asinh": asinh,
    "acosh": acosh,
    "atanh": atanh,
    # Exponenciales y logarÃ­tmicas
    "exp": exp,
    "log": log,
    "ln": log,
    "sqrt": sqrt,
    "cbrt": cbrt,
    # Valor absoluto y signo
    "Abs": Abs,
    "sign": sign,
    # Otras
    "floor": floor,
    "ceil": ceiling,
    "factorial": factorial,
    "gamma": gamma,
    # Operadores de cálculo
    "Integral": Integral,
    "integrate": Integral,
    "Derivative": Derivative,
    "diff": Derivative,
    "Limit": Limit,
    "limit": Limit,
    "Sum": Sum,
    "sum": Sum,
    "Product": Product,
    "product": Product,
}

# Funciones internas necesarias para que parse_expr pueda construir el Ã¡rbol.
# No se exponen al usuario: solo se usan durante el parseo.
_PARSER_BUILTINS: dict[str, object] = {
    "Integer": Integer,
    "Float": Float,
    "Rational": Rational,
    "Symbol": Symbol,
    "Add": Add,
    "Mul": Mul,
    "Pow": Pow,
}

# ---------------------------------------------------------------------------
# Patrones prohibidos (ME-010 secciÃ³n 5.5)
# ---------------------------------------------------------------------------

_FORBIDDEN_KEYWORDS: tuple[str, ...] = (
    "import",
    "eval",
    "exec",
    "open",
    "compile",
    "input",
    "lambda",
    "print",
    "globals",
    "locals",
    "getattr",
    "setattr",
    "delattr",
    "vars",
    "dir",
    "type",
    "object",
    "super",
    "classmethod",
    "staticmethod",
    "property",
    "__",
)

_FORBIDDEN_KEYWORD_PATTERN = re.compile(
    r"\b(" + "|".join(re.escape(k) for k in _FORBIDDEN_KEYWORDS) + r")\b|__"
)

# Caracteres permitidos: letras, dÃ­gitos, espacios, y operadores aritmÃ©ticos.
_ALLOWED_CHARS_PATTERN = re.compile(r"^[0-9a-zA-Z\s\+\-\*/\(\)\^\.]+$")

# ---------------------------------------------------------------------------
# FunciÃ³n pÃºblica
# ---------------------------------------------------------------------------


def parse_expression(
    expression: str,
    *,
    variable: str | None = None,
    module: str = "algebra",
    operation: str = "simplify",
) -> Expr:
    """
    Parsea una expresiÃ³n matemÃ¡tica de forma segura.

    Aplica la validaciÃ³n en capas de ME-010 secciÃ³n 4 y devuelve un Ã¡rbol
    de expresiÃ³n de SymPy listo para ser procesado por un motor matemÃ¡tico.

    Args:
        expression: ExpresiÃ³n matemÃ¡tica introducida por el usuario.
        variable: Variable principal de la operaciÃ³n (opcional). Si se indica,
            debe estar en la lista blanca.
        module: MÃ³dulo que invoca el parser (para clasificaciÃ³n de errores).
        operation: OperaciÃ³n solicitada (para clasificaciÃ³n de errores).

    Returns:
        ExpresiÃ³n de SymPy lista para ser procesada.

    Raises:
        InputError: Si la expresiÃ³n no supera alguna de las validaciones.
    """
    # ------------------------------------------------------------------
    # Capa 1: validaciÃ³n de formato y tamaÃ±o
    # ------------------------------------------------------------------
    expression = _validate_not_empty(expression, module, operation)
    expression = _validate_length(expression, module, operation)
    _validate_characters(expression, module, operation)
    _validate_forbidden_patterns(expression, module, operation)

    # ------------------------------------------------------------------
    # Capa 2: parseo controlado
    # ------------------------------------------------------------------
    local_dict = _build_local_dict(variable)
    tree = parse_expr(
        expression,
        local_dict=local_dict,
        global_dict={},
        transformations=standard_transformations + (
            convert_xor,
            implicit_multiplication_application,
        ),
        evaluate=False,
    )

    # ------------------------------------------------------------------
    # Capa 3: verificaciÃ³n del Ã¡rbol
    # ------------------------------------------------------------------
    _validate_tree(tree, variable, module, operation)

    return tree


# ---------------------------------------------------------------------------
# Validaciones
# ---------------------------------------------------------------------------


def _validate_not_empty(expression: str, module: str, operation: str) -> str:
    """Valida que la expresiÃ³n no estÃ© vacÃ­a (E-ENT-01)."""
    if not isinstance(expression, str) or not expression.strip():
        raise InputError(
            code="E-ENT-01",
            message="La expresiÃ³n estÃ¡ vacÃ­a.",
            module=module,
            operation=operation,
        )
    return expression.strip()


def _validate_length(expression: str, module: str, operation: str) -> str:
    """Valida que la expresiÃ³n no exceda el lÃ­mite (E-ENT-02)."""
    if len(expression) > settings.max_expression_length:
        raise InputError(
            code="E-ENT-02",
            message="La expresiÃ³n es demasiado larga.",
            details=(
                f"Longitud mÃ¡xima permitida: {settings.max_expression_length} "
                f"caracteres."
            ),
            module=module,
            operation=operation,
        )
    return expression


def _validate_characters(expression: str, module: str, operation: str) -> None:
    """Valida que la expresiÃ³n solo contenga caracteres permitidos (E-ENT-03)."""
    if not _ALLOWED_CHARS_PATTERN.match(expression):
        raise InputError(
            code="E-ENT-03",
            message="La expresiÃ³n contiene caracteres no permitidos.",
            details="Solo se permiten letras, dÃ­gitos y los operadores + - * / ( ) ^ .",
            module=module,
            operation=operation,
        )


def _validate_forbidden_patterns(expression: str, module: str, operation: str) -> None:
    """Rechaza construcciones peligrosas (E-ENT-05)."""
    if _FORBIDDEN_KEYWORD_PATTERN.search(expression):
        raise InputError(
            code="E-ENT-05",
            message="La expresiÃ³n contiene construcciones no permitidas.",
            details="Se detectÃ³ una palabra clave o construcciÃ³n reservada.",
            module=module,
            operation=operation,
        )


def _build_local_dict(variable: str | None) -> dict[str, object]:
    """
    Construye el diccionario local para parse_expr.

    Incluye las funciones internas necesarias para el parseo, las constantes,
    las funciones permitidas y los sÃ­mbolos admitidos. Si se especifica una
    variable, se valida que estÃ© en la lista blanca.
    """
    if variable is not None and variable not in _ALLOWED_VARIABLES:
        raise InputError(
            code="E-ENT-06",
            message="La variable indicada no estÃ¡ permitida.",
            details=f"Variables permitidas: {', '.join(_ALLOWED_VARIABLES)}.",
            module="algebra",
            operation="parse",
        )

    local_dict: dict[str, object] = {}
    local_dict.update(_PARSER_BUILTINS)
    local_dict.update(_CONSTANTS)
    local_dict.update(_FUNCTIONS)
    local_dict.update(_SYMBOLS)
    return local_dict


def _parse(
    expression: str,
    local_dict: dict[str, object],
    module: str,
    operation: str,
) -> Expr:
    """Parsea la expresiÃ³n con parse_expr y maneja los errores (E-ENT-04)."""
    try:
        tree = parse_expr(
            expression,
            local_dict=local_dict,
            global_dict={},
            transformations=(*standard_transformations, convert_xor),
            evaluate=False,
        )
    except Exception as exc:
        raise InputError(
            code="E-ENT-04",
            message="Sintaxis invÃ¡lida en la expresiÃ³n.",
            details=str(exc),
            module=module,
            operation=operation,
        ) from exc

    if not isinstance(tree, Expr):
        raise InputError(
            code="E-ENT-04",
            message="La expresiÃ³n no produjo una estructura matemÃ¡tica vÃ¡lida.",
            module=module,
            operation=operation,
        )

    return tree


def _validate_tree(
    tree: Expr,
    variable: str | None,
    module: str,
    operation: str,
) -> None:
    """Verifica que el Ã¡rbol use solo sÃ­mbolos y funciones permitidos (E-ENT-05, E-ENT-06)."""
    # SÃ­mbolos permitidos
    allowed_symbol_names = set(_ALLOWED_VARIABLES)
    if variable is not None:
        allowed_symbol_names.add(variable)

    for symbol in tree.atoms(Symbol):
        if str(symbol) not in allowed_symbol_names:
            raise InputError(
                code="E-ENT-06",
                message=f"El sÃ­mbolo '{symbol}' no estÃ¡ permitido.",
                details=f"Variables permitidas: {', '.join(_ALLOWED_VARIABLES)}.",
                module=module,
                operation=operation,
            )

    # Funciones permitidas (por nombre)
    allowed_function_names = set(_FUNCTIONS.keys())
    for func in tree.atoms(Function):
        name = func.func.__name__
        if name not in allowed_function_names:
            raise InputError(
                code="E-ENT-05",
                message=f"La funciÃ³n '{name}' no estÃ¡ permitida.",
                details="La funciÃ³n no forma parte de la lista blanca del mÃ³dulo.",
                module=module,
                operation=operation,
            )

