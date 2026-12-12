#!/usr/bin/env python3
"""How many Poisson factorial moments are needed to force an empty line class (Singer route, memo section 4).
For a cap C and mean mu = k*lambda in [1, C], ask whether some distribution on {1,...,C} (no zero loads) has
factorial moments E[(X)_i] = mu^i for i = 1..j (exact Poisson values).  j0(C) = least j such that this is
infeasible for every mu on a grid in [1, C] (with slack tol relative to mu^i).
Usage: python3 moment_lp.py"""
import numpy as np
from scipy.optimize import linprog
from math import comb, factorial

def feasible(C, mu, j, tol):
    xs = np.arange(1, C + 1)
    A = [np.ones(C)]; b = [1.0]
    Aub, bub = [], []
    for i in range(1, j + 1):
        row = np.array([float(np.prod([x - r for r in range(i)])) for x in xs])
        t = mu ** i
        Aub += [row, -row]; bub += [t * (1 + tol), -t * (1 - tol)]
    r = linprog(np.zeros(C), A_ub=np.array(Aub), b_ub=np.array(bub), A_eq=np.array(A), b_eq=np.array(b),
                bounds=[(0, None)] * C, method='highs')
    return r.status == 0

for tol in (0.0, 0.02, 0.1):
    out = []
    for C in range(4, 13):
        mus = np.linspace(1.0, C, 400)
        j0 = None
        for j in range(1, 2 * C + 3):
            if not any(feasible(C, mu, j, tol) for mu in mus):
                j0 = j; break
        out.append((C, j0))
    print(f'relative slack {tol}: (C, j0) =', out, flush=True)
