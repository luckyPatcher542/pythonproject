"""Funciones auxiliares: convertir expresiones sympy a funciones numéricas y graficar."""
from typing import Callable
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp


def to_numeric_function(expr: sp.Expr, x: sp.Symbol) -> Callable[[np.ndarray], np.ndarray]:
    f = sp.lambdify(x, expr, modules=["numpy"])
    return f


def plot_function(f_numeric: Callable, a: float, b: float, points: list = None, title: str = "Curva"):
    xs = np.linspace(a, b, 400)
    ys = f_numeric(xs)
    plt.figure()
    plt.plot(xs, ys, label=title)
    if points:
        px = [p for p in points]
        py = [f_numeric(p) for p in points]
        plt.scatter(px, py, color='red')
        for i, p in enumerate(points):
            plt.annotate(f"p{i}: {p:.3f}", (px[i], py[i]))
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    plt.legend()
    plt.title(title)
    plt.grid(True)
    plt.show()
