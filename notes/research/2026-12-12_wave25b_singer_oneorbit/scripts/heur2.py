import json, math
from collections import defaultdict
R = [json.loads(l) for l in open('res.jsonl')]
SR = [json.loads(l) for l in open('symrand.jsonl')]
S = {int(k): v for k, v in json.load(open('summary.json')).items()}
P = sorted(S)
def q(mu, K):
    t = math.exp(-mu); s = 0
    for k in range(1, K + 1): t *= mu / k; s += t
    return s
Ks = (7, 8, 9, 10, 11)
sym = defaultdict(lambda: {K: 1.0 for K in Ks}); an = defaultdict(lambda: {K: 1.0 for K in Ks})
for r in SR:
    for K in Ks: sym[r['p']][K] *= 1 - sum(c <= K for c in r['caps']) / len(r['caps'])
for r in R:
    p = r['p']; N = p*p+p+1; m = r['m']; d = r['d']
    if r['f'] == 0 and 'single' in r:
        for K in Ks: an[p][K] *= 1 - q(d*(p+1)/N, K) ** (m/3)
    if r['f'] == 1 and 'singles_n' in r:
        for K in Ks: an[p][K] *= (1 - q(3*d*(p+1)/N, K) ** (m/3)) ** r['singles_n']
rows = []
print('range | #primes | #elig | observed #p with one-orbit cap <=7,8,9,10,11 | Frobenius-symmetric random-line model (40 draws) | Poisson(m/3 classes)')
for lo, hi in ((3, 100), (101, 200), (201, 400), (401, 700), (701, 1000), (1001, 1500), (1501, 2003), (3, 2003), (401, 2003)):
    allp = [p for p in P if lo <= p <= hi]
    ps = [p for p in allp if S[p]['elig1']]
    obs = [sum(1 for p in ps if S[p]['c1'] is not None and S[p]['c1'] <= K) for K in Ks]
    e1 = [round(sum(1 - sym[p][K] for p in ps), 1) for K in Ks]
    e2 = [round(sum(1 - an[p][K] for p in ps), 1) for K in Ks]
    print(f'{lo}-{hi} | {len(allp)} | {len(ps)} | {obs} | {e1} | {e2}')
# blocking-rate comparison per subgroup class: fraction of in-window orbits that block
nb = nt = 0; rb = rt = 0
for r in R:
    if r['f'] == 1 and 'singles_n' in r: nb += r['singles_nblock']; nt += r['singles_n']
print('f=1 in-window orbits: blocking', nb, 'of', nt)
# cap distribution of min cap per eligible prime in ranges: median
import statistics
for lo, hi in ((3,200),(201,400),(401,700),(701,1000),(1001,1500),(1501,2003)):
    v = [S[p]['c1'] for p in P if lo<=p<=hi and S[p]['elig1'] and S[p]['c1'] is not None]
    nn = sum(1 for p in P if lo<=p<=hi and S[p]['elig1'] and S[p]['c1'] is None)
    vb = [S[p]['cB'] for p in P if lo<=p<=hi and S[p]['eligB'] and S[p]['cB'] is not None]
    print(lo,hi,'one-orbit: n_block',len(v),'n_none',nn,'min',min(v) if v else None,'median',statistics.median(v) if v else None, '| pairB min', min(vb) if vb else None, 'median', statistics.median(vb) if vb else None)
