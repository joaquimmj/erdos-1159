#!/usr/bin/env python3
"""Parabola-pencil sets  S(A) = {(x, x^2 + a) : x in F_q, a in A} u {(0:1:0)}  in PG(2,q), q odd.

Reduction (memo Prop. 2.1): with A' = 4A and L(beta) = sum_{a in A'} (1 + chi(beta - a)),
   loads:  vertical lines K+1, line at infinity 1, line y = mx + b has load L(m^2 + 4b).
So S(A) is a (1..C)-set iff  K+1 <= C  and  1 <= L(beta) <= C for all beta in F_q.

usage: pencil.py check q K seed          brute-force check of the reduction on PG(2,q)
       pencil.py search q C0 secs seed    ascending min-conflicts search (1-D problem), secs per C
"""
import sys, time, random
import numpy as np
from gf import GF


def loads_1d(F, Ap):
    M = 1 + F.chi[F.sub]          # M[beta, a] = 1 + chi(beta - a)
    return M[:, sorted(Ap)].sum(axis=1)


def brute(F, A):
    q = F.q
    pts, lines = F.lines_incidence()
    idx = {P: i for i, P in enumerate(pts)}
    S = set()
    for x in range(q):
        x2 = int(F.mul[x, x])
        for a in A:
            S.add(idx[(x, int(F.add[x2, a]), 1)])
    S.add(idx[(0, 1, 0)])
    ld = [sum(1 for i in L if i in S) for L in lines]
    return min(ld), max(ld)


def check(q, K, seed):
    F = GF(q)
    rng = random.Random(seed)
    A = rng.sample(range(q), K)
    four = int(F.add[F.add[1, 1], F.add[1, 1]])
    Ap = [int(F.mul[four, a]) for a in A]
    L = loads_1d(F, Ap)
    pred = (min(int(L.min()), K + 1, 1), max(int(L.max()), K + 1, 1))
    print("q", q, "K", K, "brute (min,max)", brute(F, A), "formula", pred)


def search(q, C0, secs, seed):
    """Ascending search: for C = C0, C0+1, ... spend `secs` seconds of min-conflicts on the 1-D problem;
    report the first C for which a valid A' is found (an upper bound for the pencil family)."""
    F = GF(q)
    M = (1 + F.chi[F.sub]).astype(np.int64)
    rng = np.random.default_rng(seed)
    t0 = time.time()
    cost = lambda L, C: int((L == 0).sum()) + int(np.maximum(L - C, 0).sum())
    for C in range(C0, 40):
        tC = time.time()
        while time.time() - tC < secs:
            K = int(rng.integers(max(2, C // 3), min(C, q + 1)))     # K <= C-1 (vertical lines)
            A = set(rng.choice(q, K, replace=False).tolist())
            L = M[:, sorted(A)].sum(axis=1)
            c = cost(L, C)
            it = 0
            while c > 0 and it < 3000 and time.time() - tC < secs:
                it += 1
                bestm, bestc = None, None
                Al = list(A)
                for _ in range(60):
                    u = Al[int(rng.integers(len(Al)))]
                    v = int(rng.integers(q))
                    if v in A:
                        continue
                    L2 = L - M[:, u] + M[:, v]
                    c2 = cost(L2, C)
                    if bestc is None or c2 < bestc:
                        bestc, bestm = c2, (u, v, L2)
                if bestm is None:
                    continue
                if bestc <= c or rng.random() < 0.05:
                    u, v, L = bestm
                    A.remove(u); A.add(v); c = bestc
            if c == 0:
                print("q", q, "first C found", C, "actual cap", max(len(A) + 1, int(L.max())), "K", len(A), "A'", sorted(A),
                      "time %.1f" % (time.time() - t0), flush=True)
                return C, sorted(A)
        print("q", q, "C", C, "not found in %.0f s" % secs, flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "check":
        check(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    else:
        search(int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]))
