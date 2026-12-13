#!/usr/bin/env python3
"""Twisted-Frobenius census summary: per prime, best cap for s = 0 (singer:d:1 shape) and for s in {1,2} (twisted),
j = 1, 2 orbits; largest p with cap <= K per class; hits that beat the general k <= 4 census.
usage: python3 frob_ana.py data/frob.jsonl [data/census_*.jsonl]"""
import sys, json
from collections import defaultdict
fr = [json.loads(l) for l in open(sys.argv[1])]
gen = defaultdict(lambda: None)
for f in sys.argv[2:]:
    for l in open(f):
        r = json.loads(l)
        if r['best'] and (gen[r['p']] is None or r['best'] < gen[r['p']]): gen[r['p']] = r['best']
best = defaultdict(dict)
src = {}
for r in fr:
    if not r['best']: continue
    cls = 'tw' if r['s'] else 's0'
    key = (r['p'], cls)
    if r['best'] < best[r['p']].get(cls, 99):
        best[r['p']][cls] = r['best']; src[key] = (r['m'], r['s'], r['j'], r['reps'])
ps = sorted({r['p'] for r in fr})
print('largest p (<= max scanned) with best cap <= K')
for K in (7, 8, 9, 10, 11):
    a = max([p for p in ps if best[p].get('s0', 99) <= K], default=None)
    b = max([p for p in ps if best[p].get('tw', 99) <= K], default=None)
    print(f"K={K}: s=0 (singer:d:1 shape, j<=2): {a}   twisted s=1,2 (j<=2): {b}")
print('\nprimes where twisted beats s=0 and the general census (or is the best known in this family):')
for p in ps:
    tw, s0 = best[p].get('tw', 99), best[p].get('s0', 99)
    g = gen[p] if gen[p] else 99
    if tw < 99 and tw < s0 and tw <= g and tw <= 11:
        print(p, 'twisted', tw, src[(p, 'tw')], ' s0', s0 if s0 < 99 else '-', ' general', g if g < 99 else '-')
print('\nbest per prime, p >= 1000 with cap <= 11 in any class:')
for p in ps:
    if p >= 1000 and min(best[p].values(), default=99) <= 11:
        print(p, {k: (v, src[(p, k)]) for k, v in best[p].items()})
