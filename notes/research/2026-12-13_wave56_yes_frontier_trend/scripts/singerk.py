"""Exhaustive k-orbit unions of Singer-subgroup orbits in PG(2,p) (circulant reduction of W25b).

usage: python3 singerk.py p k Cmax LO HI [maxsec] [maxorb]
  For every divisor d of N = p^2+p+1 (subgroup H_d of order d of the Singer cycle, m = N/d line/point classes),
  f = 0: cosets of H_d (orbits = residues mod m, translation-normalised: residue 0 is in the union);
  f = 1: orbits of H_d x <Frobenius> (= {t, pt, p^2 t} mod m), skipped when p = 1 mod m.
  Enumerates every union of exactly k orbits with |S| in [LO p, HI p] and prints, per (d, f), the number of
  unions with all line loads in [1, Cmax] by exact cap, and the best one.
Point i of PG(2,p) is x^i in GF(p^3) = F_p[x]/(x^3 - c x^2 - b x - a) (Singer polynomial of compute/lsinv/groups.py);
line j is D + j, D = {i : [x^2] x^i = 0}. Load of a union with residue set T on line class j:
  sum_{t in T} L(t - j mod m), L(r) = #{u in D : u = r mod m}.
"""
import sys, os, json, subprocess, struct
import numpy as np
W = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(W, '../../../../compute/lsinv'))
import groups

def divisors(n):
    ds = [1]
    for q in groups.prime_factors(n):
        e = 0; t = n
        while t % q == 0: t //= q; e += 1
        ds = [x * q**k for x in ds for k in range(e + 1)]
    return sorted(ds)

def getD(p):
    os.makedirs(f'{W}/D', exist_ok=True)
    f = f'{W}/D/D{p}.npy'
    if os.path.exists(f): return np.load(f), json.load(open(f'{W}/D/abc{p}.json'))
    M, abc = groups.singer_matrix(p)
    out = subprocess.run([f'{W}/dset', str(p), *map(str, abc)], capture_output=True, text=True, check=True).stdout.split()
    D = np.array(list(map(int, out[1:])), dtype=np.int64)
    np.save(f, D); json.dump(list(abc), open(f'{W}/D/abc{p}.json', 'w'))
    return D, list(abc)

def orbits_frob(m, p):
    seen = np.zeros(m, bool); orbs = []
    for t in range(m):
        if seen[t]: continue
        o = sorted({t, t * p % m, t * p * p % m})
        for u in o: seen[u] = True
        orbs.append(o)
    return orbs

def rand_frob_D(p, seed):
    """random control: a uniformly random union of orbits of i -> p i on Z_N with exactly p+1 elements
    (Frobenius-invariant, like a normalised Singer difference set; no difference-set property)."""
    N = p * p + p + 1; rng = np.random.default_rng(seed * 100003 + p)
    fixed = [x for x in (0, N // 3, 2 * N // 3) if (p * x - x) % N == 0] if N % 3 == 0 else [0]
    need_fixed = (p + 1) % 3
    out = set(rng.choice(fixed, need_fixed, replace=False).tolist()) if need_fixed else set()
    while len(out) < p + 1:
        x = int(rng.integers(N)); o = {x, x * p % N, x * p * p % N}
        if len(o) == 3 and not (o & out): out |= o
    return np.array(sorted(out), dtype=np.int64)

def rows(L, orbs, m):
    j = np.arange(m); A = np.zeros((len(orbs), m), np.int32)
    for k, o in enumerate(orbs):
        for u in o: A[k] += L[(u - j) % m]
    return A

def run(p, k, Cmax, LO, HI, maxsec=600, maxorb=4000, tmp=None):
    N = p * p + p + 1; D, abc = getD(p)
    rs = os.environ.get('RANDD')   # random control: D replaced by a uniform random (p+1)-subset of Z_N
    if rs: D = rand_frob_D(p, int(rs))
    tmp = tmp or os.environ.get('TMPDIR', W)
    res = []
    for d in divisors(N):
        m = N // d
        if m == 1: continue
        for f in (0, 1):
            if f == 1 and p % m == 1: continue
            if f == 0:
                if not (LO * p <= k * d <= HI * p): continue
                orbs = [[t] for t in range(m)]
            else:
                if not (LO * p <= 3 * k * d and k * d <= HI * p): continue
                orbs = orbits_frob(m, p)
            L = np.bincount(D % m, minlength=m).astype(np.int32)
            if f == 0 and L.max() > Cmax:
                res.append(dict(p=p, d=d, m=m, f=f, k=k, note='L.max>Cmax', Lmax=int(L.max()))); continue
            sz = np.array([len(o) * d for o in orbs])
            A = rows(L, orbs, m)
            keep = (A.max(1) <= Cmax) & (sz <= HI * p)
            if f == 0: keep[:] = True
            idx = np.nonzero(keep)[0]
            if len(idx) < k: res.append(dict(p=p, d=d, m=m, f=f, k=k, note='too few orbits', norb=int(len(idx)))); continue
            if len(idx) > maxorb: res.append(dict(p=p, d=d, m=m, f=f, k=k, note='skip maxorb', norb=int(len(idx)))); continue
            fn = f'{tmp}/inst_{p}_{d}_{f}_{os.getpid()}.bin'
            with open(fn, 'wb') as fh:
                fh.write(struct.pack('ii', len(idx), m)); fh.write(sz[idx].astype(np.int32).tobytes())
                fh.write(A[idx].astype(np.int8).tobytes())
            out = subprocess.run([f'{W}/' + os.environ.get('KENUM_BIN', 'kenum'), fn, str(k), str(Cmax), str(int(np.ceil(LO * p))), str(int(HI * p)),
                                  '1' if f == 0 else '0', str(maxsec)], capture_output=True, text=True).stdout
            os.remove(fn)
            r = dict(p=p, d=d, m=m, f=f, k=k, norb=int(len(idx)), cnt={}, best=None)
            for line in out.split('\n'):
                w = line.split()
                if not w: continue
                if w[0] == 'CNT': r['cnt'][int(w[1])] = int(w[2])
                elif w[0] == 'BEST':
                    sel = [int(x) for x in w[2:]]
                    r['best'] = int(w[1]); r['best_res'] = [orbs[idx[s]] for s in sel]
                    r['best_size'] = int(sum(sz[idx[s]] for s in sel))
                elif w[0] == 'SOLN':   # only with KENUM_PRINT=1 (kenum2): second moment of the loads
                    sel = [int(x) for x in w[3:]]; size = int(sum(sz[idx[s]] for s in sel))
                    ratio = int(w[2]) * d / (size * (size + p))
                    key = f"{w[1]}:{'pin' if abs(ratio - 1) <= 0.01 else 'low' if ratio < 1 else 'high'}"
                    r.setdefault('soln_ratio', {}); r['soln_ratio'][key] = r['soln_ratio'].get(key, 0) + 1
                elif w[0] == 'STAT':
                    r['checked'] = int(w[1]); r['complete'] = int(w[3]); r['sec'] = float(w[4])
            res.append(r)
    return res

if __name__ == '__main__':
    p, k, Cmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    LO, HI = float(sys.argv[4]), float(sys.argv[5])
    maxsec = float(sys.argv[6]) if len(sys.argv) > 6 else 600
    maxorb = int(sys.argv[7]) if len(sys.argv) > 7 else 4000
    for r in run(p, k, Cmax, LO, HI, maxsec, maxorb):
        print(json.dumps(r), flush=True)
