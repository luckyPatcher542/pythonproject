"""Script de ejemplo: muestra cómo usar el paquete para una parábola simple."""
from proyecto_calculo import core, utils
import sympy as sp


def example_parabola():
    expr, x = core.parse_function("x**2")
    deriv = core.derivative(expr, x)
    crit = core.critical_points(expr, x)
    length = core.arc_length(expr, x, 0, 1)
    explain = core.explain_arc_length(expr, x, 0, 1)
    print("Parábola y = x^2")
    print("Derivada:", deriv)
    print("Puntos críticos:", crit)
    print("Longitud arco [0,1]:", length)
    print("Explicación:", explain)
    fnum = utils.to_numeric_function(expr, x)
    utils.plot_function(fnum, -1, 1, points=crit, title="y = x^2")


if __name__ == "__main__":
    example_parabola()
