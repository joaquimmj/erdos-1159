"""Check of Lemma 1 / Theorem 1 at small p.
(a) T = |G|^{-4} sum_{(u,v) in K x K} prod_eps fhat(u_eps, v_eps)   (K = cube kernel, 4-dim)  vs  FFT cube sum;
(b) the face loci V_i (w_{eps+e_i} = -w_eps) and the antipodal locus V_a (w_{1-eps} = w_eps) give exactly
    PhiE and PhiH; overlaps; remainder over V minus the four loci = N3 - 3 PhiE - PhiH + overlaps;
(c) stratification of the remainder by dim D(X) = 8 - rank of rows (u_eps (1,eps) | v_eps (1,eps)).
usage: nice -n 19 python3 wsum_check.py p [p ...]   (p = 3: also brute force definition)"""
import sys, itertools, json
import numpy as np
from engine import cube_sum, strata, all_loads, dual_load

CUBE = np.array(list(itertools.product((0, 1), repeat=3)))           # index e = 4 e1 + 2 e2 + e3
ONE_EPS = np.hstack([np.ones((8, 1), int), CUBE])                     # rows (1, eps)
WAL = np.array([[(1 - 2 * e[0]) * (1 - 2 * e[1]), (1 - 2 * e[0]) * (1 - 2 * e[2]),
                 (1 - 2 * e[1]) * (1 - 2 * e[2]), (1 - 2 * e[0]) * (1 - 2 * e[1]) * (1 - 2 * e[2])] for e in CUBE])
assert (ONE_EPS.T @ WAL == 0).all()


def idx(e):
    return 4 * e[0] + 2 * e[1] + e[2]


FLIP = [np.array([idx(np.where(np.arange(3) == i, 1 - e, e)) for e in CUBE]) for i in range(3)]
ANTI = np.array([idx(1 - e) for e in CUBE])


def kernel_vectors(p):
    a = np.array(list(itertools.product(range(p), repeat=4)))
    return (a @ WAL.T) % p                                            # (p^4, 8)


def masks(Kv, p):
    m = [np.all(Kv[:, FLIP[i]] == (-Kv) % p, axis=1) for i in range(3)]
    m.append(np.all(Kv[:, ANTI] == Kv, axis=1))
    return np.stack(m, 1)                                             # (p^4, 4): V1, V2, V3, Va


def rank_mod_p(M, p):
    """batched rank of (n, r, c) integer matrices mod p."""
    M = M.copy() % p
    n, r, c = M.shape
    rank = np.zeros(n, int)
    row = np.zeros(n, int)
    inv = np.array([0] + [pow(int(t), p - 2, p) for t in range(1, p)])
    ar = np.arange(n)
    for col in range(c):
        # pivot: first row >= row[k] with nonzero entry in col
        cand = (M[:, :, col] != 0) & (np.arange(r)[None, :] >= row[:, None])
        has = cand.any(1)
        piv = np.argmax(cand, 1)
        sel = ar[has]
        if len(sel) == 0:
            continue
        pr, rr = piv[sel], row[sel]
        tmp = M[sel, pr].copy(); M[sel, pr] = M[sel, rr]; M[sel, rr] = tmp
        pivrow = M[sel, rr] * inv[M[sel, rr, col]][:, None] % p
        M[sel, rr] = pivrow
        fac = M[sel, :, col].copy()
        fac[np.arange(len(sel)), rr] = 0
        M[sel] = (M[sel] - fac[:, :, None] * pivrow[:, None, :]) % p
        row[sel] += 1
        rank[sel] += 1
    return rank


def run(p, S, label, strat=True):
    h = dual_load(S, p)
    f = h.astype(float) - h.mean()
    G = p * p
    v = float((f ** 2).mean())
    nrm = 1.0 / (G ** 4 * G ** 3 * v ** 4)                           # N3 units for sum over V of prod fhat
    Fh = np.fft.fft2(f)
    Kv = kernel_vectors(p)
    mk = masks(Kv, p)
    tot = 0.0; loc = np.zeros(4); rest = 0.0; ov = 0.0
    byd = {}
    for iu in range(len(Kv)):
        u = Kv[iu]
        vals = np.prod(Fh[u[None, :], Kv], axis=1)                   # over all v in K
        tot += vals.sum().real
        inU = mk[iu]
        both = mk & inU[None, :]                                      # (p^4, 4)
        for j in range(4):
            loc[j] += vals[both[:, j]].sum().real
        cnt = both.sum(1)
        ov += (vals[cnt >= 2] * (cnt[cnt >= 2] - 1)).sum().real        # sum_V(1-#) correction: union = sum loci - ov
        rmask = cnt == 0
        rest += vals[rmask].sum().real
        if strat:
            nz = rmask & np.all((u[None, :] != 0) | (Kv != 0), axis=1)  # all w_eps != 0 (else fhat(0)=0)
            if nz.any():
                V = Kv[nz]
                M = np.concatenate([u[None, :, None] * ONE_EPS[None] * np.ones((len(V), 1, 1), int),
                                    V[:, :, None] * ONE_EPS[None]], axis=2)
                d = 8 - rank_mod_p(M, p)
                for dd in np.unique(d):
                    byd[int(dd)] = byd.get(int(dd), 0.0) + vals[nz][d == dd].sum().real
    st = strata(h)
    res = dict(p=p, set=label, s=len(S), N3_fft=st['N3'], N3_wsum=tot * nrm, V1=loc[0] * nrm, V2=loc[1] * nrm,
               V3=loc[2] * nrm, Va=loc[3] * nrm, PhiE=st['PhiE'], PhiH=st['PhiH'], overlap=ov * nrm,
               rest=rest * nrm, R=st['R'], R_check=rest * nrm - ov * nrm,
               rest_by_dimD={k: x * nrm for k, x in sorted(byd.items())})
    return res


def brute(f):
    p = f.shape[0]
    pts = [(a, b) for a in range(p) for b in range(p)]
    tot = 0.0
    for x in pts:
        for h1 in pts:
            for h2 in pts:
                for h3 in pts:
                    pr = 1.0
                    for e in CUBE:
                        pr *= f[(x[0] + e[0] * h1[0] + e[1] * h2[0] + e[2] * h3[0]) % p,
                                (x[1] + e[0] * h1[1] + e[1] * h2[1] + e[2] * h3[1]) % p]
                    tot += pr
    return tot


def random_set(p, C, size, rng):
    pts = [(x, y, 1) for x in range(p) for y in range(p)] + [(1, y, 0) for y in range(p)] + [(0, 1, 0)]
    for _ in range(200):
        S = []
        for i in rng.permutation(len(pts)):
            T = S + [pts[i]]
            if all_loads(T, p).max() <= C:
                S = T
                if len(S) == size:
                    return S
    return S


if __name__ == '__main__':
    rng = np.random.default_rng(52)
    for p in map(int, sys.argv[1:]):
        if p == 3:
            f = rng.normal(size=(3, 3))
            print('p=3 brute vs fft:', brute(f), cube_sum(f), flush=True)
            continue
        for C, size, lab in [(3, 2 * p, 'rand_C3'), (4, 2 * p + 2, 'rand_C4')]:
            S = random_set(p, C, size, rng)
            print(json.dumps(run(p, S, lab, strat=(p <= 7))), flush=True)
        # a reflection-symmetric set: closed under (x, y) -> (x, -y)  (homology, centre V_inf)
        S = random_set(p, 3, p, rng)
        Ssym = sorted(set(S) | set((x, (-y) % p, z) for (x, y, z) in S))
        if all_loads(Ssym, p).max() <= 6:
            print(json.dumps(run(p, Ssym, 'sym_closed', strat=(p <= 7))), flush=True)
