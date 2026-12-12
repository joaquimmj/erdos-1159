#!/usr/bin/env python3
"""Which side of Conjecture J does Proposition S need?  Line-class load X = Lambda(gamma) on {1..C} (blocking + cap C),
mean mu = k*lambda in [1, C].  The first two factorial moments are known exactly (J2): E(X)_1 = mu, E(X)_2 = mu^2
(up to O(1/p), modelled by relative slack tol2).  For i = 3..j we impose only ONE side of the Poisson value mu^i:
  'upper':  E(X)_i <= mu^i (1+tol)      (what upper bounds on the counts C_i(pattern) would give)
  'lower':  E(X)_i >= mu^i (1-tol)      (what lower bounds on the counts would give)
Report j0 = least j such that the LP is infeasible for every mu on a grid in [1, C] (None if never up to 2C+2).
Grid scan with a floating-point LP solver: not a certificate.  Usage: python3 onesided_lp.py"""
import numpy as np
from scipy.optimize import linprog

def ff(x, i):
    return float(np.prod([x - r for r in range(i)]))

def feasible(C, mu, j, side, tol, tol2=1e-3):
    xs = np.arange(1, C + 1)
    Aeq = [np.ones(C)]; beq = [1.0]
    Aub, bub = [], []
    for i in range(1, j + 1):
        row = np.array([ff(x, i) for x in xs]); t = mu ** i
        if i <= 2:
            Aub += [row, -row]; bub += [t * (1 + tol2), -t * (1 - tol2)]
        elif side == 'upper':
            Aub.append(row); bub.append(t * (1 + tol))
        else:
            Aub.append(-row); bub.append(-t * (1 - tol))
    r = linprog(np.zeros(C), A_ub=np.array(Aub), b_ub=np.array(bub), A_eq=np.array(Aeq), b_eq=np.array(beq),
                bounds=[(0, None)] * C, method='highs')
    return r.status == 0

if __name__ == '__main__':
    for side in ('upper', 'lower'):
        for tol in (0.0, 0.1, 0.5):
            out = []
            for C in range(4, 13):
                mus = np.linspace(1.0, C, 300)
                j0 = None
                for j in range(2, 2 * C + 3):
                    if not any(feasible(C, mu, j, side, tol) for mu in mus):
                        j0 = j; break
                out.append((C, j0))
            print(f'{side:5s} tol {tol}: (C, j0) =', out, flush=True)
    # which mu survive the exact first two moments alone (the W25 S2 "C >= 4" statement)
    for C in (4, 5, 8):
        ok = [round(mu, 2) for mu in np.linspace(1.0, C, 300) if feasible(C, mu, 2, 'upper', 0.0)]
        print(f'C={C}: two exact moments feasible for mu in [{min(ok) if ok else None}, {max(ok) if ok else None}]')
