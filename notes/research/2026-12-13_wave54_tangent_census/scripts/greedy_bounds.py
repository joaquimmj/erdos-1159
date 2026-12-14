"""Repair of time-limited free-set entries.  For every set whose CP-SAT status string (census_ilp.tsv)
contains F or U at K, compute on the same minimal subset M:
  lower bound = max(CP-SAT incumbent, running max over K' <= K, best of 30 randomised greedy K-free sets);
  upper bound = min(CP-SAT bound if status F, m_K, |M| - (p+1-K))      (Lemma FB of the memo).
Status U (no incumbent, no bound) is NOT read as 0.  Output ../out/free_bounds.tsv (M only), one row per set:
  p family |M| then for K=3..8 'lo..hi' or exact value.  Usage: python3 greedy_bounds.py"""
import os
import random

import numpy as np

from pgs import *
from census_ilp import incid, prune, secant_groups, KS

rng = random.Random(77)
rows, hdr = [], None
for l in open(os.path.join(HERE, '..', 'out', 'census_ilp.tsv')):
    f = l.rstrip('\n').split('\t')
    if l.startswith('#'):
        hdr = [h.lstrip('#') for h in f]
        continue
    rows.append(dict(zip(hdr, f)))


def greedy(groups_by_pt, L_of, k, K, n, tries=30):
    best = 0
    cand = [i for i in range(n) if 1 <= k[i] <= K]
    for _ in range(tries):
        order = sorted(cand, key=lambda i: (k[i], rng.random()))
        cnt = {}
        size = 0
        for i in order:
            if any(cnt.get(g, 0) == L_of[g] - 1 for g in groups_by_pt[i]):
                continue
            size += 1
            for g in groups_by_pt[i]:
                cnt[g] = cnt.get(g, 0) + 1
        best = max(best, size)
    return best


with open(os.path.join(HERE, '..', 'out', 'free_bounds.tsv'), 'w') as fo:
    fo.write('#p\tfamily\tM_s\t' + '\t'.join('M_free%d' % K for K in KS) + '\n')
    for d in rows:
        p = int(d['p'])
        st = d['status'][6:]  # M part
        vals = [d['M_free%d' % K] for K in KS]
        if 'F' not in st and 'U' not in st:
            fo.write('\t'.join([d['p'], d['family'], d['M_s']] + vals) + '\n')
            continue
        pl = Plane(p)
        T = read_set(os.path.join(REPO, d['path']), p)
        M = prune(pl, T, 5454)
        ln, pt, L, k = incid(pl, M)
        groups = secant_groups(ln, pt, L)
        gb = [[] for _ in M]
        Lof = []
        for gi, g in enumerate(groups):
            Lof.append(len(g))
            for i in g:
                gb[int(i)].append(gi)
        out, run = [], 0
        for j, K in enumerate(KS):
            v = vals[j]
            a = int(v.split('..')[0])
            b = int(v.split('..')[-1])
            mK = int(np.sum((k >= 1) & (k <= K)))
            ub = min(mK, max(0, len(M) - (p + 1 - K)))
            if st[j] == 'U':
                a, b = 0, ub
            elif st[j] == 'F':
                b = min(b, ub)
            gr = greedy(gb, Lof, k, K, len(M)) if mK else 0
            run = max(run, a, gr)
            b = max(b, run)
            out.append(str(run) if run == b else '%d..%d' % (run, b))
        fo.write('\t'.join([d['p'], d['family'], d['M_s']] + out) + '\n')
