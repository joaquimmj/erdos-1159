#!/usr/bin/env python3
"""Re-evaluate the best GA formulas on larger primes and on q = 9, 27.

usage: python3 validate.py TOPN OUTDIR ga1.jsonl [ga2.jsonl ...]
Writes OUTDIR/validate.jsonl and witness files OUTDIR/wit_<rank>_p<q>.txt
(repaired sets, one point per line 'x y z', checked later by src/verify.py).
"""
import sys, json, os
import numpy as np
from engine import Field, Geometry, eval_formula, to_points, fmt

MID = [127, 151, 181, 211]
BIG = [251, 307, 401, 499]
SMALLQ = [9, 27]

_cache = {}
def geo(q):
    if q not in _cache:
        F = Field(q); _cache[q] = (F, Geometry(F))
    return _cache[q]


def run(f, q, rank, outdir, write):
    F, G = geo(q)
    A, I, vert = eval_formula(F, f)
    cap, miss, size, LVL = G.score(A, I, vert)
    nl = q * q + q + 1
    rc = added = None
    if miss <= 0.15 * nl:
        rc, added, A2, I2, v2 = G.repair(A, I, vert, LVL)
        if write and F.r == 1:
            with open(os.path.join(outdir, f"wit_{rank}_p{q}.txt"), 'w') as fh:
                fh.write(f"# formula: {fmt(f)}\n# greedy-repaired, cap {rc}\n")
                for P in to_points(F, A2, I2, v2):
                    fh.write(' '.join(map(str, P)) + '\n')
    return {'q': q, 'cap': int(cap), 'miss': miss, 'missfrac': round(miss / nl, 5), 'size': size,
            'size_over_q': round(size / q, 3), 'rcap': None if rc is None else int(rc), 'added': added}


def main():
    topn, outdir = int(sys.argv[1]), sys.argv[2]
    recs = {}
    for path in sys.argv[3:]:
        for l in open(path):
            r = json.loads(l)
            recs[json.dumps(r['f'])] = r
    best = sorted(recs.values(), key=lambda r: r['fit'])[:topn]
    out = open(os.path.join(outdir, 'validate.jsonl'), 'w')
    for rank, r in enumerate(best):
        f = r['f']
        res = [run(f, q, rank, outdir, False) for q in SMALLQ + MID]
        midfit = sum(x['rcap'] if x['rcap'] is not None else 60 for x in res[2:])
        rec = {'rank': rank, 'txt': r['txt'], 'f': f, 'screen': r['res'], 'fit': r['fit'], 'mid': res, 'midfit': midfit}
        out.write(json.dumps(rec) + '\n'); out.flush()
        print(rank, r['fit'], midfit, [(x['q'], x['cap'], x['miss'], x['rcap']) for x in res], r['txt'], flush=True)
    out.close()

if __name__ == '__main__':
    main()
