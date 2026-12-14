"""Truncated moment problem for widths t = 2, 3 with the full root-product model.
Families of limiting profiles (all realisable for suitable e | p-1):
  w whole curves (beta = 1), h 'coset' curves (B = index-d subgroup of Z_e, all offsets aligned),
  h2 coset curves with offsets shifted by 1, and a Poisson part lam (one class per curve, e -> infinity).
For each family member compute the model law nu exactly, its factorial moments M_1..M_J, and decide
(exactly, by solving the Vandermonde system when J = C-1, by LP otherwise) whether some law on {1..C}
has the same first J factorial moments.
Output: feasible points = explicit moment sequences that the first J moments cannot exclude."""
import numpy as np, sys
from math import factorial, exp, comb
from scipy.optimize import linprog
from torus_model import fix_dist, curve_law_given_R

def poisson(lam, n=80):
    k = np.arange(n); out = np.zeros(n); out[0] = exp(-lam)
    for i in range(1, n): out[i] = out[i-1] * lam / i
    return out

def nu_family(t, d, w, h, h2, lam):
    e = d  # coset curves: B = {0} in Z_d (index-d subgroup), r uniform in Z_d
    cw = curve_law_given_R(t, 1, {0})  # whole curve, e = 1 (law independent of r)
    ch = curve_law_given_R(t, e, {0})
    tot = None
    for r in range(e):
        L = np.array([1.0])
        for _ in range(w): L = np.convolve(L, cw[0])
        for _ in range(h): L = np.convolve(L, ch[r % e])
        for _ in range(h2): L = np.convolve(L, ch[(r + 1) % e])
        L = np.convolve(L, poisson(lam))
        tot = L if tot is None else tot + L
    return tot / e

def fm(law, J):
    k = np.arange(len(law), dtype=float); res = []
    for j in range(J + 1):
        ff = np.ones_like(k)
        for i in range(j): ff *= (k - i)
        res.append(float((ff * law).sum()))
    return np.array(res)

def feasible(M, C):
    J = len(M) - 1
    A = np.array([[np.prod([k - i for i in range(j)]) for k in range(1, C + 1)] for j in range(J + 1)], float)
    # minimise max relative violation delta
    n = C
    c = np.zeros(n + 1); c[-1] = 1
    sc = np.maximum(1, np.abs(M))
    Aub = np.vstack([np.hstack([A / sc[:, None], -np.ones((J + 1, 1))]), np.hstack([-A / sc[:, None], -np.ones((J + 1, 1))])])
    bub = np.concatenate([M / sc, -M / sc])
    r = linprog(c, A_ub=Aub, b_ub=bub, bounds=[(0, None)] * n + [(0, None)], method='highs')
    return r.fun, r.x[:n]

def main():
    out = []
    for t in (2, 3):
        for C in range(4, 8):
            for J in range(4, C + 1):
                best = (9, None)
                for d in (2, 3, 4):
                    for w in range(0, 4):
                        for h in range(0, 7):
                            for h2 in (0, h // 2):
                                for lam in np.arange(0, C + 0.001, 0.05):
                                    nu = nu_family(t, d, w, h, h2, lam)
                                    M = fm(nu, J)
                                    if not (1 <= M[1] <= C): continue
                                    dlt, pi = feasible(M, C)
                                    if dlt < best[0]:
                                        best = (dlt, (d, w, h, h2, round(float(lam), 3), M[1:].round(4).tolist(), pi.round(4).tolist(), round(float(nu[0]), 4)))
                line = f"t={t} C={C} J={J}: min max-rel-violation over families = {best[0]:.2e}  witness (d,w,h,h2,lam, M_1..M_J, law on 1..C, nu(0)) = {best[1]}"
                print(line, flush=True)

if __name__ == "__main__":
    main()
