#!/usr/bin/env python3
"""Exact optimum of the parabola-pencil family for small q (exhaustive over A' with 0 in A', by translation).
cap(A') = max(K+1, max_beta L(beta)), valid iff min_beta L(beta) >= 1  (memo Prop. 2.1).
usage: exact_pencil.py q Kmax"""
import sys, itertools
import numpy as np
from gf import GF
q, Kmax = int(sys.argv[1]), int(sys.argv[2])
F = GF(q); M = (1 + F.chi[F.sub]).astype(np.int16)
best = None
for K in range(1, Kmax + 1):
    bK = None; nblock = 0
    it = itertools.combinations(range(1, q), K - 1)
    while True:
        chunk = list(itertools.islice(it, 200000))
        if not chunk and K > 1: break
        idx = np.array(chunk, dtype=np.int64).reshape(len(chunk), K - 1) if K > 1 else np.zeros((1, 0), dtype=np.int64)
        L = M[:, 0][None, :].astype(np.int32) + M[:, idx].sum(axis=2).T if K > 1 else M[:, 0][None, :].astype(np.int32)
        ok = L.min(axis=1) >= 1
        nblock += int(ok.sum())
        if ok.any():
            c = int(np.maximum(L[ok].max(axis=1), K + 1).min())
            bK = c if bK is None else min(bK, c)
        if K == 1: break
    print("q %d K %d: blocking A' (with 0) %d, best cap %s" % (q, K, nblock, bK), flush=True)
    if bK is not None: best = bK if best is None else min(best, bK)
print("q %d exact pencil optimum over K <= %d: %s" % (q, Kmax, best))
