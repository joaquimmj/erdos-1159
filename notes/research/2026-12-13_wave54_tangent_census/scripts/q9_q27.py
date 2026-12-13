"""Characteristic-3 calibration of the tangent census and of the exact K-free ILP (q = 9, 27).
Sets: (a) the two-graph {(x,x^3)} u {(x,nu x^3)} u {(0:1:0)}, nu a non-square (cap 4);
      (b) (1..C)-sets found by CP-SAT with a random linear objective (q = 9: C = 4, several sizes;
          q = 27: C = 5 and 6), then pruned to a minimal subset (fixed seed).
For each minimal set: k_t statistics and maximum K-free sets (K = 3..8), as in census_ilp.py.
Usage: python3 q9_q27.py > ../out/q9_q27.txt"""
import random
import sys

import numpy as np
from ortools.sat.python import cp_model

from gfq import GF, PlaneQ
from census_ilp import secant_groups, max_free, pct, KS

rng = random.Random(927)


def incid(P, X):
    ln = np.concatenate([P.lines_through(s) for s in X])
    pt = np.repeat(np.arange(len(X)), P.q + 1)
    L = np.bincount(ln, minlength=P.N)
    k = np.bincount(pt, weights=(L[ln] == 1), minlength=len(X)).astype(int)
    return ln, pt, L, k


def prune(P, X, seed):
    r = random.Random(seed)
    L = P.loads(X).astype(np.int64)
    order = list(X)
    r.shuffle(order)
    keep = set(X)
    for t in order:
        ls = P.lines_through(t)
        if L[ls].min() >= 2:
            L[ls] -= 1
            keep.discard(t)
    return sorted(keep)


def twograph(F, P):
    q, m = F.q, F.mul
    sq = set(int(m[x, x]) for x in range(1, q))
    nu = next(x for x in range(1, q) if x not in sq)
    S = set()
    for x in range(q):
        c = int(m[m[x, x], x])
        S.add(P.norm((1, x, c)))
        S.add(P.norm((1, x, int(m[nu, c]))))
    S.add((0, 1, 0))
    return sorted(S)


def cpsat_set(P, C, tl, seed, size=None):
    pts = P.points()
    mdl = cp_model.CpModel()
    x = [mdl.NewBoolVar('x%d' % i) for i in range(P.N)]
    on = [[] for _ in range(P.N)]
    for i, pt in enumerate(pts):
        for l in P.lines_through(pt):
            on[int(l)].append(i)
    for l in range(P.N):
        e = sum(x[i] for i in on[l])
        mdl.Add(e >= 1)
        mdl.Add(e <= C)
    if size is not None:
        mdl.Add(sum(x) == size)
    r = random.Random(seed)
    mdl.Minimize(sum(r.randrange(1, 4) * v for v in x))
    s = cp_model.CpSolver()
    s.parameters.num_workers = 1
    s.parameters.max_time_in_seconds = tl
    s.parameters.random_seed = seed
    st = s.Solve(mdl)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None
    return [pts[i] for i in range(P.N) if s.Value(x[i])]


def report(P, name, X):
    M = prune(P, X, 5454)
    ln, pt, L, k = incid(P, M)
    g = secant_groups(ln, pt, L)
    fr = []
    for K in KS:
        v, b, st, nc = max_free(g, k, K)
        fr.append(str(v) if v == b else '%d..%d' % (v, b))
    print('q=%d %-14s |S|=%d |M|=%d C=%d  k: min %d p10 %d med %d mean %.2f max %d | maxfree K=3..8: %s'
          % (P.q, name, len(X), len(M), L.max(), k.min(), pct(k, 10), int(np.median(k)), k.mean(), k.max(),
             ' '.join(fr)))
    sys.stdout.flush()


# q = 9: one (1..4)-set of each size of the known spectrum {13, 18..23, 28} (W47); then C = 5.
F = GF(3, 2)
P = PlaneQ(F)
report(P, 'two-graph', twograph(F, P))
for C, sizes in [(4, [13, 18, 19, 20, 21, 22, 23, 28]), (5, [16, 18, 20, 22, 24, 26])]:
    for sz in sizes:
        X = cpsat_set(P, C, 30, 7 * sz + C, size=sz)
        if X is None:
            print('q=9 C=%d size %d: none within 30s' % (C, sz))
            continue
        report(P, 'C=%d s=%d' % (C, sz), X)
# q = 27: the two-graph and CP-SAT (1..6)-sets (C = 5 not found within 60 s by this model).
F = GF(3, 3)
P = PlaneQ(F)
report(P, 'two-graph', twograph(F, P))
for j in range(4):
    X = cpsat_set(P, 6, 60, 600 + j)
    if X is None:
        print('q=27 C=6 seed %d: none within 60s' % j)
        continue
    report(P, 'C=6 #%d' % j, X)
