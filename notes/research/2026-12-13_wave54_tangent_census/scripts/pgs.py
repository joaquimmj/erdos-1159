"""Sparse PG(2,p) toolkit (p prime) for wave 52.  Points and lines are normalised triples
(first nonzero coordinate = 1) and are indexed by the same map
  (1,y,z) -> y*p+z,  (0,1,z) -> p*p+z,  (0,0,1) -> p*p+p.
Only the lines through the points of a given set are ever materialised, so p ~ 1300 is fine.
Pure Python + numpy.  Run from scripts/."""
import os
import re
import random

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))


def inv_table(p):
    t = np.zeros(p, dtype=np.int64)
    for a in range(1, p):
        t[a] = pow(a, p - 2, p)
    return t


class Plane:
    def __init__(self, p):
        self.p = p
        self.N = p * p + p + 1
        self.inv = inv_table(p)
        self._cache = {}

    def normv(self, V):
        """normalise an (n,3) int array row-wise; returns the normalised array."""
        p = self.p
        V = np.mod(V, p)
        nz0 = V[:, 0] != 0
        nz1 = (~nz0) & (V[:, 1] != 0)
        lead = np.where(nz0, V[:, 0], np.where(nz1, V[:, 1], V[:, 2]))
        return (V * self.inv[lead][:, None]) % p

    def index(self, V):
        """index of normalised rows."""
        p = self.p
        return np.where(V[:, 0] == 1, V[:, 1] * p + V[:, 2],
                        np.where(V[:, 1] == 1, p * p + V[:, 2], p * p + p))

    def idx(self, v):
        return int(self.index(self.normv(np.array([v], dtype=np.int64)))[0])

    def unindex(self, i):
        p = self.p
        if i < p * p:
            return (1, i // p, i % p)
        if i < p * p + p:
            return (0, 1, i - p * p)
        return (0, 0, 1)

    def lines_through(self, s):
        """indices of the p+1 lines through the point s (a normalised triple)."""
        s = tuple(int(c) % self.p for c in s)
        if s in self._cache:
            return self._cache[s]
        p = self.p
        x, y, z = s
        if z:
            u, v = (z, 0, -x), (0, z, -y)
        elif y:
            u, v = (y, -x, 0), (0, 0, 1)
        else:
            u, v = (0, 1, 0), (0, 0, 1)
        lam = np.arange(p, dtype=np.int64)[:, None]
        V = np.vstack([np.array(u, dtype=np.int64)[None, :] + lam * np.array(v, dtype=np.int64)[None, :],
                       np.array([v], dtype=np.int64)])
        r = self.index(self.normv(V))
        if len(self._cache) < 40000:
            self._cache[s] = r
        return r

    def points_on_line(self, l):
        """the p+1 points of the line with coefficient triple l (indices)."""
        return self.lines_through(l)  # duality: same formula

    def loads(self, S):
        L = np.zeros(self.N, dtype=np.int32)
        for s in S:
            L[self.lines_through(s)] += 1
        return L

    def tangent_degrees(self, S, L=None):
        if L is None:
            L = self.loads(S)
        return np.array([int(np.sum(L[self.lines_through(s)] == 1)) for s in S]), L


def norm_pt(v, p):
    v = [int(c) % p for c in v]
    for c in v:
        if c:
            iv = pow(c, p - 2, p)
            return tuple((a * iv) % p for a in v)
    raise ValueError


def read_set(path, p):
    S = []
    for line in open(path):
        if line.lstrip().startswith('#'):
            continue
        t = re.split(r'[\s,;()]+', line.strip())
        t = [x for x in t if x not in ('',)]
        if len(t) >= 3:
            try:
                S.append(norm_pt([int(c) for c in t[:3]], p))
            except ValueError:
                return None
    S = sorted(set(S))
    return S


def rand_g(p, rng):
    while True:
        g = np.array([[rng.randrange(p) for _ in range(3)] for _ in range(3)], dtype=np.int64)
        d = (g[0, 0] * (g[1, 1] * g[2, 2] - g[1, 2] * g[2, 1]) - g[0, 1] * (g[1, 0] * g[2, 2] - g[1, 2] * g[2, 0])
             + g[0, 2] * (g[1, 0] * g[2, 1] - g[1, 1] * g[2, 0])) % p
        if d:
            return g


def apply(g, S, p):
    A = (np.array(S, dtype=np.int64) @ g.T) % p
    return [norm_pt(r, p) for r in A]


# ---------------- cubics ----------------
def weierstrass_points(p, a, b):
    """smooth points of y^2 z = x^3 + a x z^2 + b z^3 (projective), or None if singular."""
    if (4 * a ** 3 + 27 * b * b) % p == 0:
        return None
    sq = {}
    for y in range(p):
        sq.setdefault(y * y % p, []).append(y)
    P = [(0, 1, 0)]
    for x in range(p):
        r = (x ** 3 + a * x + b) % p
        for y in sq.get(r, []):
            P.append(norm_pt((x, y, 1), p))
    return P


def fermat_points(p):
    """points of x^3+y^3+z^3 = 0."""
    cub = {}
    for z in range(p):
        cub.setdefault(z ** 3 % p, []).append(z)
    P = set()
    for x in range(p):
        for (a, b) in [(1, x), (0, 1)]:
            pass
    for (a, b) in [(1, x) for x in range(p)] + [(0, 1)]:
        r = (-(a ** 3 + b ** 3)) % p
        for z in cub.get(r, []):
            P.add(norm_pt((a, b, z), p))
    # points with x=y=0 impossible (z=0)
    return sorted(P)


def random_smooth_cubic(p, rng):
    while True:
        a, b = rng.randrange(p), rng.randrange(p)
        P = weierstrass_points(p, a, b)
        if P is not None:
            return (a, b), P


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
