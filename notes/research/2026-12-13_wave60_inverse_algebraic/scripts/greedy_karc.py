#!/usr/bin/env python3
"""Question A (upper-side Segre question): how large are K-arcs (all loads <= K) produced by a random greedy process
in PG(2,p), and are they algebraic?  Heuristic prediction for the greedy process: |A| ~ c_K p^{1-1/K} (polylog).
For each (p, K): sizes over 3 random orders, the ratio |A|/p and |A|/p^{1-1/K}; for the first arc also D0 against
the generic value (interpolation-generic arcs are far from low-degree curves).
Usage: python3 greedy_karc.py"""
import sys, os, random, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ff import Plane
from linalg import D0
from interp_census import d0gen

def incidence(p):
    pts = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
    N = len(pts); A = np.array(pts, dtype=np.int64)
    def index(V):   # V: (m,3) nonzero vectors -> point indices (same normalisation as ff.Plane)
        V = V % p; out = np.empty(len(V), dtype=np.int64)
        z = V[:, 2] != 0; inv = np.array([0] + [pow(a, p - 2, p) for a in range(1, p)])
        W = V[z] * inv[V[z, 2]][:, None] % p; out[z] = W[:, 0] * p + W[:, 1]
        y = (~z) & (V[:, 1] != 0); W = V[y] * inv[V[y, 1]][:, None] % p; out[y] = p * p + W[:, 0]
        x = (~z) & (V[:, 1] == 0); out[x] = p * p + p
        return out
    lines_through = np.empty((N, p + 1), dtype=np.int64)
    for i, P in enumerate(pts):
        # a line not through P: z = 0 if P affine, else x = 0 or y = 0
        if P[2]: Q = A[p * p:]
        elif P[0]: Q = A[[y for y in range(p)] + [p * p]]          # the line x = 0: (0,y,1) and (0,1,0)
        else: Q = A[[x * p for x in range(p)] + [N - 1]]          # the line y = 0: (x,0,1) and (1,0,0)
        Pv = np.array(P); C = np.cross(np.broadcast_to(Pv, Q.shape), Q) % p
        lines_through[i] = index(C)
    return pts, lines_through

def greedy(p, K, lt, rng):
    N = lt.shape[0]; load = np.zeros(N, dtype=np.int64); A = []
    for i in rng.sample(range(N), N):
        L = lt[i]
        if load[L].max() < K: load[L] += 1; A.append(i)
    return A, load

if __name__ == '__main__':
    rng = random.Random(3)
    for p in [31, 61, 101, 151, 199]:
        pts, lt = incidence(p)
        assert all(len(set(r)) == p + 1 for r in lt)
        P = Plane(p) if p <= 101 else None
        for K in [2, 3, 4, 6]:
            sizes = []
            for trial in range(3):
                A, load = greedy(p, K, lt, rng); sizes.append(len(A))
                if trial == 0:
                    Afirst = A; maxload = int(load.max())
            msg = ''
            if P is not None and len(Afirst) <= 420:
                d = D0(P.F, P.P[np.asarray(sorted(Afirst))]); msg = 'D0=%d gen=%d' % (d, d0gen(len(Afirst)))
            print('p=%-4d K=%d sizes=%s |A|/p=%.2f |A|/p^(1-1/K)=%.2f maxload=%d %s' % (
                p, K, sizes, np.mean(sizes) / p, np.mean(sizes) / p ** (1 - 1 / K), maxload, msg), flush=True)
