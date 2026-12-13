"""Explicit constants of Theorem G (memo section 4) and a search for small nu(0).
(1) kappa_t = ln(1/d_t)/(1-d_t), d_t = derangement probability in S_t.
(2) p0(C, t, e) = (5 e^{kappa_t C'} sum_{i<=J} (i+4) t^i e^{i-1} C'^i / i!)^2, J = 2*ceil(C/2), C' = C(1+2/p) ~ C.
(3) window exponent 1/(2J-2) for e at fixed t, C.
(4) heuristic search: min nu(0) over the model families (whole curves, aligned coset curves, Poisson part)
    at fixed mu, compared with exp(-kappa_t mu) and exp(-mu)."""
import numpy as np
from math import factorial, log, exp, ceil
from fractions import Fraction
from itertools import permutations
from lp_truncation import nu_family

def d(t):
    c = sum(1 for pm in permutations(range(t)) if all(i != x for i, x in enumerate(pm)))
    return Fraction(c, factorial(t))

print("kappa_t:")
for t in range(2, 9):
    dt = float(d(t)); print(f"  t={t} d_t={d(t)} kappa_t={log(1/dt)/(1-dt):.4f}")
print("Bonferroni identity check: sum_{i<=J}(-1)^i C(L,i) = (-1)^J C(L-1,J), J=4,6, L=0..12")
from math import comb
for J in (4, 6):
    assert all(sum((-1)**i * comb(L, i) for i in range(J + 1)) == ((-1)**J * comb(L - 1, J) if L >= 1 else 1) for L in range(13))
print("  ok")
print("\nExplicit p0(C,t,e) (Theorem G, fixed C):  log10 p0 ; window: e <= c p^{1/(2J-2)}")
for t in (2, 3):
    k = log(1 / float(d(t))) / (1 - float(d(t)))
    for C in range(4, 11):
        J = 2 * ceil(C / 2)
        row = []
        for e in (1, 10, 100, 1000):
            S = sum((i + 4) * t**i * e**(i - 1) * C**i / factorial(i) for i in range(1, J + 1))
            p0 = (5 * exp(k * C) * S) ** 2
            p0 = max(p0, (2 * J + 3) ** 2)
            row.append(f"e={e}: {log(p0,10):6.1f}")
        print(f"  t={t} C={C:2d} J={J:2d} exponent 1/(2J-2)={1/(2*J-2):.4f}  " + "  ".join(row))
print("\nGrowth form: largest C excluded for given p, t, e (all C' <= C excluded)")
for t in (2, 3):
    k = log(1 / float(d(t))) / (1 - float(d(t)))
    for lp in (20, 50, 100, 200, 1000):
        for le in (0, 1, 3, lp / 20):
            best = 0
            for C in range(1, 400):
                J = 2 * ceil(C / 2)
                lS = max((log(i + 4) + i * log(t) + (i - 1) * le * log(10) + i * log(C) - sum(log(m) for m in range(1, i + 1))) for i in range(1, J + 1)) + log(J)
                if log(5) + k * C + lS < 0.5 * lp * log(10) and log(C, 10) < (lp - le) - log(t, 10):
                    best = C
                else:
                    break
            print(f"  t={t} p=10^{lp} e=10^{le:g}: no invariant (1..C)-set for C <= {best}")
print("\nHeuristic search: min nu(0) over families at mu in {2,3,4,5}")
for t in (2, 3):
    k = log(1 / float(d(t))) / (1 - float(d(t)))
    for mu in (2, 3, 4, 5):
        best = (9, None)
        for dd in (2, 3, 4):
            for w in range(0, mu + 1):
                for h in range(0, 2 * dd * mu + 1):
                    for h2 in range(0, h + 1):
                        lam = mu - w - (h + h2) / dd
                        if lam < -1e-9: continue
                        nu = nu_family(t, dd, w, h, h2, max(lam, 0))
                        if nu[0] < best[0]: best = (nu[0], (dd, w, h, h2, round(lam, 3)))
        print(f"  t={t} mu={mu}: min nu(0)={best[0]:.4f} at (d,w,h,h2,lam)={best[1]};  exp(-mu)={exp(-mu):.4f}  bound exp(-kappa mu)={exp(-k*mu):.4f}")
