#!/usr/bin/env python3
"""Distinct-signature top formulas; order-atom vs definable-only statistics; BIG-prime validation.
usage: python3 analyze.py OUTDIR ga*.jsonl"""
import sys, json, os
import numpy as np
from engine import Field, Geometry, eval_formula, to_points, fmt
from validate import run

outdir = sys.argv[1]
recs = {}
for path in sys.argv[2:]:
    for l in open(path):
        r = json.loads(l); recs[json.dumps(r['f'])] = r
R = list(recs.values())
def has_order(f):
    return any(a[1] in ('frac', 'cmp') for cl in f['clauses'] for a in cl)
print('formulas evaluated', len(R))
for lab, sub in [('with order atoms', [r for r in R if has_order(r['f'])]), ('definable only', [r for r in R if not has_order(r['f'])])]:
    fits = np.array([r['fit'] for r in sub])
    print(lab, len(sub), 'best', fits.min(), 'quantiles 1%,10%,50%', np.percentile(fits, [1, 10, 50]))
# missed-line fraction at p=101 among formulas with pure cap <= c
for c in range(6, 12):
    m = [r['res'][3]['miss'] / (101 * 101 + 102) for r in R if r['res'][3]['cap'] <= c and r['res'][3]['size'] >= 101]
    if m:
        print(f'p=101 pure cap<={c}: n={len(m)} min missfrac={min(m):.4f}')
# distinct signatures
sig = {}
for r in sorted(R, key=lambda r: r['fit']):
    s = json.dumps(r['res'])
    if s not in sig:
        sig[s] = r
top = list(sig.values())[:8]
out = open(os.path.join(outdir, 'distinct_top.jsonl'), 'w')
for k, r in enumerate(top):
    res = [run(r['f'], q, k, outdir, q in (127, 211, 499)) for q in [9, 27, 127, 211, 307, 401, 499]]
    print(k, r['fit'], r['txt'])
    print('   ', [(x['q'], x['size_over_q'], x['cap'], x['missfrac'], x['rcap']) for x in res], flush=True)
    out.write(json.dumps({'rank': k, 'txt': r['txt'], 'f': r['f'], 'screen': r['res'], 'val': res}) + '\n')
