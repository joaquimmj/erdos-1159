"""Tangent-degree census and exact maximum K-free sets (K = 3..8) on every distinct stored prime witness.
For X in {T (stored set), M (minimal subset, pruning in one fixed random order)}:
  k_t = number of tangent (load-1) lines through t in X;
  stats: min, 10th percentile ('lower'), median, mean, max of k over X; same over essential points of T;
  I is K-free in X if every t in I has 1 <= k_t <= K and no line L with |L n X| >= 2 has L n X inside I
  (wave 52, Prop F / F_K).  Maximum K-free set: 0/1 program
      max sum x_t  s.t.  x_t = 0 unless 1 <= k_t <= K;  sum_{t in L n X} x_t <= |L n X| - 1  for every
      line L with |L n X| >= 2 and L n X inside the candidate set,
  solved exactly by CP-SAT (1 worker); status recorded (O = optimal, F = feasible only within the time limit TL seconds,
  then the entry is 'lower..upper'; T = trivial, no constraint).
Output: ../out/census_ilp.tsv (one row per distinct set).  Usage: python3 census_ilp.py [maxp]"""
import os
import random
import sys
import time

import numpy as np
from ortools.sat.python import cp_model

from pgs import *

KS = [3, 4, 5, 6, 7, 8]
TL = float(os.environ.get('TL', '8'))


def incid(pl, X):
    p = pl.p
    ln = np.concatenate([pl.lines_through(s) for s in X])
    pt = np.repeat(np.arange(len(X)), p + 1)
    L = np.bincount(ln, minlength=pl.N)
    k = np.bincount(pt, weights=(L[ln] == 1), minlength=len(X)).astype(int)
    return ln, pt, L, k


def prune(pl, X, seed):
    rng = random.Random(seed)
    L = pl.loads(X).astype(np.int64)
    order = list(X)
    rng.shuffle(order)
    keep = set(X)
    for t in order:
        ls = pl.lines_through(t)
        if L[ls].min() >= 2:
            L[ls] -= 1
            keep.discard(t)
    return sorted(keep)


def secant_groups(ln, pt, L):
    m = L[ln] >= 2
    ln2, pt2 = ln[m], pt[m]
    o = np.argsort(ln2, kind='stable')
    ln2, pt2 = ln2[o], pt2[o]
    cut = np.flatnonzero(np.diff(ln2)) + 1
    return np.split(pt2, cut)


def max_free(groups, k, K):
    cand = (k >= 1) & (k <= K)
    nc = int(cand.sum())
    if nc == 0:
        return 0, 0, 'TRIVIAL', 0
    cons = [g for g in groups if cand[g].all()]
    if not cons:
        return nc, nc, 'TRIVIAL', 0
    mdl = cp_model.CpModel()
    x = {int(i): mdl.NewBoolVar('x%d' % i) for i in np.flatnonzero(cand)}
    for g in cons:
        mdl.Add(sum(x[int(i)] for i in g) <= len(g) - 1)
    mdl.Maximize(sum(x.values()))
    s = cp_model.CpSolver()
    s.parameters.num_workers = 1
    s.parameters.max_time_in_seconds = TL
    st = s.Solve(mdl)
    name = s.StatusName(st)
    return int(round(s.ObjectiveValue())), int(round(s.BestObjectiveBound())), name, len(cons)


def pct(a, q):
    return int(np.percentile(a, q, method='lower'))


def main():
    maxp = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 9
    seen = set()
    rows = [l.split() for l in open(os.path.join(HERE, '..', 'out', 'inventory_all.txt'))]
    outp = os.path.join(HERE, '..', 'out', 'census_ilp.tsv')
    done = set()
    if os.path.exists(outp):
        done = set(l.split('\t')[3] for l in open(outp) if not l.startswith('#'))
    fo = open(outp, 'a')
    if not done:
        hdr = ['p', 'C', 's', 'hash', 'family', 'f2',
               'T_min', 'T_p10', 'T_med', 'T_mean', 'T_max', 'T_ness', 'Te_min', 'Te_p10', 'Te_med',
               'M_s', 'M_C', 'M_min', 'M_p10', 'M_med', 'M_mean', 'M_max']
        hdr += ['T_free%d' % K for K in KS] + ['M_free%d' % K for K in KS] + ['status', 'secs', 'path']
        fo.write('#' + '\t'.join(hdr) + '\n')
    for p, C, s, h, fam, rel in rows:
        p = int(p)
        if p > maxp or h in seen or h in done:
            seen.add(h)
            continue
        seen.add(h)
        t0 = time.time()
        pl = Plane(p)
        T = read_set(os.path.join(REPO, rel), p)
        ln, pt, L, k = incid(pl, T)
        f2 = np.sum(L == 2) / (len(T) * (len(T) - 1) / 2)
        ke = k[k >= 1]
        M = prune(pl, T, 5454)
        lnM, ptM, LM, kM = incid(pl, M)
        assert LM.min() >= 1 and kM.min() >= 1
        gT = secant_groups(ln, pt, L)
        gM = secant_groups(lnM, ptM, LM)
        fr, sts = [], []
        cache = {}
        same = (len(M) == len(T))
        for (g, kk, tag) in [(gT, k, 'T'), (gM, kM, 'T' if same else 'M')]:
            for K in KS:
                key = (tag, tuple(np.flatnonzero((kk >= 1) & (kk <= K))))
                if key not in cache:
                    cache[key] = max_free(g, kk, K)
                v, b, st, nc = cache[key]
                fr.append(v if v == b else '%d..%d' % (v, b))
                sts.append(st[0])
        row = [p, C, s, h, fam, '%.4f' % f2,
               k.min(), pct(k, 10), int(np.median(k)), '%.2f' % k.mean(), k.max(), len(ke),
               ke.min() if len(ke) else -1, pct(ke, 10) if len(ke) else -1, int(np.median(ke)) if len(ke) else -1,
               len(M), int(LM.max()), kM.min(), pct(kM, 10), int(np.median(kM)), '%.2f' % kM.mean(), kM.max()]
        row += fr + [''.join(sts), '%.1f' % (time.time() - t0), rel]
        fo.write('\t'.join(str(x) for x in row) + '\n')
        fo.flush()
        print(p, s, fam, 'done %.1fs' % (time.time() - t0), file=sys.stderr)


if __name__ == '__main__':
    main()
