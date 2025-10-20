"""Funciones principales: parseo, derivadas, puntos críticos, longitud de arco y explicaciones."""
from typing import Tuple, List
import sympy as sp
import numpy as np


def parse_function(expr: str, var_name: str = "x") -> Tuple[sp.Expr, sp.Symbol]:
    """Parsea una expresión de texto a un objeto sympy.

    Retorna (expr_sympy, simbolo_variable)
    """
    x = sp.symbols(var_name)
    expr_sym = sp.sympify(expr)
    return expr_sym, x


def derivative(expr: sp.Expr, x: sp.Symbol, n: int = 1) -> sp.Expr:
    return sp.diff(expr, x, n)


def critical_points(expr: sp.Expr, x: sp.Symbol) -> List[sp.Eq]:
    """Calcula puntos críticos: donde f'(x)=0 o no existe.

    Retorna lista de soluciones.
    """
    f1 = sp.diff(expr, x)
    sols = sp.solve(sp.Eq(f1, 0), x)
    return sols


def arc_length(expr: sp.Expr, x: sp.Symbol, a: float, b: float) -> float:
    """Calcula la longitud de arco de y=f(x) entre a y b."""
    f1 = sp.diff(expr, x)
    integrand = sp.sqrt(1 + f1**2)
    integral = sp.integrate(integrand, (x, a, b))
    return float(sp.N(integral))


def magnitude(vector: List[float]) -> float:
    arr = np.array(vector, dtype=float)
    return float(np.linalg.norm(arr))


def explain_derivative(expr: sp.Expr, x: sp.Symbol) -> str:
    f1 = sp.diff(expr, x)
    return f"Derivada de {sp.srepr(expr)} con respecto a {x} es {sp.srepr(f1)}."


def explain_arc_length(expr: sp.Expr, x: sp.Symbol, a: float, b: float) -> str:
    f1 = sp.diff(expr, x)
    return (
        f"Para la longitud de arco se calcula \nL = \int_{{{a}}}^{{{b}}} \sqrt{{1 + (f'(x))^2}} dx, "
        f"donde f'(x) = {sp.srepr(f1)}. Se evalúa la integral entre {a} y {b}."
    )
