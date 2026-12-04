"""Symbolic ODE solver with plotting (SymPy + Matplotlib).

Usage:
    python ode_solver.py "Derivative(y(x), x) + y(x) - exp(x)"
    python ode_solver.py "Derivative(y(x), (x, 2)) - y(x)" --c1 1 --c2 0 --xmax 3
"""
from __future__ import annotations

import argparse

import numpy as np
import sympy as sp

x = sp.Symbol("x")
y = sp.Function("y")


def parse_ode(text: str) -> sp.Expr:
    """Parse an ODE written as `expression = 0` in terms of y(x) and x.

    sympify evaluates Python internally, so only pass input you wrote yourself."""
    return sp.sympify(text, locals={"x": x, "y": y, "Derivative": sp.Derivative, "exp": sp.exp,
                                    "sin": sp.sin, "cos": sp.cos})


def solve(ode_expr: sp.Expr) -> sp.Eq:
    """General solution of ode_expr = 0."""
    return sp.dsolve(sp.Eq(ode_expr, 0), y(x))


def particular(solution: sp.Eq, constants: dict[str, float]):
    """Substitute integration constants (C1, C2, ...) and return a NumPy function of x."""
    subs = {sp.Symbol(k): v for k, v in constants.items()}
    for c in solution.rhs.free_symbols - {x}:
        subs.setdefault(c, 0.0)
    return sp.lambdify(x, solution.rhs.subs(subs), "numpy")


def solve_and_plot(ode_expr, c1_value=1.0, c2_value=0.0, x_range=(0.0, 5.0), show=True, save=None):
    """Solve ode_expr = 0, plot the particular solution with C1, C2 and return the general solution."""
    import matplotlib.pyplot as plt

    if isinstance(ode_expr, str):
        ode_expr = parse_ode(ode_expr)
    solution = solve(ode_expr)
    f = particular(solution, {"C1": c1_value, "C2": c2_value})
    X = np.linspace(*x_range, 200)
    Y = np.broadcast_to(f(X), X.shape)
    plt.figure(figsize=(6, 4))
    plt.plot(X, Y, label=f"C1={c1_value}, C2={c2_value}")
    plt.xlabel("x"); plt.ylabel("y(x)"); plt.grid(True); plt.legend()
    plt.title(sp.sstr(solution))
    if save:
        plt.savefig(save, dpi=120, bbox_inches="tight")
    if show:
        plt.show()
    plt.close()
    return solution


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ode", help="left-hand side of `... = 0`, e.g. \"Derivative(y(x), x) + y(x) - exp(x)\"")
    ap.add_argument("--c1", type=float, default=1.0)
    ap.add_argument("--c2", type=float, default=0.0)
    ap.add_argument("--xmax", type=float, default=5.0)
    ap.add_argument("--save", help="save the plot to this file instead of showing it")
    a = ap.parse_args()
    sol = solve_and_plot(a.ode, a.c1, a.c2, (0.0, a.xmax), show=a.save is None, save=a.save)
    print("General solution:", sol)


if __name__ == "__main__":
    main()
