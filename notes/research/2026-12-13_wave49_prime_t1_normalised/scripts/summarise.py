"""Summarise out/main.jsonl: per witness, N3_rest vs group-matched null (z, rank, Delta, Delta/|G|) and vs greedy;
pre-registered decision (memo section 1.3).  usage: python3 summarise.py ../out/main.jsonl"""
import sys, json, math
from collections import defaultdict
import numpy as np
rows = [json.loads(l) for l in open(sys.argv[1])]
by = defaultdict(lambda: dict(w=None, g=[], r=[]))
for r in rows:
    if r.get('fail'):
        continue
    k = r['kind']
    if k == 'witness':
        by[r['p']]['w'] = r
    elif k == 'null_group':
        by[r['p']]['g'].append(r)
    elif k == 'null_greedy':
        by[r['p']]['r'].append(r)
print('| p | spec | s | N3 w | N3_pen w | N3_rest w | group null N3_rest mean ± sd (n, distinct values) | z | rank | Delta | Delta/|G| | greedy N3_rest | rho3 w |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
S1 = []; nz3 = 0; ntest = 0
for p in sorted(by):
    d = by[p]; w = d['w']
    if w is None:
        continue
    # drop null sets that are images of the witness under the normaliser (identical value to 1e-9)
    d['g'] = [x for x in d['g'] if abs(x['N3rest'] - w['N3rest']) > 1e-9]
    vals = np.array([x['N3rest'] for x in d['g']])
    specs = sorted(set(x['spec'] for x in d['g']))
    distinct = len(set(round(x, 9) for x in vals))
    gr = ', '.join('%.4f' % x['N3rest'] for x in d['r'])
    rho = (w['N3'] / p ** 2) ** 0.125
    if distinct >= 3:
        m, sd = vals.mean(), vals.std(ddof=1)
        z = (w['N3rest'] - m) / sd if sd > 0 else float('nan')
        rank = int((vals < w['N3rest']).sum())
        D = w['N3rest'] - m
        ntest += 1
        if abs(z) >= 3:
            nz3 += 1
        if z >= 4 and rank == len(vals):
            S1.append((p, D))
        print(f"| {p} | {w['spec']} (null: {'+'.join(specs)}) | {w['s']} | {w['N3']:.4f} | {w['N3pen']:.4f} | {w['N3rest']:.4f} | {m:.4f} ± {sd:.4f} ({len(vals)}, {distinct}) | {z:+.2f} | {rank}/{len(vals)} | {D:+.4f} | {D/p**2:+.2e} | {gr} | {rho:.3f} |")
    else:
        print(f"| {p} | {w['spec']} | {w['s']} | {w['N3']:.4f} | {w['N3pen']:.4f} | {w['N3rest']:.4f} | not testable ({len(vals)} sets, {distinct} distinct value(s)) | – | – | – | – | {gr} | {rho:.3f} |")
print()
print('tests with a usable group null:', ntest, '; |z| >= 3:', nz3, '; S1 witnesses (z >= 4, above all nulls):', S1)
s1ok = len(S1) >= 3 and any(p >= 137 for p, _ in S1)
s2ok = s1ok and all(D >= 1 for _, D in S1)
if s1ok and s2ok:
    print('DECISION: check S2 growth (Spearman) -> possible STRUCTURE')
elif nz3 <= 2:
    print('DECISION: NULL LEVEL (stop the lens)')
else:
    print('DECISION: INTERMEDIATE')
