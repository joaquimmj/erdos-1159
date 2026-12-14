"""Test (B): cube directions per line versus the Cor T* bound (q+2f)/3, on
  - the q = 9, s = 19 = 2q+1 set sets_q9[10] (char 3, centre of the window, violates T*),
  - stored cap-4 sets at p = 7 (s = 16..20) and p = 11 (Klein, s = 21),
  - p = 13 near-misses of results/q13_nearmiss (s = 28 arc with 4 external lines; s = 29 with one 8-secant),
  - near-miss sets at p = 13, 17, 19 found by local search at the window centre with s = p+1 (mod 3)
    (Lemma T / T* uses neither the blocking nor the cap-4 property, so it holds for them at primes).
For each line l with s - w - q = 3f, 1 <= f <= q-2: n = #cube directions (R in l \\ S, every other line through R of
load 1 or 4).  Reports max n, max n/((q+2f)/3) and the distribution; plus global counts of clean off-S points and D.
usage: python3 cube_counts.py [search_seconds_per_prime]"""
import sys, os, json, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'scripts'))
from gf import PG, normalize
DATA = os.path.join(HERE, '..', 'data'); REPO = os.path.abspath(os.path.join(HERE, '../../../..'))
SECS = float(sys.argv[1]) if len(sys.argv) > 1 else 60

def load_coord(G, fn):
    S = []
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'): continue
        try: v = tuple(int(x) for x in line.split()[:3])
        except ValueError: continue
        S.append(G.idx[normalize(G.F, v)])
    return S

def stats(G, S, tag):
    q = G.q; s = len(S); Ss = set(S); ld = G.loads(S)
    spec = {}
    for x in ld: spec[x] = spec.get(x, 0) + 1
    clean = sum(1 for R in range(len(G.P)) if R not in Ss and all(ld[j] in (1, 4) for j in G.ptlines[R]))
    per = []
    for j, l in enumerate(G.L):
        w = ld[j]; r = s - w - q
        if r < 3 or r % 3 or r//3 > q-2: continue
        f = r//3
        n = sum(1 for R in l if R not in Ss and all(ld[jj] in (1, 4) for jj in G.ptlines[R] if jj != j))
        per.append((w, f, n, (q + 2*f)/3))
    best = max(per, key=lambda x: x[2]/x[3]) if per else None
    hist = {}
    for w, f, n, b in per: hist[n] = hist.get(n, 0) + 1
    return dict(tag=tag, q=q, s=s, spectrum=dict(sorted(spec.items())), D=spec.get(2, 0)+spec.get(3, 0), bad_lines=sum(v for k, v in spec.items() if k == 0 or k > 4),
                clean_offS=clean, lines_tested=len(per), max_n=max((x[2] for x in per), default=0),
                worst=best, max_ratio=round(best[2]/best[3], 3) if best else None, n_hist=dict(sorted(hist.items())),
                violations=sum(1 for w, f, n, b in per if n > b))

def search(G, s, secs, seed):
    """local search: minimise 3 #0-lines + sum (load-4)_+^2 with |S| = s fixed (swap moves)."""
    rnd = random.Random(seed); N = len(G.P)
    S = set(rnd.sample(range(N), s)); ld = G.loads(list(S))
    def cost_line(x): return 3 if x == 0 else max(0, x-4)**2
    cost = sum(cost_line(x) for x in ld); best = (cost, set(S)); t0 = time.time(); it = 0
    while time.time() - t0 < secs and best[0] > 0:
        it += 1
        a = rnd.choice(tuple(S)); b = rnd.randrange(N)
        if b in S: continue
        d = 0
        for j in G.ptlines[a]: d += cost_line(ld[j]-1) - cost_line(ld[j])
        for j in G.ptlines[a]: ld[j] -= 1
        for j in G.ptlines[b]: d += cost_line(ld[j]+1) - cost_line(ld[j])
        if d <= 0 or rnd.random() < 0.02 * (0.5 ** d):
            for j in G.ptlines[b]: ld[j] += 1
            S.remove(a); S.add(b); cost += d
            if cost < best[0]: best = (cost, set(S))
        else:
            for j in G.ptlines[a]: ld[j] += 1
    return best

out = []
G = PG(9); S = json.load(open(os.path.join(DATA, 'sets_q9.json')))[10]; out.append(stats(G, S, 'q9 sets_q9[10] (s=19)'))
G = PG(7)
for f in ['q7_cap4.txt', 'q7_cap4_k5_s17.txt', 'q7_cap4_k6_s19.txt', 'q7_cap4_k6_s20.txt']:
    out.append(stats(G, load_coord(G, os.path.join(DATA, f)), 'p7 ' + f))
G = PG(11); out.append(stats(G, load_coord(G, os.path.join(DATA, 'q11_cap4.txt')), 'p11 Klein'))
G = PG(13)
for f in ['arc28_4external.txt', 'set29_one_8secant.txt']:
    out.append(stats(G, load_coord(G, os.path.join(REPO, 'results/q13_nearmiss', f)), 'p13 nearmiss ' + f))
for line in out: print(json.dumps(line), flush=True)
for p, s in ((13, 29), (17, 36), (19, 41)):
    G = PG(p)
    for seed in range(2):
        c, S = search(G, s, SECS, seed)
        r = stats(G, sorted(S), 'p%d search s=%d seed=%d cost=%d' % (p, s, seed, c)); print(json.dumps(r), flush=True)
