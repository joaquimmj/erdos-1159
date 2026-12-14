"""q = 2^r, r odd.  Direction sets of F_2-linear maps f(x) = a x^4 + b x^2 (kernel of f - m x has
dimension <= 2 for every m).  Reports min |D_f| against the De Beule-Van de Voorde bound 2^(r-1)+1
and searches two-graph sets S = graph(f) u graph(g + delta x) u I (I = points at infinity in the
common directions, plus (0:1:0) if I is empty) for cap <= 5.
Usage: python3 char2_dirs.py r"""
import sys, itertools
import numpy as np
from gf import GF, summary

r = int(sys.argv[1])
F = GF(2, r)
q = F.q
x = np.arange(q)
x2, x4 = F.powvec(2), F.powvec(4)


def fvals(a, b, c=0):
    return F.ADD[F.ADD[F.MUL[a, x4], F.MUL[b, x2]], F.MUL[c, x]]


def dirs(fv):
    nz = np.arange(1, q)
    ratios = F.MUL[fv[nz], F.INV[nz]]
    cnt = np.bincount(ratios, minlength=q)
    return set(np.nonzero(cnt)[0].tolist()), cnt


stats = {}
small = []
for a in range(q):
    for b in range(q):
        if a == 0 and b == 0:
            continue
        D, cnt = dirs(fvals(a, b))
        stats[len(D)] = stats.get(len(D), 0) + 1
        small.append((len(D), a, b, D))
print(f"q={q}: |D_f| distribution over (a,b) != 0:", dict(sorted(stats.items())))
print("De Beule-Van de Voorde lower bound (some weight-1 point):", 2 ** (r - 1) + 1)
small.sort(key=lambda t: t[0])
cand = [t for t in small if t[0] <= small[0][0] + 2][:60]
best = None
tested = 0
for (n1, a, b, D1), (n2, a2, b2, D2) in itertools.combinations_with_replacement(cand, 2):
    for delta in range(q):
        D2s = {(m + delta) % q if False else int(F.ADD[m, delta]) for m in D2}
        common = D1 & D2s
        if len(common) > 5:
            continue
        f = fvals(a, b)
        g = fvals(a2, b2, delta)
        if np.any(f[1:] == g[1:]):
            pass
        aff = list(zip(x.tolist(), f.tolist())) + list(zip(x.tolist(), g.tolist()))
        inf = sorted(common)
        s = summary(F, aff, inf, vertical_inf=(len(inf) == 0))
        tested += 1
        if s["min"] >= 1 and (best is None or s["max"] < best[0]):
            best = (s["max"], (a, b), (a2, b2, delta), s)
print("pairs tested:", tested, " best blocking cap found:", best[0] if best else None, best)
