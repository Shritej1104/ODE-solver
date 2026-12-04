# ODE Solver (SymPy + Matplotlib)

[![tests](https://github.com/Shritej1104/ODE-solver/actions/workflows/tests.yml/badge.svg)](https://github.com/Shritej1104/ODE-solver/actions/workflows/tests.yml)

Solves ordinary differential equations symbolically and plots a particular solution. Small maths utility from my learning notes.

<p align="center"><img src="docs/example_second_order.png" width="480" alt="Solution of y'' + y = 0 with C1 = 1, C2 = 0.5"></p>

## Use

```bash
pip install -r requirements.txt
python ode_solver.py "Derivative(y(x), x) + y(x) - exp(x)"              # y' + y = e^x
python ode_solver.py "Derivative(y(x), (x, 2)) + y(x)" --c1 1 --c2 0.5  # y'' + y = 0
python -m pytest -q                                                       # 2 tests
```

```python
from ode_solver import solve_and_plot
solve_and_plot("Derivative(y(x), x) + y(x) - exp(x)", c1_value=1, x_range=(0, 5))
```

The original exploratory notebook is [`Inteactive_ODE_PDE_Solver+plotter.ipynb`](Inteactive_ODE_PDE_Solver+plotter.ipynb)
([open in Colab](https://colab.research.google.com/github/Shritej1104/ODE-solver/blob/main/Inteactive_ODE_PDE_Solver%2Bplotter.ipynb)).

## Notes

- Equations are written as the left-hand side of `... = 0`.
- Input is parsed with `sympy.sympify`, which evaluates Python: only pass equations you wrote yourself.
- Despite the notebook's name, partial differential equations are not handled.

## Licence

MIT — see [LICENSE](LICENSE).
