#!/usr/bin/env python3
"""Exact line loads of small torus-invariant sets over GF(q), q = 9, 27, 243 and small primes.

Sets (affine coordinates (x, y), plus the three vertices V of the coordinate triangle):
  H13 : {y = x^3} u {y = -x^3}            (two-graph type, H_{1,3}-invariant)
  H15 : {y = c x^5} u {y = -c x^5}        (H_{1,5}-invariant; all c != 0 are torus-equivalent, c = 1)
  H25 : {y^2 = c x^5} u {y^2 = -c x^5}    (H_{2,5}-invariant), c = 1 and c = a non-square
For every set we count the load of every line of PG(2,q) and print: |S|, min and max load over all lines,
the number of lines with load 0, and the load histogram on generic lines (no vertex).
Usage: python3 deepen_q27_sets.py q [q ...]
"""
import sys
sys.path.insert(0, '.')
from torus_mincap import make_field


def analyse(q, name, torus_pts, add, mul, neg):
    # points as projective triples; vertices
    S = set((x, y, 1) for (x, y) in torus_pts)
    S |= {(1, 0, 0), (0, 1, 0), (0, 0, 1)}
    # lines: a x + b y + c z = 0, normalised
    lines = []
    for a in range(q):
        for b in range(q):
            lines.append((a, b, 1))
    for a in range(q):
        lines.append((a, 1, 0))
    lines.append((1, 0, 0))
    hist_all, hist_gen, zero = {}, {}, 0
    mn, mx = 10 ** 9, -1
    pts = sorted(S)
    for (a, b, c) in lines:
        ld = 0
        for (x, y, z) in pts:
            if add(add(mul(a, x), mul(b, y)), mul(c, z)) == 0:
                ld += 1
        mn, mx = min(mn, ld), max(mx, ld)
        if ld == 0:
            zero += 1
        generic = (a != 0 and b != 0 and c != 0)
        if generic:
            hist_gen[ld] = hist_gen.get(ld, 0) + 1
    print('q=%d %-14s |S|=%d  loads in [%d,%d]  lines with load 0: %d  generic histogram %s'
          % (q, name, len(S), mn, mx, zero, dict(sorted(hist_gen.items()))))


def main():
    for q in map(int, sys.argv[1:]):
        p, add, mul, neg = make_field(q)
        def pw(x, k):
            r = 1
            for _ in range(k):
                r = mul(r, x)
            return r
        sq = set(mul(x, x) for x in range(1, q))
        nonsq = next(x for x in range(1, q) if x not in sq)
        sets = {}
        sets['H13'] = [(x, v) for x in range(1, q) for v in (pw(x, 3), neg(pw(x, 3)))]
        sets['H15'] = [(x, v) for x in range(1, q) for v in (pw(x, 5), neg(pw(x, 5)))]
        for cname, c in (('H25(c=1)', 1), ('H25(c=ns)', nonsq)):
            pts = []
            for x in range(1, q):
                for y in range(1, q):
                    y2 = mul(y, y)
                    if y2 == mul(c, pw(x, 5)) or y2 == neg(mul(c, pw(x, 5))):
                        pts.append((x, y))
            sets[cname] = pts
        for name, pts in sets.items():
            analyse(q, name, sorted(set(pts)), add, mul, neg)


if __name__ == '__main__':
    main()
