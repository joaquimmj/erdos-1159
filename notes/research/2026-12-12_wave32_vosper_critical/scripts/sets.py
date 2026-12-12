"""Test sets: local-search (1..C)-sets, q=9/27 subfield and two-graph constructions, repo witnesses."""
import os
import numpy as np
from plane import make_plane


def anneal(Pl, C, size, seed, iters=200000):
    """Local search for a set meeting every line in 1..C points (penalty = zero lines + overflow)."""
    rng = np.random.default_rng(seed)
    n = Pl.n
    inS = np.zeros(n, dtype=bool)
    inS[rng.choice(n, size, replace=False)] = True
    L = Pl.inc[inS].sum(0).astype(int)
    lines_of = [np.where(Pl.inc[i])[0] for i in range(n)]
    def pen(x): return (x == 0) + np.maximum(x - C, 0)
    cost = int(pen(L).sum())
    T = 1.0
    for it in range(iters):
        if cost == 0:
            return np.where(inS)[0]
        a = int(rng.choice(np.where(inS)[0])); b = int(rng.choice(np.where(~inS)[0]))
        la, lb = lines_of[a], lines_of[b]
        L2 = L.copy(); L2[la] -= 1; L2[lb] += 1
        touched = np.union1d(la, lb)
        d = int(pen(L2[touched]).sum() - pen(L[touched]).sum())
        if d <= 0 or rng.random() < np.exp(-d / T):
            inS[a], inS[b] = False, True; L = L2; cost += d
        T = max(0.05, T * 0.99997)
    return None


def baer(Pl):
    F = Pl.F
    sub = [a for a in range(F.q) if F.pw(a, 3) == a]
    import itertools
    return sorted({Pl.idx[Pl.normalise(v)] for v in itertools.product(sub, repeat=3) if any(v)})


def hermitian(Pl):
    F = Pl.F
    e = int(round(F.q ** 0.5)) + 1
    return [i for i, (a, b, c) in enumerate(Pl.pts)
            if F.add[F.add[F.pw(a, e), F.pw(b, e)], F.pw(c, e)] == 0]


def two_graph(Pl):
    F = Pl.F
    S = set()
    for x in range(F.q):
        y = F.pw(x, 3)
        S.add(Pl.idx[(1, x, y)] if False else Pl.idx[Pl.normalise((x, y, 1))])
        S.add(Pl.idx[Pl.normalise((x, int(F.neg[y]), 1))])
    S = sorted(S)
    ld = Pl.loads(S)
    Z = np.where(ld == 0)[0]
    if len(Z):
        common = np.where(Pl.inc[:, Z].all(axis=1))[0]
        S = sorted(set(S) | {int(common[0])})
    return S


def repo_witness(Pl, path):
    S = []
    for line in open(path):
        v = tuple(int(t) % Pl.F.q for t in line.split())
        if len(v) == 3 and any(v):
            S.append(Pl.idx[Pl.normalise(v)])
    return sorted(set(S))
