"""Shared helpers (W43-structured-alignment): PG(2,p) for a prime p, group closures in PGL(3,p) and PGL(2,p),
line-centred coordinates, defect polynomials, the exact cofactor-free alignment search of W40 (re-implemented),
the A2* bound, and set loading.

Conventions (as in W40).  For a line l and a point V of S on l: frame (R0, V, O) with R0 in l, R0 != V, O not in l.
Affine point a R0 + b V + O <-> (a, b); R_m = R0 + m V; the slope-m line through (a, b) has intercept c = b - m a.
k = C - 1; eps = (n - 1) mod k; E_m = prod_c (X - c)^eps; mu = ((n-1) + (k-1) eps)/k; rho_m = sum_c (mu - 1)_+."""
import os, sys, json, itertools, random
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.normpath(os.path.join(HERE, '..', '..'))      # notes/research
REPO = os.path.normpath(os.path.join(RES, '..', '..'))


def primes_between(a, b):
    return [n for n in range(max(a, 2), b + 1) if all(n % r for r in range(2, int(n ** .5) + 1))]


def inv(a, p):
    return pow(int(a) % p, p - 2, p)


def normalize(v, p):
    v = [int(x) % p for x in v]
    for x in reversed(v):
        if x:
            i = inv(x, p)
            return tuple(y * i % p for y in v)
    raise ValueError('zero vector')


class PG:
    def __init__(self, p):
        self.p = p
        pts = []
        for x in range(p):
            for y in range(p):
                pts.append((x, y, 1))
        for x in range(p):
            pts.append((x, 1, 0))
        pts.append((1, 0, 0))
        self.pts = pts
        self.N = len(pts)
        self.idx = {P: i for i, P in enumerate(pts)}
        self.P = np.array(pts, dtype=np.int64)

    def index(self, v):
        return self.idx[normalize(v, self.p)]

    def line_points(self, L):
        return np.nonzero((self.P @ np.array(L, dtype=np.int64)) % self.p == 0)[0]

    def loads(self, S):
        """loads of all lines (lines indexed like points, by the dual triple)."""
        return (((self.P[list(S)] @ self.P.T) % self.p) == 0).sum(0)


def read_coords(path, G):
    S = []
    for line in open(path):
        t = line.split('#')[0].split()
        if len(t) == 3:
            S.append(G.index([int(u) for u in t]))
    return sorted(set(S))


# ---------- matrices ----------
def mmul(A, B, p):
    return [[sum(A[i][t] * B[t][j] for t in range(len(B))) % p for j in range(len(B[0]))] for i in range(len(A))]


def pkey(M, p):
    f = [x % p for r in M for x in r]
    for a in f:
        if a:
            i = inv(a, p)
            return tuple(x * i % p for x in f)


def closure(gens, p, limit=200000):
    """all elements (projective, as matrices) of the group generated, or None if > limit."""
    n = len(gens[0])
    I = [[int(i == j) for j in range(n)] for i in range(n)]
    seen = {pkey(I, p): I}; frontier = [I]
    while frontier:
        nf = []
        for h in frontier:
            for g in gens:
                k = mmul(g, h, p); key = pkey(k, p)
                if key not in seen:
                    seen[key] = k; nf.append(k)
                    if len(seen) > limit:
                        return None
        frontier = nf
    return list(seen.values())


def adj3(M, p):
    """adjugate (= det * M^{-1}); lines (row vectors L) map as L -> L adj(M)."""
    C = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [k for k in range(3) if k != i]; c = [k for k in range(3) if k != j]
            m = M[r[0]][c[0]] * M[r[1]][c[1]] - M[r[0]][c[1]] * M[r[1]][c[0]]
            C[i][j] = (m if (i + j) % 2 == 0 else -m) % p
    return [[C[j][i] for j in range(3)] for i in range(3)]  # transpose of cofactor matrix


# ---------- pencils, defects ----------
def frame_inv(G, l, V):
    p = G.p
    pts = G.line_points(l)
    R0 = next(int(x) for x in pts if x != V)
    O = next(x for x in range(G.N) if (G.P[x] @ np.array(l)) % p)
    B = np.array([G.pts[R0], G.pts[V], G.pts[O]], dtype=np.int64).T
    # inverse mod p via adjugate
    Bl = B.tolist()
    det = int(round(np.linalg.det(B))) % p
    A = adj3(Bl, p)
    di = inv(det, p)
    return np.array([[A[i][j] * di % p for j in range(3)] for i in range(3)], dtype=np.int64)


def pencil_data(G, S, l, V, C):
    p = G.p
    Minv = frame_inv(G, l, V)
    X = (Minv @ G.P[list(S)].T % p).T
    onl = X[X[:, 2] == 0]; aff = X[X[:, 2] != 0]
    zi = np.array([inv(z, p) for z in aff[:, 2]], dtype=np.int64)
    a = aff[:, 0] * zi % p; b = aff[:, 1] * zi % p
    Sdirs = set(int(y * inv(x, p) % p) for x, y, _ in onl if x % p)
    n, clean = {}, {}
    for m in range(p):
        if m in Sdirs:
            continue
        c = (b - m * a) % p
        cnt = np.bincount(c, minlength=p)
        n[m] = cnt; clean[m] = bool(cnt.min() >= 1 and cnt.max() <= C)
    return dict(a=a, b=b, w=len(onl), e=len(aff) - p, n=n, clean=clean)


def poly_from_roots(roots, p):
    c = [1]
    for r in roots:
        nc = c + [0]
        for i in range(1, len(nc)):
            nc[i] = (nc[i] - r * c[i - 1]) % p
        c = nc
    return c


def defect(cnt, k, p):
    roots = []
    for c, nn in enumerate(cnt):
        roots += [c] * ((int(nn) - 1) % k)
    return roots


def rho(cnt, k):
    r = 0
    for nn in cnt:
        nn = int(nn); eps = (nn - 1) % k
        mu = ((nn - 1) + (k - 1) * eps) // k
        r += max(mu - 1, 0)
    return r


# ---------- exact alignment search (cofactor-free), as W40 s3_align.max_fit ----------
def lagrange_vals(xs, targets, p):
    L = []
    for t, xt in enumerate(xs):
        den = 1
        for u, xu in enumerate(xs):
            if u != t:
                den = den * (xt - xu) % p
        iden = inv(den, p)
        row = []
        for y in targets:
            num = 1
            for u, xu in enumerate(xs):
                if u != t:
                    num = num * (y - xu) % p
            row.append(num * iden % p)
        L.append(row)
    return np.array(L, dtype=np.int64)


def max_fit(items, i, dmax, p, floor=0, budget=None):
    """items: list of (m, coefvec). Largest subset whose level-j coefficients fit a polynomial of degree <= j in m
    for every j = i..dmax.  Exact (base (i+1)-subsets + recursion); budget = [remaining base trials] or None."""
    n = len(items)
    if i > dmax or n <= i + 1:
        return n, items
    best, bestset = i + 1, items[:i + 1]
    if n <= max(best, floor):
        return best, bestset
    ms = [m for m, _ in items]
    for base in itertools.combinations(range(n), i + 1):
        if budget is not None:
            budget[0] -= 1
            if budget[0] < 0:
                break
        xs = [ms[b] for b in base]
        L = lagrange_vals(xs, ms, p)
        val = np.zeros(n, dtype=np.int64)
        for t, b in enumerate(base):
            val = (val + L[t] * items[b][1][i]) % p
        mem = [items[j] for j in range(n) if val[j] == items[j][1][i] % p]
        if len(mem) > max(best, floor):
            sz, ss = max_fit(mem, i + 1, dmax, p, max(best, floor), budget)
            if sz > best:
                best, bestset = sz, ss
        if best == n:
            break
    return best, bestset


def a2star(p, e, k, d0, rhobar=0.0):
    """A2* bound (cofactor-free): |M'| <= h (p + e - h) / (e - rhobar), h = (e + (k-1) d0)/k; inf if vacuous."""
    h = (e + (k - 1) * d0) / k
    if e - rhobar <= 0 or h > p - 2:
        return float('inf')
    return h * (p + e - h) / (e - rhobar)
