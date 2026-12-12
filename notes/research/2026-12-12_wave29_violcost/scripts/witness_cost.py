#!/usr/bin/env python3
"""Cost sum_L g(|S cap L|) of the wave-25 witnesses PG16_c4 / PG27_c4 / PG25_c5 on the planes built by
the wave-25 planes.py (paths resolved relative to this file). Only line count and line size are checked here; the plane axioms were checked in wave 25."""
import os, sys
W25 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '2026-12-12_wave25_nondesarguesian')
sys.path.insert(0, W25)
import planes
def g(y): return (y % 3 != 1) + (y-1)*(y-4)//2
for name, fn in [('PG16','PG16_c4'),('PG27','PG27_c4'),('PG25','PG25_c5')]:
    lines = planes.build(name)
    pts = sorted({P for L in lines for P in L}); q = len(lines[0]) - 1
    assert len(lines) == len(pts) == q*q+q+1
    S = set()
    for ln in open(os.path.join(W25, 'witnesses', f'{fn}.txt')):
        if ln.startswith('#') or not ln.strip(): continue
        S |= set(map(int, ln.split()))
    loads = [len(S & set(L)) for L in lines]
    hist = {}
    for v in loads: hist[v] = hist.get(v, 0) + 1
    print(name, fn, 'q', q, '|S|', len(S), 'cost', sum(g(v) for v in loads), 'loads', dict(sorted(hist.items())))
