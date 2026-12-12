import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../compute/lsinv'))
import groups
W = os.path.dirname(os.path.abspath(__file__))
LO, HI = 2.5, 6.0
RNG_R = int(os.environ.get('RR', '20'))

def divisors(n):
    ds = [1]
    for q in groups.prime_factors(n):
        e = 0; t = n
        while t % q == 0: t //= q; e += 1
        ds = [x * q**k for x in ds for k in range(e + 1)]
    return sorted(ds)

def getD(p):
    f = f'{W}/D/D{p}.npy'
    if os.path.exists(f): return np.load(f)
    M, abc = groups.singer_matrix(p)
    out = subprocess.run([f'{W}/dset', str(p), *map(str, abc)], capture_output=True, text=True, check=True).stdout.split()
    D = np.array(list(map(int, out[1:])), dtype=np.int64)
    os.makedirs(f'{W}/D', exist_ok=True); np.save(f, D)
    json.dump(abc, open(f'{W}/D/abc{p}.json', 'w'))
    return D

def orbits_frob(m, p):
    seen = np.zeros(m, bool); orbs = []
    for t in range(m):
        if seen[t]: continue
        o = sorted({t, t * p % m, t * p * p % m})
        for u in o: seen[u] = True
        orbs.append(o)
    return orbs

def loads_for(L, orbs, m):
    # A[o, j] = sum_{u in o} L[(u-j) mod m]
    j = np.arange(m)
    A = np.zeros((len(orbs), m), np.int32)
    for k, o in enumerate(orbs):
        for u in o: A[k] += L[(u - j) % m]
    return A

def pairscan(A):
    """all unordered pairs i<j of rows: return best (cap, i, j) over blocking pairs, and counts of blocking pairs by cap"""
    k = A.shape[0]; best = None; cnt = {}
    for i in range(k - 1):
        B = A[i][None, :] + A[i + 1:]
        mx = B.max(1); mn = B.min(1)
        ok = mn >= 1
        if ok.any():
            caps = mx[ok]
            for c, n in zip(*np.unique(caps, return_counts=True)): cnt[int(c)] = cnt.get(int(c), 0) + int(n)
            jj = np.argmin(np.where(ok, mx, 10**9)); c = int(mx[jj])
            if best is None or c < best[0]: best = (c, i, i + 1 + int(jj))
    return best, cnt

def run(p):
    N = p * p + p + 1; D = getD(p); rng = np.random.default_rng(p)
    recs = []
    for d in divisors(N):
        m = N // d
        if m == 1: continue
        L = np.bincount(D % m, minlength=m).astype(np.int32)
        frob_trivial = (p % m == 1)
        # f = 0: single cosets (all translates of each other)
        if LO * p <= d <= HI * p:
            A = L[::-1]
            r = dict(p=p, d=d, m=m, f=0, size=d, norb=m, blocks=bool(L.min() >= 1), cap=int(L.max()),
                     hist={int(k): int(v) for k, v in zip(*np.unique(L, return_counts=True))})
            # pairs {0, delta}: load_j = L(-j) + L(delta - j); max over j of L(r)+L(r+delta)
            best = None; cnt = {}
            for de in range(1, m):
                B = L + np.roll(L, -de); mn = int(B.min()); mx = int(B.max())
                if mn >= 1:
                    cnt[mx] = cnt.get(mx, 0) + 1
                    if best is None or mx < best[0]: best = (mx, 0, de)
            r['pair_best'] = best; r['pair_cnt'] = cnt
            # random model: replace D by a random (p+1)-subset of Z_N
            rc = []
            for _ in range(RNG_R):
                Dr = rng.choice(N, p + 1, replace=False)
                Lr = np.bincount(Dr % m, minlength=m)
                rc.append(int(Lr.max()) if Lr.min() >= 1 else 99)
            r['rand_caps'] = rc
            recs.append(r)
        # f = 1
        if not frob_trivial:
            orbs = orbits_frob(m, p)
            sel = [o for o in orbs if LO * p <= len(o) * d <= HI * p]
            if not sel: continue
            A = loads_for(L, sel, m)
            mx = A.max(1); mn = A.min(1)
            singles = []
            for k, o in enumerate(sel):
                singles.append((o[0], len(o) * d, bool(mn[k] >= 1), int(mx[k])))
            r = dict(p=p, d=d, m=m, f=1, norb_total=len(orbs), norb_sel=len(sel), singles=singles)
            caps_b = [s[3] for s in singles if s[2]]
            r['min_cap'] = min(caps_b) if caps_b else None
            r['hist_best'] = None
            if caps_b:
                k = min(range(len(sel)), key=lambda k: (not singles[k][2], singles[k][3]))
                r['hist_best'] = {int(a): int(b) for a, b in zip(*np.unique(A[k], return_counts=True))}
            best, cnt = pairscan(A)
            r['pair_best'] = None if best is None else (best[0], sel[best[1]][0], sel[best[2]][0])
            r['pair_cnt'] = cnt
            # random model
            rc = []
            for _ in range(RNG_R):
                Dr = rng.choice(N, p + 1, replace=False)
                Lr = np.bincount(Dr % m, minlength=m).astype(np.int32)
                Ar = loads_for(Lr, sel, m); ok = Ar.min(1) >= 1
                rc.append(int(Ar.max(1)[ok].min()) if ok.any() else 99)
            r['rand_mincap'] = rc
            recs.append(r)
    return recs

if __name__ == '__main__':
    from multiprocessing import Pool
    ps = [q for q in range(int(sys.argv[1]), int(sys.argv[2]) + 1) if groups.isprime(q)]
    ps.sort(key=lambda q: -q)
    out = open(sys.argv[3], 'w')
    with Pool(3) as pool:
        for recs in pool.imap_unordered(run, ps):
            for r in recs: out.write(json.dumps(r) + '\n')
            out.flush()
