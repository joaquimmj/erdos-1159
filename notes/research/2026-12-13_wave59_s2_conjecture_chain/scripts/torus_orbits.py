"""Orbit structure of H = H_{s,t}^{(e)} = {diag(a^s, a^t, 1) : a in (F_q^*)^e} on PG(2,q).

build(F, s, t, e) returns
  npo     : number of point orbits
  osize   : array of point-orbit sizes
  rows    : list of (orbit_ids, counts) for one representative line of every generic line orbit,
            followed by all non-generic lines (lines through a vertex of the triangle)
  ngen    : number of generic rows (the first ngen rows)
Points are normalised as (x, y, 1), (x, 1, 0), (1, 0, 0).
"""
import math
import numpy as np


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


class TorusOrbits:
    def __init__(self, F, s, t, e):
        q, n = F.q, F.n
        assert math.gcd(s, t) == 1 and n % e == 0
        self.F, self.s, self.t, self.e = F, s, t, e
        g, u, v = egcd(s, t)
        self.u, self.v = u, v
        self.gX = math.gcd(n, e * s)
        self.gY = math.gcd(n, e * t)
        self.gZ = math.gcd(n, e * abs(t - s))
        self.offX = n * e
        self.offY = self.offX + self.gX
        self.offZ = self.offY + self.gY
        self.v001 = self.offZ + self.gZ      # (0:0:1)
        self.v100 = self.v001 + 1            # (1:0:0)
        self.v010 = self.v001 + 2            # (0:1:0)
        self.npo = self.v001 + 3

    # orbit id of affine points (x, y, 1), vectorised
    def id_affine(self, x, y):
        F, n, e = self.F, self.F.n, self.e
        lx, ly = F.log[x], F.log[y]
        tor = ((self.t * lx - self.s * ly) % n) * e + ((self.u * lx + self.v * ly) % e)
        out = np.where((x != 0) & (y != 0), tor, 0)
        out = np.where((x != 0) & (y == 0), self.offX + lx % self.gX, out)
        out = np.where((x == 0) & (y != 0), self.offY + ly % self.gY, out)
        out = np.where((x == 0) & (y == 0), self.v001, out)
        return out

    # orbit id of points (x : 1 : 0)
    def id_inf(self, x):
        F = self.F
        lx = F.log[x]
        return np.where(x != 0, self.offZ + lx % self.gZ, self.v010)

    def orbit_sizes(self):
        F, q = self.F, self.F.q
        xs, ys = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
        ids = self.id_affine(xs.ravel(), ys.ravel())
        ids = np.concatenate([ids, self.id_inf(np.arange(q)), [self.v100]])
        return np.bincount(ids, minlength=self.npo)

    def rows(self):
        F, q, n, e = self.F, self.F.q, self.F.n, self.e
        # generic line orbits: lines A x + B y + z = 0, A, B != 0; same id formula on (log A, log B)
        I, J = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
        I, J = I.ravel(), J.ravel()
        lid = ((self.t * I - self.s * J) % n) * e + ((self.u * I + self.v * J) % e)
        _, first = np.unique(lid, return_index=True)
        A = F.exp[I[first]]
        B = F.exp[J[first]]
        X = np.arange(q)
        out = []
        chunk = max(1, 400000 // q)
        for c0 in range(0, len(A), chunk):
            a = A[c0:c0 + chunk, None]
            b = B[c0:c0 + chunk, None]
            Ax = F.mul(a, X[None, :])
            s1 = F.add[Ax, 1]
            y = F.mul(F.neg[s1], F.inv(b))
            ids = self.id_affine(np.broadcast_to(X, y.shape), y)
            xinf = F.mul(F.neg[b], F.inv(a))          # (-B/A : 1 : 0)
            idinf = self.id_inf(xinf)
            allids = np.concatenate([ids, idinf], axis=1)
            for row in allids:
                u, c = np.unique(row, return_counts=True)
                out.append((u, c))
        ngen = len(out)
        # non-generic lines
        def add_row(ids):
            u, c = np.unique(np.asarray(ids), return_counts=True)
            out.append((u, c))
        allx = np.arange(q)
        add_row(np.concatenate([self.id_affine(np.zeros(q, int), allx), [self.v010]]))   # x = 0
        add_row(np.concatenate([self.id_affine(allx, np.zeros(q, int)), [self.v100]]))   # y = 0
        add_row(np.concatenate([self.id_inf(allx), [self.v100]]))                        # z = 0
        for A_ in range(1, q):
            # y = -A x  (through (0:0:1)), point at infinity (-1/A : 1 : 0)
            y = F.mul(F.neg[A_], allx)
            add_row(np.concatenate([self.id_affine(allx, y), self.id_inf(np.array([F.neg[F.inv(A_)]]))]))
            # x = -1/A  (through (0:1:0))
            xc = np.full(q, F.neg[F.inv(A_)])
            add_row(np.concatenate([self.id_affine(xc, allx), [self.v010]]))
            # y = -1/A  (through (1:0:0))
            yc = np.full(q, F.neg[F.inv(A_)])
            add_row(np.concatenate([self.id_affine(allx, yc), [self.v100]]))
        return out, ngen


def width(n, s, t):
    """least t' over representations {0,s',t'} of the exponent class {0, ks, kt} (k a unit, shifts)."""
    best = None
    for k in range(1, n):
        if math.gcd(k, n) != 1:
            continue
        tri = [0, (k * s) % n, (k * t) % n]
        for z in tri:
            a, b = sorted(((x - z) % n) for x in tri if x != z or False)[0:3][1:] if False else sorted((x - z) % n for x in tri)[1:]
            if a == 0:
                continue
            cand = (b, a, k, z)
            if best is None or b < best[0]:
                best = cand
    return best


def tame_reps(n, s, t, p, tmax):
    """representations (s',t') with t' <= tmax and p not dividing s' t' (t'-s')."""
    reps = set()
    for k in range(1, n):
        if math.gcd(k, n) != 1:
            continue
        tri = [0, (k * s) % n, (k * t) % n]
        for z in tri:
            a, b = sorted((x - z) % n for x in tri)[1:]
            if a == 0 or b > tmax or math.gcd(a, b) != 1:
                continue
            if a % p and b % p and (b - a) % p:
                reps.add((a, b))
    return sorted(reps)
