#!/usr/bin/env python3
"""Parabola-pencil sets with A' an F_3-subspace of GF(3^r) (q = 9, 27): cap and blocking.
usage: subspace_pencil.py q"""
import sys, itertools
import numpy as np
from gf import GF
q = int(sys.argv[1]); F = GF(q)
M = 1 + F.chi[F.sub]
def span(gens):
    S = {0}
    for g in gens:
        S = {int(F.add[s, F.mul[c, g]]) for s in S for c in range(3)}
    return S
seen = set(); res = {}
for k in (1, 2):
    for gens in itertools.combinations(range(1, q), k):
        V = frozenset(span(gens))
        if len(V) != 3 ** k or V in seen: continue
        seen.add(V)
        L = M[:, sorted(V)].sum(axis=1)
        key = (len(V), int(L.min()), max(int(L.max()), len(V) + 1))
        res[key] = res.get(key, 0) + 1
print("q", q, "(|A'|, min load, cap) : number of F_3-subspaces", res)
