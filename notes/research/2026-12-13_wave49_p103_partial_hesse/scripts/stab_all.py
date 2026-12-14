"""Stabiliser order of every sweep witness (p = 41..139) and, for those containing H9, the Hesse-member pattern."""
import os, glob, numpy as np
from collections import Counter
from pg import *
from stabiliser import stabiliser, element_order
d = os.path.join(REPO, 'notes/research/2026-12-11_sweep_p41_151/witnesses')
for f in sorted(glob.glob(os.path.join(d, 'p*_K*.txt')), key=lambda s: int(os.path.basename(s)[1:].split('_')[0])):
    p = int(os.path.basename(f)[1:].split('_')[0]); S = read_set(f)
    G, P, L = stabiliser(S, p, verbose=False)
    oc = sorted(Counter(element_order(M, p) for M in G).items())
    t = hesse_param(norm(S, p), p); c = Counter(t[t >= 0].tolist())
    print('%-14s p=%3d |S|=%3d |Stab|=%4d orders=%s  max per Hesse member (xyz!=0)=%s' % (
        os.path.basename(f), p, len(S), len(G), oc, sorted(c.values(), reverse=True)[:4]), flush=True)
