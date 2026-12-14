"""hit rates by p-range in an exhaustively enumerated family (same effort per prime): usage decay.py file.jsonl k"""
import json, sys, collections
rng = [(199, 400), (401, 800), (801, 1600), (1601, 2003), (2004, 3000), (3001, 4001)]
el = collections.defaultdict(set); hit = collections.defaultdict(collections.Counter); nh = collections.defaultdict(collections.Counter)
for l in open(sys.argv[1]):
    r = json.loads(l)
    if 'cnt' not in r: continue
    b = [i for i, (a, c) in enumerate(rng) if a <= r['p'] <= c][0]; el[b].add(r['p'])
    for c, n in r['cnt'].items():
        for C in range(int(c), 12):
            nh[b][C] += n // r['k'] if r['f'] == 0 else n
    for C in range(5, 12):
        if any(int(c) <= C for c in r['cnt']): hit[b][C] = hit[b][C]  # placeholder
for b in sorted(el):
    ps = el[b]
    row = []
    for C in (7, 8, 9, 10, 11):
        good = set()
        for l in open(sys.argv[1]):
            r = json.loads(l)
            if r['p'] in ps and any(int(c) <= C for c in r.get('cnt', {})): good.add(r['p'])
        row.append(f'C<={C}: {len(good)}/{len(ps)} primes, {nh[b][C]} unions')
    print(rng[b], '; '.join(row))
