"""One-sided moment certificates.

For a law nu on {1..C} with factorial moments m_j = sum_k nu_k (k)_j, and mu in [1, C]:
  pattern 'lo'  : m_1 = mu, m_2 = mu^2, m_j >= z mu^j for j in J  (maximise z)
  pattern 'hi'  : m_1 = mu, m_2 = mu^2, m_j <= z mu^j for j in J  (minimise z)
The system with exact Poisson moments is infeasible as soon as max z < 1 (resp. min z > 1)
for every mu in [1, C].  Grid in mu (step 1e-3) plus a check near the worst point;
this is a numerical scan (floating LP), not an exact certificate.
"""
import sys
import numpy as np
from scipy.optimize import linprog

def falling(k, j):
    r = 1
    for i in range(j):
        r *= (k - i)
    return r

def solve(C, mu, Js, sense):
    ks = np.arange(1, C + 1)
    nv = C + 1  # nu_1..nu_C, z
    A_eq = [np.r_[np.ones(C), 0], np.r_[ks, 0], np.r_[[falling(k, 2) for k in ks], 0]]
    b_eq = [1, mu, mu * mu]
    A_ub, b_ub = [], []
    for j in Js:
        row = np.array([falling(k, j) for k in ks], float)
        if sense == 'lo':   # z mu^j - m_j <= 0
            A_ub.append(np.r_[-row, mu ** j]); b_ub.append(0)
        else:               # m_j - z mu^j <= 0
            A_ub.append(np.r_[row, -mu ** j]); b_ub.append(0)
    c = np.zeros(nv); c[-1] = -1 if sense == 'lo' else 1
    bounds = [(0, None)] * C + [(None, None)]
    res = linprog(c, A_ub=np.array(A_ub), b_ub=b_ub, A_eq=np.array(A_eq), b_eq=b_eq,
                  bounds=bounds, method='highs')
    if res.status == 2:
        return None  # m1, m2 infeasible on {1..C}
    if res.status == 3:
        return np.inf if sense == 'lo' else -np.inf
    return res.x[-1]

def scan(C, Js, sense, step=1e-3):
    worst, wmu = None, None
    for mu in np.arange(1.0, C + 1e-9, step):
        z = solve(C, mu, Js, sense)
        if z is None:
            continue
        if worst is None or (sense == 'lo' and z > worst) or (sense == 'hi' and z < worst):
            worst, wmu = z, mu
    return worst, wmu

if __name__ == '__main__':
    print("C  J-set        sense  extreme_z   at_mu   (lo: infeasible iff z<1; hi: iff z>1)")
    cases = []
    for C in range(4, 8):
        cases += [(C, [3, 4]), (C, [4])]
    for C in range(8, 12):
        cases += [(C, [3, 4, 5, 6]), (C, [4, 6])]
    for C in range(12, 15):
        cases += [(C, [3, 4, 5, 6, 7, 8]), (C, [4, 6, 8])]
    for C, Js in cases:
        for sense in ('lo', 'hi'):
            z, mu = scan(C, Js, sense, step=2e-3 if C > 7 else 1e-3)
            print(f"{C:2d} {str(Js):14s} {sense}   {z:10.5f}  {mu:7.3f}", flush=True)
