#!/usr/bin/env python3
"""Random baseline: i.i.d. sets of density K/q (affine part), inf part {t: t<2} u vertical,
then the same greedy repair. Reports, per q and K, pure (cap, missed) and repaired cap.

usage: python3 randbase.py SEEDS q1 q2 ...
"""
import sys, json
import numpy as np
from engine import Field, Geometry

def main():
    seeds = int(sys.argv[1]); qs = [int(a) for a in sys.argv[2:]]
    for q in qs:
        F = Field(q); G = Geometry(F)
        for K in [2.0, 2.5, 3.0, 3.5, 4.0]:
            out = []
            for s in range(seeds):
                rng = np.random.default_rng(1000 * q + s)
                A = rng.random((q, q)) < K / q
                I = np.arange(q) < 2
                cap, miss, size, LVL = G.score(A, I, True)
                rc, added, *_ = G.repair(A, I, True, LVL)
                out.append((int(cap), miss, int(rc)))
            print(json.dumps({'q': q, 'K': K, 'runs': out, 'best_rcap': min(o[2] for o in out),
                              'mean_rcap': float(np.mean([o[2] for o in out]))}), flush=True)

if __name__ == '__main__':
    main()
