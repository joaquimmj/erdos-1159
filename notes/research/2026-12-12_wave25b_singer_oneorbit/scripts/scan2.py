import sys, os, json, numpy as np
from scan import divisors, getD, orbits_frob, groups
LO, HI = 2.5, 6.0
RR = int(os.environ.get('RR', '20'))

def rows(L, orbs, m):
    j = np.arange(m); A = np.zeros((len(orbs), m), np.int16)
    for k, o in enumerate(orbs):
        for u in o: A[k] += L[(u - j) % m]
    return A

def pair_stats(A, sz, p, mode):
    """mode 'a': both orbits in window; 'b': union size in window. returns best (cap,i,j), counts by cap, npairs"""
    k = A.shape[0]; best = None; cnt = {}; npairs = 0
    win = (sz >= LO * p) & (sz <= HI * p)
    for i in range(k - 1):
        js = np.arange(i + 1, k)
        if mode == 'a':
            if not win[i]: continue
            js = js[win[js]]
        else:
            s = sz[i] + sz[js]; js = js[(s >= LO * p) & (s <= HI * p)]
        if len(js) == 0: continue
        npairs += len(js)
        B = A[i][None, :] + A[js]
        mn = B.min(1); mx = B.max(1); ok = mn >= 1
        if ok.any():
            for c, n in zip(*np.unique(mx[ok], return_counts=True)): cnt[int(c)] = cnt.get(int(c), 0) + int(n)
            t = int(np.argmin(np.where(ok, mx, 10**4))); c = int(mx[t])
            if best is None or c < best[0]: best = (c, i, int(js[t]))
    return best, cnt, npairs

def run(p):
    N = p * p + p + 1; D = getD(p); rng = np.random.default_rng(p)
    recs = []
    for d in divisors(N):
        m = N // d
        if m == 1 or d > HI * p or 3 * d < LO * p / 2: continue
        L = np.bincount(D % m, minlength=m).astype(np.int16)
        # ---------- f = 0: cosets of H (all translates) ----------
        r = dict(p=p, d=d, m=m, f=0, norb=m, orbsize=d)
        if LO * p <= d <= HI * p:
            r['single'] = dict(blocks=bool(L.min() >= 1), cap=int(L.max()), zeros=int((L == 0).sum()),
                               hist={int(k): int(v) for k, v in zip(*np.unique(L, return_counts=True))})
            rc = []
            for _ in range(RR):
                Lr = np.bincount(rng.choice(N, p + 1, replace=False) % m, minlength=m)
                rc.append(int(Lr.max()) if Lr.min() >= 1 else 99)
            r['single_rand'] = rc
        if LO * p <= 2 * d <= HI * p or LO * p <= d <= HI * p:
            best = None; cnt = {}
            for de in range(1, m // 2 + 1):
                B = L + np.roll(L, -de); mn = int(B.min()); mx = int(B.max())
                if mn >= 1:
                    cnt[mx] = cnt.get(mx, 0) + 1
                    if best is None or mx < best[0]: best = (mx, 0, de)
            # a coset pair belongs to (a) if d is in the window and to (b) if 2d is; both when 2.5p <= d <= 3p
            md = ('a' if LO * p <= d <= HI * p else '') + ('b' if LO * p <= 2 * d <= HI * p else '')
            r['pair'] = dict(mode=md, best=best, cnt=cnt, npairs_mod_transl=m // 2)
        if len(r) > 6: recs.append(r)
        # ---------- f = 1 ----------
        if p % m == 1: continue
        orbs = orbits_frob(m, p)
        sz = np.array([len(o) * d for o in orbs])
        keep = sz <= HI * p
        if not keep.any(): continue
        idx = np.nonzero(keep)[0]; orbs_k = [orbs[i] for i in idx]; szk = sz[idx]
        A = rows(L, orbs_k, m)
        r = dict(p=p, d=d, m=m, f=1, norb=len(orbs))
        win = (szk >= LO * p) & (szk <= HI * p)
        if win.any():
            mx = A.max(1); mn = A.min(1)
            sing = [(orbs_k[k][0], int(szk[k]), bool(mn[k] >= 1), int(mx[k])) for k in np.nonzero(win)[0]]
            r['singles_n'] = len(sing)
            capsb = [s[3] for s in sing if s[2]]
            r['singles_nblock'] = len(capsb)
            r['single_min_cap'] = min(capsb) if capsb else None
            r['single_capcnt'] = {int(c): capsb.count(c) for c in set(capsb)}
            r['single_hits'] = [s for s in sing if s[2] and s[3] <= 9]
            rc = []
            for _ in range(RR):
                Lr = np.bincount(rng.choice(N, p + 1, replace=False) % m, minlength=m).astype(np.int16)
                Ar = rows(Lr, [orbs_k[k] for k in np.nonzero(win)[0]], m); ok = Ar.min(1) >= 1
                rc.append(int(Ar.max(1)[ok].min()) if ok.any() else 99)
            r['single_rand'] = rc
        for mode in ('a', 'b'):
            if mode == 'b' and len(orbs_k) > int(os.environ.get('MAXB', '2500')):
                r['pair_' + mode] = 'skipped'; continue
            best, cnt, npairs = pair_stats(A, szk, p, mode)
            if npairs:
                r['pair_' + mode] = dict(best=None if best is None else (best[0], orbs_k[best[1]][0], orbs_k[best[2]][0]),
                                         cnt=cnt, npairs=npairs)
        if len(r) > 5: recs.append(r)
    return recs

if __name__ == '__main__':
    from multiprocessing import Pool
    ps = [q for q in range(int(sys.argv[1]), int(sys.argv[2]) + 1) if groups.isprime(q)]
    ps.sort(key=lambda q: -q)
    out = open(sys.argv[3], 'w')
    with Pool(3) as pool:
        for recs in pool.imap_unordered(run, ps, chunksize=1):
            for r in recs: out.write(json.dumps(r) + '\n')
            out.flush()
