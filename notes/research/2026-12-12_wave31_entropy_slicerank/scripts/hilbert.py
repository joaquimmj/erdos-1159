"""Hilbert function h_S(d) = rank over F_q of degree-d homogeneous monomials evaluated on S
(memo section 4.3).  Deficit = min(s, C(d+2,2)) - h_S(d).  Random subsets as control."""
import random, math
from sets import load, plane, NAMES
from linalg import rank_gf

def monos(d):
    return [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]

def hilb(P, S, d):
    F = P.F
    rows = []
    for i in S:
        x = P.pts[i]
        rows.append([F.mul[F.mul[F.pw(x[0], a)][F.pw(x[1], b)]][F.pw(x[2], c)] for (a, b, c) in monos(d)])
    return rank_gf(rows, F)

rng = random.Random(3)
for name in NAMES:
    q, S, lo, C = load(name); P = plane(q); s = len(S)
    dmax = 1
    while math.comb(dmax + 2, 2) < s + 1:
        dmax += 1
    dmax = min(dmax + 2, q - 1)
    out = []
    for d in range(1, dmax + 1):
        g = min(s, math.comb(d + 2, 2))
        out.append(g - hilb(P, S, d))
    R = rng.sample(range(P.N), s)
    outr = [min(s, math.comb(d + 2, 2)) - hilb(P, R, d) for d in range(1, dmax + 1)]
    print(f'{name:12s} q={q:3d} s={s:4d} deficits d=1..{dmax}: {out}   random: {outr}', flush=True)
