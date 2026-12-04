import sys
from pathlib import Path

import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ode_solver as o  # noqa: E402


def test_first_order_matches_analytic_solution():
    sol = o.solve(o.parse_ode("Derivative(y(x), x) + y(x) - exp(x)"))
    f = o.particular(sol, {"C1": 1.0})
    X = np.linspace(0, 2, 5)
    assert np.allclose(f(X), np.exp(-X) + np.exp(X) / 2)       # y = C1 e^-x + e^x / 2


def test_second_order_solution_satisfies_the_ode():
    ode = o.parse_ode("Derivative(y(x), (x, 2)) - y(x)")
    sol = o.solve(ode)
    assert sp.simplify(ode.subs(o.y(o.x), sol.rhs).doit()) == 0

