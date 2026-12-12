#!/usr/bin/env python3
"""Independent re-check of the best sets (data/runs/*.set): recompute every line load from the point
coordinates (data/planes/pg<q>.txt.pts) by enumerating all lines as normalised dual triples and testing
incidence with the field arithmetic of gen_plane.gf (no use of the line files or of the C code).
Prints q, method, size, cost, load histogram. Paths are resolved relative to this file."""
import glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_plane import gf
def g(y): return (y % 3 != 1) + (y-1)*(y-4)//2
best = {}
for fn in sorted(glob.glob(os.path.join(HERE, '..', 'data', 'runs', '*.set'))):
    m = re.search(r'(v[ct])_q(\d+)', fn); meth, q = m.group(1), int(m.group(2))
    pts = [tuple(map(int, l.split())) for l in open(os.path.join(HERE, '..', 'data', 'planes', f'pg{q}.txt.pts')) if not l.startswith('#')]
    S = [pts[int(l)] for l in open(fn) if not l.startswith('#')]
    p, e, add, mul, mod = gf(q)
    hist = {}; cost = 0
    for L in pts:  # every line is a normalised triple, same normalisation as points
        y = 0
        for P in S:
            s = 0
            for u, v in zip(L, P): s = add[s][mul[u][v]]
            y += (s == 0)
        hist[y] = hist.get(y, 0) + 1; cost += g(y)
    claimed = int(re.search(r'cost=(\d+)', open(fn).readline()).group(1))
    print(f"q={q} {meth} size={len(S)} cost={cost} claimed={claimed} {'OK' if cost==claimed else 'MISMATCH'} loads={dict(sorted(hist.items()))}", flush=True)
