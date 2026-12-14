"""Control experiment for the ternary family: S = < sum eps_i u_i >, eps in {-1,0,1}^r, u_i random in F_q^3.
For q = 3^m this is an F_3-linear set (blocking as soon as r >= m+1, by a dimension count); for prime q
(and for q = 25, where {-1,0,1} is not a subfield) it is not a subspace.  Prints cap, #uncovered lines,
and the load histogram, best of `trials` random choices of the u_i (ranked by (uncovered, cap)).
usage: python3 tern_control.py
"""
import random, itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polar_check import GF

def run(q, r, trials, rng):
    F = GF(q); A, M = F.add, F.mul
    def norm(v):
        for i in (2, 0, 1):
            if v[i]:
                t = F.inv[v[i]]; return tuple(M[x][t] for x in v)
    lines = sorted(set(norm((x, y, z)) for x in range(q) for y in range(q) for z in range(q) if (x, y, z) != (0, 0, 0)))
    neg1 = F.neg[1]
    best = None
    for _ in range(trials):
        us = [tuple(rng.randrange(q) for _ in range(3)) for _ in range(r)]
        vecs = {(0, 0, 0)}
        for u in us:
            nu = set()
            for v in vecs:
                for e in (0, 1, neg1):
                    nu.add(tuple(A[v[i]][M[e][u[i]]] for i in range(3)))
            vecs = nu
        S = set(norm(v) for v in vecs if v != (0, 0, 0))
        loads = [sum(1 for P in S if A[A[M[l[0]][P[0]]][M[l[1]][P[1]]]][M[l[2]][P[2]]] == 0) for l in lines]
        unc = loads.count(0); cap = max(loads)
        key = (unc, cap)
        if best is None or key < best[0]:
            hist = [loads.count(t) for t in range(cap + 1)]
            best = (key, len(S), hist)
    (unc, cap), s, hist = best
    nz = {t: h for t, h in enumerate(hist) if h}
    return 'q=%d r=%d |S|=%d (=%.2fq) uncovered=%d cap=%d loads=%s' % (q, r, s, s / q, unc, cap, nz)

if __name__ == '__main__':
    rng = random.Random(11)
    for q, rs in [(9, [3, 4]), (11, [3, 4]), (25, [4, 5]), (27, [4, 5]), (29, [4, 5]), (31, [4, 5]), (81, [5]), (83, [5])]:
        for r in rs:
            print(run(q, r, 6 if q < 50 else 2, rng)); sys.stdout.flush()
