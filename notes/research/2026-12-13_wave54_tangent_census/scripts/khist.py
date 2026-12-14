"""Candidate counts m_K = #{t in M : 1 <= k_t <= K} (K = 1..8) on the same minimal subsets M as census_ilp.py
(same pruning seed), plus mean k and n_1/p.  Output ../out/khist.tsv.  Usage: python3 khist.py"""
import os

import numpy as np

from pgs import *
from census_ilp import incid, prune

seen = set()
with open(os.path.join(HERE, '..', 'out', 'khist.tsv'), 'w') as fo:
    fo.write('#p\tC\ts\thash\tfamily\tM_s\tM_mean\t' + '\t'.join('m%d' % K for K in range(1, 9)) + '\n')
    for l in open(os.path.join(HERE, '..', 'out', 'inventory_all.txt')):
        p, C, s, h, fam, rel = l.split()
        if h in seen:
            continue
        seen.add(h)
        p = int(p)
        pl = Plane(p)
        T = read_set(os.path.join(REPO, rel), p)
        M = prune(pl, T, 5454)
        _, _, _, k = incid(pl, M)
        fo.write('\t'.join(map(str, [p, C, s, h, fam, len(M), '%.2f' % k.mean()] +
                                [int(np.sum(k <= K)) for K in range(1, 9)])) + '\n')
