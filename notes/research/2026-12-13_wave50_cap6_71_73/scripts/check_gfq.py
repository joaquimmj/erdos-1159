#!/usr/bin/env python3
"""Line-load check for witness files over GF(q), q in {9, 27} (coordinates = gfplane integer encoding of field
elements).  Enumerates all q^2+q+1 lines via gfplane.line_points; shares the field tables with the search code, so it is
a consistency check, not an independent certificate.  usage: check_gfq.py file q C"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gfplane
from collections import Counter
fn, q, C = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
F = gfplane.GF(q); pts, idx = gfplane.plane(F)
S = {idx[F.norm(list(map(int, l.split())))] for l in open(fn) if l.strip() and not l.startswith('#')}
h = Counter(sum(1 for i in gfplane.line_points(F, L, idx) if i in S) for L in pts)
print(f'q={q} |S|={len(S)} hist={dict(sorted(h.items()))}', 'OK' if min(h) >= 1 and max(h) <= C else 'FAIL')
