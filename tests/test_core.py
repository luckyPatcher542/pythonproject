import sympy as sp
from proyecto_calculo import core


def test_derivative():
    expr, x = core.parse_function("x**3")
    d = core.derivative(expr, x)
    assert sp.simplify(d - 3*x**2) == 0


def test_critical_points():
    expr, x = core.parse_function("x**2 - 4*x")
    crit = core.critical_points(expr, x)
    # f'(x)=2x-4 -> x=2
    assert 2 in [sp.N(c) for c in crit]


def test_arc_length():
    expr, x = core.parse_function("x")
    L = core.arc_length(expr, x, 0, 1)
    # line y=x from 0 to1 has length sqrt(2)
    assert abs(L - (2**0.5)) < 1e-6
