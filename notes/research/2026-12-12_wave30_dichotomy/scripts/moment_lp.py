#!/usr/bin/env python3
"""Moment LP for (1..C)-load histograms (field-agnostic, q -> infinity limit).
Variables h_1..h_C >= 0 (fraction of lines of load k); constraints
  sum h = 1, sum k h_k = mu, sum C(k,2) h_k = mu^2/2   (the two moment identities, q -> inf).
For j = 3..C reports min/max of t_j = sum C(k,j) h_k divided by the Poisson value mu^j/j!,
and the least possible worst relative deviation  eps*(mu) = min_h max_{3<=j<=C} |t_j/(mu^j/j!) - 1|.
usage: python3 moment_lp.py
"""
import numpy as np
from math import comb, factorial
from scipy.optimize import linprog

def base(C, mu):
    ks = np.arange(1, C + 1)
    A = np.array([np.ones(C), ks, [comb(k, 2) for k in ks]], float)
    b = np.array([1.0, mu, mu * mu / 2])
    return ks, A, b

def trange(C, mu, j):
    ks, A, b = base(C, mu)
    c = np.array([comb(k, j) for k in ks], float)
    lo = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * C)
    hi = linprog(-c, A_eq=A, b_eq=b, bounds=[(0, None)] * C)
    if lo.status != 0:
        return None
    P = mu ** j / factorial(j)
    return lo.fun / P, -hi.fun / P

def minmaxdev(C, mu):
    ks, A, b = base(C, mu)
    # variables h_1..h_C, e ; minimise e s.t. |t_j/P_j - 1| <= e for j = 3..C
    nv = C + 1
    Aeq = np.hstack([A, np.zeros((3, 1))])
    Aub, bub = [], []
    for j in range(3, C + 1):
        P = mu ** j / factorial(j)
        row = np.array([comb(k, j) / P for k in ks] + [0.0])
        r1 = row.copy(); r1[-1] = -1; Aub.append(r1); bub.append(1.0)
        r2 = -row; r2[-1] = -1; Aub.append(r2); bub.append(-1.0)
    c = np.zeros(nv); c[-1] = 1
    res = linprog(c, A_ub=np.array(Aub), b_ub=np.array(bub), A_eq=Aeq, b_eq=b,
                  bounds=[(0, None)] * nv)
    return res.fun if res.status == 0 else None

if __name__ == "__main__":
    for C in range(4, 10):
        disc = C * C - 4 * C
        lo, hi = (C - disc ** .5) / 2, (C + disc ** .5) / 2
        print(f"C={C}: moment window mu in [{lo:.3f}, {hi:.3f}]")
        for mu in np.linspace(lo, hi, 7)[1:-1]:
            parts = []
            for j in range(3, C + 1):
                r = trange(C, mu, j)
                parts.append(f"t{j}/Poi in [{r[0]:.3f},{r[1]:.3f}]")
            e = minmaxdev(C, mu)
            print(f"  mu={mu:.3f}  eps*={e:.3f}  " + "  ".join(parts))
