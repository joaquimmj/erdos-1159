#!/usr/bin/env python3
"""Second, independent search for the n = 5 case with a general H (cross-check of h5.c).
For each T = {0,1,m3,m4,m5}: all (e2, e3) with deg e2 <= 2, deg e3 <= 3 (coefficient vectors, numpy) such that
X^3 + e2(m) X - e3(m) has 3 distinct roots in GF(13) at every m in T; reduce by scalars alpha (root sets times
alpha); tomography by CNF (pysat seqcounter) + CaDiCaL; all solutions enumerated (blocking clauses).
usage: h5py.py m3lo m3hi  -> lines 'CAND T=.. canon=..' summary, 'SATI ..' and 'SOL ..' """
import sys, itertools, numpy as np
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Cadical153
p = 13
roots = {}
for a in range(p):
    for b in range(p):
        r = tuple(x for x in range(p) if (x**3 + a*x - b) % p == 0)
        roots[(a, b)] = r
good = np.zeros((p, p), dtype=bool)
for (a, b), r in roots.items(): good[a, b] = len(r) == 3
def tomo(T, R):
    var = lambda a, b: a * p + b + 1
    pool = IDPool(start_from=p * p + 1); cl = []
    for m, rs in zip(T, R):
        for c in range(p):
            L = [var(a, (m * a + c) % p) for a in range(p)]
            cl.extend(CardEnc.equals(L, bound=4 if c in rs else 1, vpool=pool, encoding=EncType.seqcounter).clauses)
    s = Cadical153(bootstrap_with=cl); sols = []
    while s.solve():
        A = [x - 1 for x in s.get_model()[:p * p] if x > 0]; sols.append(A)
        s.add_clause([-(x + 1) for x in A])
        if len(sols) > 2000: break
    return sols
lo, hi = int(sys.argv[1]), int(sys.argv[2])
E2 = np.array(list(itertools.product(range(p), repeat=3)))      # c0, c1, c2
E3 = np.array(list(itertools.product(range(p), repeat=4)))
tot = 0
for m3 in range(lo, hi + 1):
    for m4, m5 in itertools.combinations(range(m3 + 1, p), 2):
        T = [0, 1, m3, m4, m5]
        pw2 = np.array([[pow(m, k, p) for m in T] for k in range(3)]); pw3 = np.array([[pow(m, k, p) for m in T] for k in range(4)])
        V2 = E2 @ pw2 % p; V3 = E3 @ pw3 % p          # values at the 5 slopes
        canon = set()
        for i in range(len(E2)):
            ok = np.ones(len(E3), dtype=bool)
            for j in range(5): ok &= good[V2[i, j], V3[:, j]]
            for k in np.nonzero(ok)[0]:
                R = [roots[(int(V2[i, j]), int(V3[k, j]))] for j in range(5)]
                canon.add(min(tuple(tuple(sorted(al * x % p for x in r)) for r in R) for al in range(1, p)))
        nsat = 0
        for R in sorted(canon):
            sols = tomo(T, R)
            if sols:
                nsat += 1; print('SATI', T, R, len(sols))
                for A in sols: print('SOL T=' + ','.join(map(str, T)), 'R=', ';'.join(f'{a // p},{a % p}' for a in A) if False else '', ';'.join(f'{a // p},{a % p}' for a in A))
        print('CAND', T, len(canon), 'orbits', nsat, 'with solutions', flush=True)
