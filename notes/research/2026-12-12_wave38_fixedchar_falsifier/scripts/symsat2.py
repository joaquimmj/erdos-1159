# As symsat.py, but the generator is a power g^(n/k) of a random semilinear element g of order n,
# so that the prescribed small orders k are reachable at q = 81.
import sys, json, time, random, math, numpy as np
from pg3 import PG, orbits
from symsat import rand_elem, solve
def order(pm):
    seen = np.zeros(len(pm), bool); o = 1
    for i in range(len(pm)):
        if seen[i]: continue
        l = 0; j = i
        while not seen[j]: seen[j] = True; j = pm[j]; l += 1
        o = o * l // math.gcd(o, l)
    return o
def ppow(pm, e):
    r = np.arange(len(pm)); b = pm.copy()
    while e:
        if e & 1: r = b[r]
        b = b[b]; e >>= 1
    return r
if __name__ == '__main__':
    q, C, ng = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    orders = [int(t) for t in sys.argv[4].split(',')]
    lo, hi, tl, seed, outf = int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
    rng = random.Random(seed); G = PG(q); res = []
    try: res = json.load(open(outf))
    except Exception: pass
    t0 = time.time(); tried = 0
    while tried < ng:
        e = rng.choice([0, 1, 2]); M = rand_elem(G, rng, e); g = G.apply(M, e); n = order(g)
        ks = [k for k in orders if n % k == 0]
        if not ks: continue
        k = rng.choice(ks); pm = ppow(g, n // k); tried += 1
        lp = G.line_perm(pm); orbs, _ = orbits([pm], G.N); lorbs, _ = orbits([lp], G.N)
        st, ch = solve(G, C, orbs, lorbs, lo, hi, tl)
        rec = dict(q=q, C=C, M=M, e=e, n=n, pow=n // k, order=k, norb=len(orbs), lo=lo, hi=hi, status=st)
        if ch is not None:
            S = sorted(int(P) for i in ch for P in orbs[i]); ld = G.loads(S); assert ld.min() >= 1 and ld.max() <= C
            rec['S'] = S; rec['s'] = len(S)
        res.append(rec); json.dump(res, open(outf, 'w'))
        print(f"[{time.time()-t0:6.1f}s] order {k} (n={n}, e={e}) orbits {len(orbs)} [{lo},{hi}] -> {st} {rec.get('s','')}", flush=True)
