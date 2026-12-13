"""Is the low eps-support / high Jensen gap of the constructed witnesses (p >= 31) a property of the standard chart
(the symmetry group fixes it) or of every chart?  Per chart: mean Jensen gap over radial lines and mean
eps-support fraction (eps = 0.1); standard chart and 4 random charts; witnesses (p >= 23) and one random set
each.  Usage: python3 scripts/charts_check.py   (from the repository root; seconds)"""
import sys, os, random, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF
from sets import Plane, read_triples, from_triples, random_set, PRIME_WITNESSES
from robust import eps_support


def chart_vals(Pl, T):
    p = Pl.F.q
    A, I = Pl.chart(T)
    H = np.fft.fft2(A.astype(float))
    gaps, fr = [], []
    for m in range(p + 1):
        n = (-m % p, 1) if m < p else (1, 0)
        v = np.array([H[(s * n[0]) % p, (s * n[1]) % p] for s in range(1, p)])
        a2 = np.abs(v) ** 2
        gaps.append(math.log(a2.mean()) - np.log(a2).mean())
        fr.append(eps_support(v, 0.1) / (p - 1))
    return np.mean(gaps), np.mean(fr)


rng = random.Random(31)
for path, p, C in PRIME_WITNESSES:
    if p < 23:
        continue
    Pl = Plane(GF(p))
    S = from_triples(Pl, read_triples(path))
    R = random_set(Pl, len(S), rng)
    for name, T in (("witness", S), ("random", R)):
        res = [chart_vals(Pl, T)]
        for _ in range(4):
            res.append(chart_vals(Pl, Pl.apply(Pl.random_matrix(rng), T)))
        print(f"p={p:3d} {name:8s} standard: gap {res[0][0]:.3f} eps-frac {res[0][1]:.3f} | random charts: gap "
              + " ".join(f"{r[0]:.3f}" for r in res[1:]) + " | eps-frac " + " ".join(f"{r[1]:.3f}" for r in res[1:]),
              flush=True)
