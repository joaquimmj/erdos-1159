"""Inspect the richest curves found on witnesses where W exceeds controls:
|E(F_p)|, |S ∩ E|, rational singular points, and the fraction of S on E. -> out/inspect.txt"""
import json, os, numpy as np
from common import *
from run_main import witnesses

def mono_exps(d):
    return [(i, j, d - i - j) for i in range(d, -1, -1) for j in range(d - i, -1, -1)]

def evalc(F, coef, d, P):
    p = F.q
    v = np.zeros(len(P), dtype=np.int64)
    for c, (i, j, k) in zip(coef, mono_exps(d)):
        if c:
            v = (v + c * pow_arr(P[:, 0], i, p) * pow_arr(P[:, 1], j, p) % p * pow_arr(P[:, 2], k, p)) % p
    return v

def pow_arr(a, e, p):
    r = np.ones_like(a)
    for _ in range(e):
        r = r * a % p
    return r

def grad(coef, d):
    out = []
    for var in range(3):
        g = {}
        for c, e in zip(coef, mono_exps(d)):
            if c and e[var]:
                e2 = list(e); e2[var] -= 1
                g[tuple(e2)] = c * e[var]
        out.append([g.get(e, 0) for e in mono_exps(d - 1)])
    return out

rows = [json.loads(l) for l in open(os.path.join(HERE, '..', 'out', 'main.jsonl'))]
paths = {os.path.basename(pa): (p, pa) for p, pa, _ in witnesses()}
out = open(os.path.join(HERE, '..', 'out', 'inspect.txt'), 'w')
for r in rows:
    if not r['kind'].startswith('witness') or r['d'] == 4 and r['q'] > 23:
        continue
    p, pa = paths[r['tag']]
    F = GF(p)
    S = read_set(F, pa)
    P = all_points(F)
    co = [c % p for c in r['curve']]
    d = r['d']
    onP = evalc(F, co, d, P) % p == 0
    onS = int((evalc(F, co, d, S) % p == 0).sum())
    sing = onP.copy()
    for gco in grad(co, d):
        sing &= evalc(F, [c % p for c in gco], d - 1, P) % p == 0
    line = '%-24s p=%3d s=%3d d=%d  m*=%3d  |S∩E|=%3d  |E(F_p)|=%3d  rational singular pts=%d  m*/p=%.2f  m*/s=%.2f' % (
        r['tag'], p, len(S), d, r['maxstar'], onS, int(onP.sum()), int(sing.sum()), r['maxstar'] / p, r['maxstar'] / len(S))
    print(line); out.write(line + '\n')
