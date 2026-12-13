#!/usr/bin/env python3
"""Where the curve-S1 step fails at q = 3^r.  Gamma = {y z^2 = x^3} u {y z^2 = -x^3}.
Count lines of PG(2,q) skew to Gamma(F_q), compare with the Chebotarev prediction q^2/9 (S_3 x S_3 monodromy,
derangement density (1/3)^2) that the proof of AGY Thm 3.1 uses for char > 3, and with the bound
q^2/prod d_i = q^2/9.  Also the max load of Gamma(F_q)."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ff import Plane
for q in [9, 27, 25, 49, 29, 31, 37, 41, 43, 47, 53, 59, 61, 101]:
    P = Plane(q); F = P.F; S = set()
    for x in range(q):
        c = int(F.pw[x, 3]); S.add(P.idx[(x, c, 1)]); S.add(P.idx[(x, int(F.neg[c]), 1)])
    S.add(P.idx[(0, 1, 0)])
    L = P.loads(sorted(S)); skew = int(np.count_nonzero(L == 0))
    print('q=%-4d char=%d |Gamma(F_q)|=%d  skew lines=%-5d  skew/q^2=%.4f  (prediction 1/9=%.4f for char>3)  max load=%d'
          % (q, F.p, len(S), skew, skew / q ** 2, 1 / 9, L.max()), flush=True)
