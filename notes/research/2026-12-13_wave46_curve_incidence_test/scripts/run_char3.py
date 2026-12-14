"""Calibration in characteristic 3: q = 9 (Baer subplane, Hermitian unital), q = 27 and
q = 243 (two-graph {y = x^3} u {y = -x^3} u {(0:1:0)}), with equal-size controls.
Writes out/char3.jsonl."""
import json
import math
import os
import time
import numpy as np
from common import *
from run_main import conic_run

OUT = os.path.join(HERE, '..', 'out', 'char3.jsonl')


def go(out, tag, F, S, seed, degs=(2, 3, 4), T3=None, T4=None):
    s, q = len(S), F.q
    loads = line_loads(F, S)
    base = dict(tag=tag, q=q, s=s, minload=int(loads.min()), maxload=int(loads.max()))
    for d in degs:
        t = time.time()
        if d == 2:
            r = conic_run(F, S, seed); extra = dict(exact=r['exact'], cert=r['cert'])
        else:
            k = ncurve(d) - 2
            T = T3 if d == 3 else T4
            if T is None and math.comb(s, k) * s <= 5e7:
                r = run_cm(F, S, d, 0, 0, seed); extra = dict(exact=True)
            else:
                T = T or int(2e7 / s)
                r = run_cm(F, S, d, 2, T, seed); extra = dict(exact=False, det95=detect_m(s, k, T))
        out.write(json.dumps(dict(base, d=d, maxany=r['maxany'], maxstar=r['maxstar'], fm=first_moment_max(q, s, d),
                                  sec=round(time.time() - t, 1), curve=r['curve'], **extra)) + '\n')
        out.flush()
    print(tag, 'done', flush=True)


def main():
    rng = np.random.default_rng(3)
    with open(OUT, 'w') as out:
        F9 = GF(3, 2)
        for tag, S in (('q9 Baer', baer(F9)), ('q9 Hermitian unital', hermitian(F9))):
            go(out, tag, F9, S, 1, T4=200000)
            go(out, tag + ' / uniform', F9, random_set(F9, len(S), rng), 2, T4=200000)
            X = capped_random_set(F9, len(S), 4, rng)
            if X is not None:
                go(out, tag + ' / capped4', F9, X, 3, T4=200000)
        F27 = GF(3, 3)
        TG = twograph(F27)
        go(out, 'q27 two-graph', F27, TG, 1, T3=300000, T4=100000)
        go(out, 'q27 two-graph / uniform', F27, random_set(F27, len(TG), rng), 2, T3=300000, T4=100000)
        X = capped_random_set(F27, len(TG), 4, rng)
        if X is not None:
            go(out, 'q27 two-graph / capped4', F27, X, 3, T3=300000, T4=100000)
        F243 = GF(3, 5)
        TG = twograph(F243)
        go(out, 'q243 two-graph', F243, TG, 1, degs=(2, 3), T3=100000)
        go(out, 'q243 two-graph / uniform', F243, random_set(F243, len(TG), rng), 2, degs=(2, 3), T3=100000)


if __name__ == '__main__':
    main()
