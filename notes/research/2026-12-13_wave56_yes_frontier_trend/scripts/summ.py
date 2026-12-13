"""summarise a singerk jsonl: best cap per prime, hit counts (translation classes for f = 0), completeness"""
import json, sys, collections
best = {}; inc = []; skip = []; hits = collections.defaultdict(collections.Counter); elig = set(); allp = set()
for l in open(sys.argv[1]):
    r = json.loads(l); allp.add(r['p'])
    if r.get('complete') == 0: inc.append((r['p'], r['d'], r['f']))
    if 'skip' in r.get('note', ''): skip.append((r['p'], r['d'], r['f'], r['norb']))
    if 'cnt' in r: elig.add(r['p'])
    for c, n in r.get('cnt', {}).items():
        hits[r['p']][int(c)] += n // r['k'] if r['f'] == 0 else n
    if r.get('best'):
        p = r['p']
        if p not in best or r['best'] < best[p][0]: best[p] = (r['best'], r['d'], r['f'], r['best_size'])
for p in sorted(best): print(p, 'best', best[p], 'hits', dict(sorted(hits[p].items())))
print('incomplete', inc); print('skipped', skip); print('primes', len(allp), 'eligible', len(elig))
for C in sorted({c for h in hits.values() for c in h}):
    ps = [p for p in hits if any(c <= C for c in hits[p])]
    print(f'cap<={C}: {len(ps)} primes, largest {max(ps) if ps else None}')
