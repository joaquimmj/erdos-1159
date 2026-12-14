"""Pair budget of the residual R = S minus E for a point set S containing (most of) a cubic E.
For every unordered pair of R, record (i, r) = (#E points, #R points) on its line, and report
the fraction of R-pairs on lines with (i, r) = (1, 3): the 'near-Steiner' pairs of the external
notes (research/alteration, fc1a5e3), grid_dispersion.md section 4 / cubic_gap.md section 6.
usage: python3 pair_budget.py FILE p a b      (FILE: point list; E: y^2 = x^3 + a x + b)
"""
import sys, os
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gridlib import plane, canon, load_points, lines_of, op_from_triples, summarize
from anneal import cubic_points


def budget(S, p, a, b):
    pts, idx, P, inc, lp, pl = plane(p)
    E = set(cubic_points(p, a, b, idx))
    Si = [idx[canon(s, p)] for s in S]
    Ri = [x for x in Si if x not in E]
    h = len(E - set(Si))
    Ein = [x for x in Si if x in E]
    cnt = Counter()
    for l in range(len(pts)):
        r = int(inc[l, Ri].sum())
        if r >= 2:
            i = int(inc[l, Ein].sum())
            cnt[(i, r)] += r * (r - 1) // 2
    tot = len(Ri) * (len(Ri) - 1) // 2
    R = [pts[x] for x in Ri]
    L, _ = lines_of(R, p, idx, inc)
    op = op_from_triples(len(R), [tuple(v) for v in L.values() if len(v) == 3])
    return dict(p=p, s=len(Si), absE=len(E), h=h, rho=len(Ri), pairs=tot,
                by_line_type={f'i={k[0]},r={k[1]}': v for k, v in sorted(cnt.items())},
                near_steiner_frac=cnt[(1, 3)] / tot if tot else None,
                grid=summarize(op))


if __name__ == '__main__':
    fn, p, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    print(budget(load_points(fn), p, a, b))
