#!/usr/bin/env python3
"""Cap-C point sets (every line <= C points) with few uncovered lines, by randomised greedy + perturbation.
Used only to produce NON-blocking cap-C sets (C below the known c(q)) as inputs to the container
experiment; the minima found are upper bounds and carry no weight as evidence (see W28-p4, W29)."""
import random
import numpy as np


def greedy_fill(P, C, S, rng):
    """extend S greedily: add points that cover most uncovered lines, keeping cap C; random tie-break"""
    inc = P.inc.astype(np.int64)
    S = set(S)
    while True:
        v = np.zeros(P.N, dtype=np.int64); v[list(S)] = 1
        ld = inc @ v
        full = (ld >= C).astype(np.int64)
        blocked_pt = (inc.T @ full) > 0           # point on a full line -> cannot add
        unc = (ld == 0).astype(np.int64)
        gain = inc.T @ unc
        gain[list(S)] = -1
        gain[blocked_pt] = -1
        m = gain.max()
        if m < 0:
            return S
        if m == 0:
            # maximal w.r.t. covering; stop (adding useless points only hurts flexibility)
            return S
        cand = np.flatnonzero(gain == m)
        S.add(int(rng.choice(cand)))


def uncovered(P, S):
    return int((P.loads(S) == 0).sum())


def search(P, C, iters=300, seed=1):
    rng = np.random.default_rng(seed)
    best, bS = 10 ** 9, None
    S = greedy_fill(P, C, set(), rng)
    cur = uncovered(P, S)
    for it in range(iters):
        T = set(S)
        k = int(rng.integers(1, max(2, P.q // 3)))
        for x in rng.choice(sorted(T), size=min(k, len(T)), replace=False):
            T.discard(int(x))
        T = greedy_fill(P, C, T, rng)
        u = uncovered(P, T)
        if u <= cur or rng.random() < 0.05:
            S, cur = T, u
        if u < best:
            best, bS = u, set(T)
    return best, bS


def random_maximal(P, C, seed=1):
    """uniformly random order maximal cap-C set (adds any addable point, not covering-greedy)"""
    rng = random.Random(seed)
    order = list(range(P.N)); rng.shuffle(order)
    ld = np.zeros(P.N, dtype=np.int64)
    S = set()
    for v in order:
        Ls = P.pts_on[v]
        if all(ld[j] < C for j in Ls):
            S.add(v)
            for j in Ls:
                ld[j] += 1
    return S
