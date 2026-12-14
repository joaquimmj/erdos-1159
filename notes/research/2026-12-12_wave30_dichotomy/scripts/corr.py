#!/usr/bin/env python3
"""Higher-order collinear correlations and structure detectors for a point set S in PG(2,q).
usage: python3 corr.py q h C setspec [nrand] [seed]
  setspec = path to a coordinate file (prime q only), or one of
            baer | unital | bf (two Frobenius graphs + ideal point) | conics:k (union of k random conics)
Reports, for S and for nrand uniform random sets of the same size:
  * load histogram, t_j = T_j/N for j = 2..C+1 divided by the hypergeometric (random-set) expectation;
  * local triple concentration tau(P) = #collinear triples through P (P in S): max/mean;
  * additive energy E+(S) maximised over all affine charts (sampled if N large), / E of random sets;
  * multiplicative energy in torus charts (sampled triangles), prime q only;
  * cyclic (Singer) energy in Z_N, prime q only;
  * Hilbert-function test: rank of degree-D monomial evaluation on S (does a degree-D curve contain S?);
  * conic richness: points of S on the conic through 5 random points of S (max, mean);
  * harmonic fraction: fraction of 4-subsets of S on a line with cross-ratio in the prime field
    (only meaningful for h > 1).
"""
import sys, itertools, random
from math import comb
import numpy as np
from geom import Field, points, incidence, read_set

class Geo:
    def __init__(self, q, h):
        p = round(q ** (1 / h)); assert p ** h == q
        self.F = Field(p, h); self.p, self.h, self.q = p, h, q
        self.lite = (h == 1 and q > 60)
        if self.lite:
            self.P = points(self.F); self.idx = {v: i for i, v in enumerate(self.P)}
            self.N = len(self.P); self.Parr = np.array(self.P, dtype=np.int64)
            return
        self.P, self.idx, self.lines = incidence(self.F)
        self.N = len(self.P)
        self.Parr = np.array(self.P)
        self.pt_lines = [[] for _ in range(self.N)]
        for li, L in enumerate(self.lines):
            for pi in L:
                self.pt_lines[pi].append(li)
        self.pt_lines = np.array(self.pt_lines)
    def M(self, a, b): return self.F.mul[a, b]
    def A(self, a, b): return self.F.add[a, b]
    def dot(self, L, X):  # L (3,), X (n,3)
        F = self.F
        return F.add[F.add[F.mul[L[0], X[:, 0]], F.mul[L[1], X[:, 1]]], F.mul[L[2], X[:, 2]]]

def hyper_tj(N, s, k, j):
    # E C(X,j), X ~ hypergeometric: k = points per line
    num = comb(k, j)
    for i in range(j):
        num *= (s - i) / (N - i)
    return num

def lite_inc(G, mask):
    S = G.Parr[np.nonzero(mask)[0]]
    for a in range(0, G.N, 8192):
        yield a, ((G.Parr[a:a + 8192] @ S.T) % G.p == 0)

def stats_loads(G, mask, C):
    if G.lite:
        loads = np.zeros(G.N, dtype=np.int64)
        for a, I in lite_inc(G, mask): loads[a:a + len(I)] = I.sum(axis=1)
    else:
        loads = mask[G.lines].sum(axis=1)
    s = int(mask.sum()); k = G.q + 1
    hist = np.bincount(loads, minlength=C + 2)
    tj = {j: sum(comb(int(x), j) * int(c) for x, c in enumerate(hist)) / G.N for j in range(2, C + 2)}
    rat = {j: tj[j] / hyper_tj(G.N, s, k, j) for j in tj}
    return loads, hist, rat

def tau(G, mask, loads):
    S = np.nonzero(mask)[0]
    b = np.array([comb(int(x) - 1, 2) if x >= 3 else 0 for x in range(int(loads.max()) + 1)])
    if G.lite:
        t = np.zeros(len(S))
        for a, I in lite_inc(G, mask): t += b[loads[a:a + len(I)]] @ I
    else:
        t = b[loads][G.pt_lines[S]].sum(axis=1)
    return t.max() / max(t.mean(), 1e-9), t.mean()

def digits(G, a):
    p, h = G.p, G.h
    return [(a // p ** i) % p for i in range(h)]

def add_energy(G, mask, nchart, rng):
    """max over affine charts of sum_x r_{S+S}(x)^2 via FFT on Z_p^{2h}."""
    F, q, p, h = G.F, G.q, G.p, G.h
    S = G.Parr[np.nonzero(mask)[0]]
    dig = np.array([[(a // p ** i) % p for i in range(h)] for a in range(q)])
    charts = range(G.N) if G.N <= nchart else rng.sample(range(G.N), nchart)
    best = 0.0; vals = []
    for li in charts:
        L = G.P[li]
        # choose r1, r2 completing L to a basis: take two of the unit vectors
        cands = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        for r1, r2 in itertools.combinations(cands, 2):
            Mx = np.array([r1, r2, L])
            # check invertibility by testing that the map is injective on 3 basis-ish: det != 0 over GF(q)
            if _det3(F, Mx) != 0:
                break
        d = G.dot(L, S)
        keep = d != 0
        X = S[keep]; dv = F.inv[d[keep]]
        u = F.mul[G.dot(np.array(r1), X), dv]; v = F.mul[G.dot(np.array(r2), X), dv]
        f = np.zeros((p,) * (2 * h))
        coords = np.concatenate([dig[u], dig[v]], axis=1)
        np.add.at(f, tuple(coords.T), 1)
        fh = np.fft.fftn(f)
        E = (np.abs(fh) ** 4).sum() / f.size
        n = len(X)
        vals.append(E / n ** 2)
    vals = np.array(vals)
    return vals.max(), vals.mean()

def _det3(F, M):
    m = lambda a, b: int(F.mul[a, b]); ad = lambda a, b: int(F.add[a, b]); ng = lambda a: int(F.neg[a])
    t1 = m(M[0][0], ad(m(M[1][1], M[2][2]), ng(m(M[1][2], M[2][1]))))
    t2 = m(M[0][1], ad(m(M[1][0], M[2][2]), ng(m(M[1][2], M[2][0]))))
    t3 = m(M[0][2], ad(m(M[1][0], M[2][1]), ng(m(M[1][1], M[2][0]))))
    return ad(ad(t1, ng(t2)), t3)

def mult_energy(G, mask, ntri, rng):
    """prime q only: torus chart w.r.t. triangle (3 lines in general position); energy of
    (log(x/z), log(y/z)) in Z_{p-1}^2, normalised by n^2."""
    p = G.p
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // r, p) != 1 for r in range(2, p) if (p - 1) % r == 0 and all(r % t for t in range(2, int(r ** .5) + 1))))
    lg = np.zeros(p, int); x = 1
    for e in range(p - 1):
        lg[x] = e; x = x * g % p
    S = np.array(G.P)[np.nonzero(mask)[0]]
    vals = []
    tris = [np.eye(3, dtype=int)]
    while len(tris) < ntri:
        Mx = np.array([rng.sample(range(p), 3) for _ in range(3)])
        if round(np.linalg.det(Mx)) % p:
            tris.append(Mx)
    for Mx in tris:
        Y = (S @ Mx.T) % p
        keep = (Y != 0).all(axis=1)
        Y = Y[keep]
        a = (lg[Y[:, 0]] - lg[Y[:, 2]]) % (p - 1); b = (lg[Y[:, 1]] - lg[Y[:, 2]]) % (p - 1)
        f = np.zeros((p - 1, p - 1)); np.add.at(f, (a, b), 1)
        E = (np.abs(np.fft.fft2(f)) ** 4).sum() / f.size
        vals.append(E / max(len(Y), 1) ** 2)
    return vals[0], max(vals[1:]) if len(vals) > 1 else None

_singer_cache = {}
def singer_order(G):
    p = G.p
    if p in _singer_cache: return _singer_cache[p]
    rng = random.Random(1)
    N = G.N
    while True:
        a, b, c = rng.randrange(p), rng.randrange(p), rng.randrange(1, p)
        Mx = np.array([[0, 0, c], [1, 0, a], [0, 1, b]])
        v = np.array([1, 0, 0]); pos = {}
        ok = True
        for k in range(N):
            w = tuple(int(t) for t in _norm(v, p))
            if w in pos: ok = False; break
            pos[w] = k; v = Mx @ v % p
        if ok and len(pos) == N:
            order = np.array([pos[tuple(P)] for P in G.P])
            _singer_cache[p] = order
            return order

def _norm(v, p):
    v = [int(t) % p for t in v]
    c = v[2] if v[2] else (v[0] if v[0] else v[1])
    i = pow(c, -1, p); return [t * i % p for t in v]

def singer_energy(G, mask):
    order = singer_order(G)
    f = np.zeros(G.N); f[order[np.nonzero(mask)[0]]] = 1
    E = (np.abs(np.fft.fft(f)) ** 4).sum() / G.N
    return E / mask.sum() ** 2

def mono_eval(G, S, D):
    F = G.F
    pw = np.zeros((G.q, D + 1), int)
    for x in range(G.q):
        r = 1
        for e in range(D + 1):
            pw[x, e] = r; r = int(F.mul[r, x])
    cols = []
    for i in range(D + 1):
        for j in range(D + 1 - i):
            k = D - i - j
            cols.append(F.mul[F.mul[pw[S[:, 0], i], pw[S[:, 1], j]], pw[S[:, 2], k]])
    return np.array(cols).T

def rank_gf(G, M):
    F = G.F; M = M.copy(); r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0: continue
        pr = r + piv[0]
        M[[r, pr]] = M[[pr, r]]
        M[r] = F.mul[F.inv[M[r, c]], M[r]]
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        if len(nz):
            fac = F.neg[M[nz, c]]
            M[nz] = F.add[M[nz], F.mul[fac[:, None], M[r][None, :]]]
        r += 1
        if r == rows: break
    return r

def hilbert(G, mask, Ds):
    S = G.Parr[np.nonzero(mask)[0]]
    out = {}
    for D in Ds:
        m = comb(D + 2, 2)
        if m > len(S): break
        out[D] = m - rank_gf(G, mono_eval(G, S, D))   # dimension of degree-D forms vanishing on S
    return out

def conic_rich(G, mask, trials, rng, D=2):
    S = G.Parr[np.nonzero(mask)[0]]
    E = mono_eval(G, S, D)
    m = comb(D + 2, 2)
    if m - 1 > len(S): return (-1, -1)
    res = []
    for _ in range(trials):
        I = rng.sample(range(len(S)), m - 1)
        sub = E[I]
        ns = nullvec(G, sub)
        if ns is None: continue
        val = G.F.add.take(0) if False else None
        acc = np.zeros(len(S), int)
        for c in range(m):
            acc = G.F.add[acc, G.F.mul[ns[c], E[:, c]]]
        res.append(int((acc == 0).sum()) - (m - 1))
    res = np.array(res)
    if len(res) == 0: return (-1, -1)
    return res.max(), res.mean()

def nullvec(G, M):
    F = G.F; M = M.copy(); rows, cols = M.shape; piv = []; r = 0
    for c in range(cols):
        pz = np.nonzero(M[r:, c])[0] if r < rows else []
        if len(pz) == 0: continue
        pr = r + pz[0]; M[[r, pr]] = M[[pr, r]]
        M[r] = F.mul[F.inv[M[r, c]], M[r]]
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        if len(nz): M[nz] = F.add[M[nz], F.mul[F.neg[M[nz, c]][:, None], M[r][None, :]]]
        piv.append(c); r += 1
    free = [c for c in range(cols) if c not in piv]
    if len(free) != 1: return None
    v = np.zeros(cols, int); f = free[0]; v[f] = 1
    for i, c in enumerate(piv):
        v[c] = F.neg[M[i, f]]
    return v

def harmonic_fraction(G, mask, loads, cap=200000):
    """fraction of 4-subsets of S on a line whose cross-ratio lies in the prime field GF(p)."""
    F = G.F; sub = set(range(G.p)) if G.h == 1 else set(int(x) for x in range(G.q) if F.pw(x, G.p) == x)
    tot = hit = 0
    for li in np.nonzero(loads >= 4)[0]:
        pts = [pi for pi in G.lines[li] if mask[pi]]
        # parametrise the line: pick two coordinates where points differ
        X = G.Parr[pts]
        for quad in itertools.combinations(range(len(pts)), 4):
            cr = cross_ratio(G, X[list(quad)])
            tot += 1; hit += cr in sub
            if tot >= cap: break
    return hit / max(tot, 1), tot

def cross_ratio(G, X):
    F = G.F
    def det2(a, b, i, j):
        return int(F.add[F.mul[a[i], b[j]], F.neg[F.mul[a[j], b[i]]]])
    # choose a coordinate pair giving a nondegenerate projection
    for i, j in ((0, 1), (0, 2), (1, 2)):
        d = [[det2(X[a], X[b], i, j) for b in range(4)] for a in range(4)]
        if d[0][2] and d[1][3] and d[0][3] and d[1][2]:
            num = int(F.mul[d[0][2], d[1][3]]); den = int(F.mul[d[0][3], d[1][2]])
            return int(F.mul[num, F.inv[den]])
    return -1

def build_set(G, spec, rng):
    F, q, p = G.F, G.q, G.p
    mask = np.zeros(G.N, dtype=np.int64)
    if spec == 'baer':
        sub = [x for x in range(q) if F.pw(x, round(q ** .5)) == x]
        for i, P in enumerate(G.P):
            if all(c in sub for c in P): mask[i] = 1
    elif spec == 'unital':
        r = round(q ** .5)
        for i, P in enumerate(G.P):
            s = 0
            for c in P: s = int(F.add[s, F.pw(c, r + 1)])
            if s == 0: mask[i] = 1
    elif spec == 'bf':
        for x in range(q):
            y = F.pw(x, p)
            mask[G.idx[(x, y, 1)]] = 1; mask[G.idx[(x, int(F.neg[y]), 1)]] = 1
        loads = mask[G.lines].sum(axis=1)
        zero = np.nonzero(loads == 0)[0]
        if len(zero):
            common = set(G.lines[zero[0]].tolist())
            for z in zero[1:]: common &= set(G.lines[z].tolist())
            if not common: raise SystemExit('bf: skew lines not concurrent (no blocking completion)')
            mask[min(common)] = 1
    elif spec.startswith('conics:'):
        k = int(spec.split(':')[1])
        for _ in range(k):
            while True:
                c = np.array([rng.randrange(q) for _ in range(6)])
                E = mono_eval(G, G.Parr, 2)
                acc = np.zeros(G.N, int)
                for t in range(6): acc = F.add[acc, F.mul[c[t], E[:, t]]]
                on = np.nonzero(acc == 0)[0]
                if len(on) == q + 1:
                    mask[on] = 1; break
    else:
        S = read_set(spec, p)
        for P in S: mask[G.idx[P]] = 1
    return mask

def report(G, mask, C, rng, tag, nchart, light=False):
    loads, hist, rat = stats_loads(G, mask, C)
    s = int(mask.sum()); mu = s * (G.q + 1) / G.N
    out = {'tag': tag, 's': s, 'mu': round(mu, 3), 'min': int(loads.min()), 'max': int(loads.max()),
           'n0': int((loads == 0).sum()), 'nbig': int((loads > C).sum()),
           'ratio_tj': {j: round(v, 3) for j, v in rat.items()}}
    tm, tmean = tau(G, mask, loads)
    out['tau_max/mean'] = round(float(tm), 2)
    am, amean = add_energy(G, mask, nchart, rng)
    out['E+ max,mean'] = (round(float(am), 3), round(float(amean), 3))
    if G.h == 1:
        mc, mr = mult_energy(G, mask, 30, rng)
        out['Ex coord,maxrand'] = (round(float(mc), 3), round(float(mr), 3))
        out['E_singer'] = round(float(singer_energy(G, mask)), 3)
    if not light:
        out['hilbert(dim forms vanishing)'] = hilbert(G, mask, [2, 3, 4, 6, 8, 10, 12])
        for D in (2, 3, 4, 6):
            out[f'deg{D} curve extra max,mean'] = tuple(round(float(x), 2) for x in conic_rich(G, mask, 200 if D < 6 else 60, rng, D))
        if G.h > 1:
            hf, tot = harmonic_fraction(G, mask, loads)
            out['harmonic frac'] = (round(hf, 3), tot)
    return out

if __name__ == '__main__':
    q, h, C, spec = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    nrand = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    rng = random.Random(int(sys.argv[6]) if len(sys.argv) > 6 else 7)
    G = Geo(q, h)
    nchart = 1200
    mask = build_set(G, spec, rng)
    print(report(G, mask, C, rng, spec.split('/')[-1], nchart), flush=True)
    s = int(mask.sum())
    for t in range(nrand):
        m = np.zeros(G.N, dtype=np.int64); m[rng.sample(range(G.N), s)] = 1
        print(report(G, m, C, rng, f'random#{t}', nchart, light=(t > 0)), flush=True)
