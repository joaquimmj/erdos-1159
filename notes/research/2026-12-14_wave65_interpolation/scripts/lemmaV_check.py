"""Exact check of Lemma V (memo section 5) on stored sets with p <= 61 and on S_A(27):
   SS_within(S) + SS_within(off S) of c_g(P) = sum_{L through P} g(y_L)  equals  q (q^2+q+1) rho_tau(g)^2,
   rho_tau(g)^2 = Var_tau(g) - Cov_tau(g,y)^2 / Var_tau(y),  tau_i = t_i/(q^2+q+1),  in exact rational arithmetic.
Usage: python3 -B lemmaV_check.py > ../out/lemmaV_check.txt"""
from fractions import Fraction as Fr
import numpy as np, random
from core import *

rng = random.Random(2)
n = 0
for lab, p, S in stored_sets(maxp=61):
    lines = all_points(p); N = len(lines)
    ld = loads(p, S, lines); C = int(ld.max())
    a = pencil_counts(p, lines, lines, ld - 1, C)
    Sset = set(S); inS = np.array([tuple(int(c) for c in P) in Sset for P in lines])
    tv = np.bincount(ld, minlength=C + 1)[1:]
    for trial in range(4):
        g = [rng.randrange(0, 4) for _ in range(C)]
        c = a @ np.array(g)
        def ss(v):
            v = [int(x) for x in v]; m = Fr(sum(v), len(v)); return sum((Fr(x) - m) ** 2 for x in v)
        lhs = ss(c[inS]) + ss(c[~inS])
        E = lambda f: sum(Fr(int(tv[i - 1]) * f(i), N) for i in range(1, C + 1))
        varg = E(lambda i: g[i - 1] ** 2) - E(lambda i: g[i - 1]) ** 2
        vary = E(lambda i: i * i) - E(lambda i: i) ** 2
        cov = E(lambda i: i * g[i - 1]) - E(lambda i: i) * E(lambda i: g[i - 1])
        rhs = p * N * (varg - cov * cov / vary)
        assert lhs == rhs, (lab, g, lhs, rhs)
        n += 1
print("Lemma V verified exactly on", n, "(set, weight) pairs")
