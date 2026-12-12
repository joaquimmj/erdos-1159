import json, sys, os
from collections import defaultdict
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../compute/lsinv')); import groups
R = [json.loads(l) for l in open('res.jsonl')]
P = [q for q in range(3, 2004) if groups.isprime(q)]
S = defaultdict(lambda: dict(elig1=False, c1=None, src1=None, eligA=False, cA=None, eligB=False, cB=None, srcB=None, rand1=[]))
def upd(s, key, c, src, skey):
    if c is not None and (s[key] is None or c < s[key]): s[key] = c; 
    if c is not None and s[key] == c and skey: s[skey] = s[skey] or src
for r in R:
    s = S[r['p']]
    if r['f'] == 0:
        if 'single' in r:
            s['elig1'] = True
            if r['single']['blocks']:
                c = r['single']['cap']
                if s['c1'] is None or c < s['c1']: s['c1'] = c; s['src1'] = f"singer:{r['d']}:0"
        pr = r.get('pair')
        for md in (pr['mode'] if pr else ''):  # mode is 'a', 'b' or 'ab'
            key = 'c' + md.upper()
            s['elig' + md.upper()] = True
            if pr['best']:
                c = pr['best'][0]
                if s[key] is None or c < s[key]:
                    s[key] = c
                    if key == 'cB': s['srcB'] = f"singer:{r['d']}:0 cosets {pr['best'][1:]}"
    else:
        if 'singles_n' in r:
            s['elig1'] = True
            c = r['single_min_cap']
            if c is not None and (s['c1'] is None or c < s['c1']): s['c1'] = c; s['src1'] = f"singer:{r['d']}:1"
        for mode in 'ab':
            pr = r.get('pair_' + mode)
            if pr == 'skipped': print('SKIPPED', r['p'], r['d']); continue
            if pr:
                key = 'c' + mode.upper(); s['elig' + mode.upper()] = True
                if pr['best'] and (s[key] is None or pr['best'][0] < s[key]):
                    s[key] = pr['best'][0]
                    if mode == 'b': s['srcB'] = f"singer:{r['d']}:1 orbits {pr['best'][1:]}"
json.dump({p: S[p] for p in P}, open('summary.json', 'w'))
fmt = lambda e, c: ('-' if not e else ('none' if c is None else str(c)))
with open('table.txt', 'w') as f:
    f.write('p | one-orbit min cap (src) | two-orbit, both in window | two-orbit, union in window (src)\n')
    for p in P:
        s = S[p]
        if not (s['elig1'] or s['eligA'] or s['eligB']): continue
        f.write(f"{p} | {fmt(s['elig1'], s['c1'])} {s['src1'] or ''} | {fmt(s['eligA'], s['cA'])} | {fmt(s['eligB'], s['cB'])} {s['srcB'] or ''}\n")
# fractions per range
def frac(lo, hi, key, ekey):
    ps = [p for p in P if lo <= p <= hi]
    el = [p for p in ps if S[p][ekey]]
    out = [len(ps), len(el)]
    for K in (7, 8, 9, 10, 11, 12):
        out.append(sum(1 for p in ps if S[p][key] is not None and S[p][key] <= K))
    return out
for key, ek in (('c1', 'elig1'), ('cB', 'eligB'), ('cA', 'eligA')):
    print('==', key, ' [#primes, #eligible, <=7,<=8,<=9,<=10,<=11,<=12]')
    for lo, hi in ((3, 100), (101, 200), (201, 400), (401, 700), (701, 1000), (1001, 1500), (1501, 2003), (3, 2003)):
        print(f'{lo}-{hi}', frac(lo, hi, key, ek))
