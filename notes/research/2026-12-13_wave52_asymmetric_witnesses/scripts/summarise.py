"""Summary tables and the pre-registered decision (memo section 1) from out/stats.jsonl.
usage: python3 summarise.py ../out/stats.jsonl > ../out/summary.md"""
import sys, json, re
import numpy as np

recs = [json.loads(l) for l in open(sys.argv[1])]
STATS = [('R2', lambda r: r['conic']['m']), ('R3', lambda r: r['cubic']['m']), ('N3rest', lambda r: r['N3rest'])]
primes = sorted(set(r['p'] for r in recs))
pool = {k: {'f1': [], 'fs': []} for k, _ in STATS}
print('| p | set | f | overlap with seed | s | loads | stab | R2 | R3 | N3_rest | Inh (seed cubic) |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for p in primes:
    R = [r for r in recs if r['p'] == p]
    for r in R:
        m = re.search(r'_f([0-9.]+)_', r['tag']); ov = re.search(r'\|ov(\d+)', r['tag'])
        print('| %d | %s %s | %s | %s | %d | %d..%d | %d | %s | %s | %.4f | %s |' % (
            p, r['kind'], r['tag'].split('|')[0], m.group(1) if m else '-', ov.group(1) if ov else '-', r['s'],
            r['minload'], r['maxload'], r['stab'], r['conic']['m'], r['cubic']['m'], r['N3rest'], r.get('inherited')))
print()
print('| p | stat | controls U+K mean ± sd (n) | max ctrl | A values (f<1) | A values (f=1) | z of A | W (seed) |')
print('|---|---|---|---|---|---|---|---|')
for p in primes:
    R = [r for r in recs if r['p'] == p]
    ctrl = [r for r in R if r['kind'] in ('U', 'K')]
    A = [r for r in R if r['kind'] == 'A' and r['stab'] == 1]
    W = [r for r in R if r['kind'] == 'W']
    for name, g in STATS:
        cv = np.array([g(r) for r in ctrl], dtype=float)
        mu, sd = cv.mean(), cv.std(ddof=1)
        if sd == 0 and name != 'N3rest': sd = 1.0
        za = []
        for r in A:
            z = (g(r) - mu) / sd; za.append('%+.1f' % z)
            key = 'f1' if '_f1_' in r['tag'] else 'fs'
            pool[name][key].append((z, g(r) > cv.max()))
        fmt = (lambda x: '%.4f' % x) if name == 'N3rest' else (lambda x: '%d' % x)
        print('| %d | %s | %s ± %s (%d) | %s | %s | %s | %s | %s |' % (
            p, name, fmt(mu), ('%.4f' % sd) if name == 'N3rest' else '%.2f' % sd, len(cv), fmt(cv.max()),
            ', '.join(fmt(g(r)) for r in A if '_f1_' not in r['tag']), ', '.join(fmt(g(r)) for r in A if '_f1_' in r['tag']),
            ' '.join(za), ', '.join(fmt(g(r)) for r in W)))
print()
print('Pre-registered decision (pooled over primes):')
for name, _ in STATS:
    for key in ('f1', 'fs'):
        v = pool[name][key]
        if not v: continue
        z = np.array([a for a, _ in v]); ex = np.mean([b for _, b in v])
        med = float(np.median(z))
        if med >= 2 and ex >= 2 / 3: d = 'EXCEEDS'
        elif -2 < med < 2 and ex < 1 / 3: d = 'RANDOM LEVEL'
        else: d = 'INTERMEDIATE'
        print('- %s, %s: n = %d, median z = %+.2f, fraction above max control = %.2f -> %s' % (
            name, 'f = 1' if key == 'f1' else 'f < 1', len(v), med, ex, d))
