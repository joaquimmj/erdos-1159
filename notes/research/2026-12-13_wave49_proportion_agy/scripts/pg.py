"""Small PG(2,p) toolkit (p prime) for the wave-49 proportion study.
Points are normalised triples (x,y,z); lines are normalised coefficient triples.
Pure Python + numpy, no external data.  Run from scripts/."""
import itertools
import os
import random

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))


def norm(v, p):
    v = [c % p for c in v]
    for c in v:
        if c:
            inv = pow(c, p - 2, p)
            return tuple((x * inv) % p for x in v)
    raise ValueError('zero vector')


def points(p):
    P = [(1, y, z) for y in range(p) for z in range(p)]
    P += [(0, 1, z) for z in range(p)]
    P.append((0, 0, 1))
    return P


def cross(a, b, p):
    return norm((a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]), p)


def incidence(p):
    """returns (pts, index, M) with M a 0/1 numpy matrix lines x points (lines indexed like points)."""
    P = points(p)
    idx = {pt: i for i, pt in enumerate(P)}
    A = np.array(P, dtype=np.int64)
    M = ((A @ A.T) % p == 0).astype(np.int8)  # line with coeffs P[i] through point P[j]
    return P, idx, M


def loads(S, p, inc=None):
    P, idx, M = inc or incidence(p)
    v = np.zeros(len(P), dtype=np.int64)
    for s in S:
        v[idx[norm(s, p)]] = 1
    return M.astype(np.int64) @ v


def read_set(path, p):
    S = []
    for line in open(path):
        t = line.split()
        if len(t) >= 3 and not line.lstrip().startswith("#"):
            S.append(norm([int(c) for c in t[:3]], p))
    return S


def essential(S, p, inc=None):
    """points of S lying on at least one line of load exactly 1, with the number of such lines."""
    P, idx, M = inc or incidence(p)
    L = loads(S, p, (P, idx, M))
    one = (L == 1)
    out = {}
    for s in S:
        j = idx[s]
        out[s] = int(np.sum(one & (M[:, j] == 1)))
    return out


class Cubic:
    """plane cubic F over F_p, given by a python function and its gradient."""

    def __init__(self, p, F, grad, name=''):
        self.p, self.F, self.grad, self.name = p, F, grad, name
        self.pts = [pt for pt in points(p) if F(*pt) % p == 0]
        self.smooth = [pt for pt in self.pts if any(g % p for g in grad(*pt))]
        self.sing = [pt for pt in self.pts if not any(g % p for g in grad(*pt))]
        self.idx = {pt: i for i, pt in enumerate(self.smooth)}
        self._lines = None

    def on_line(self, l):
        p = self.p
        return [q for q in self.smooth if (l[0] * q[0] + l[1] * q[1] + l[2] * q[2]) % p == 0]

    def tangent(self, P):
        return norm(self.grad(*P), self.p)

    def third(self, P, Q):
        """third intersection (with multiplicity) of the line PQ (tangent if P == Q) with E;
        None if it is the singular point."""
        p = self.p
        if P == Q:
            l = self.tangent(P)
            on = [x for x in self.on_line(l) if x != P]
            if not on:
                return P if not self._through_sing(l) else None  # flex
            return on[0]
        l = cross(P, Q, p)
        on = [x for x in self.on_line(l) if x != P and x != Q]
        if on:
            return on[0]
        if self._through_sing(l):
            return None
        if self.tangent(P) == l:
            return P
        if self.tangent(Q) == l:
            return Q
        raise RuntimeError('no third point')

    def _through_sing(self, l):
        p = self.p
        return any((l[0] * q[0] + l[1] * q[1] + l[2] * q[2]) % p == 0 for q in self.sing)

    def group(self, O):
        """addition table on smooth points, origin O (any smooth point): P+Q = O*(P*Q)."""
        n = len(self.smooth)
        star = {}
        for i, P in enumerate(self.smooth):
            for Q in self.smooth[i:]:
                r = self.third(P, Q)
                star[(P, Q)] = star[(Q, P)] = r
        add = np.zeros((n, n), dtype=np.int64)
        for i, P in enumerate(self.smooth):
            for j, Q in enumerate(self.smooth):
                add[i, j] = self.idx[star[(O, star[(P, Q)])]]
        return add


def group_structure(add, o):
    """orders of elements and invariant factors of a finite abelian group given by its table."""
    n = add.shape[0]
    order = []
    for i in range(n):
        k, x = 1, i
        while x != o:
            x = add[x, i]
            k += 1
        order.append(k)
    return order


def collinear_triples(Aidx, cubic):
    """number of lines meeting the point set A (subset of E) in exactly k points, k=0..3,
    and T(A) = number of lines with 3 distinct points of A."""
    p = cubic.p
    Aset = set(Aidx)
    cnt = {}
    seen = set()
    A = list(Aset)
    T = 0
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            l = cross(A[i], A[j], p)
            if l in seen:
                continue
            seen.add(l)
            k = sum(1 for x in cubic.on_line(l) if x in Aset)
            cnt[k] = cnt.get(k, 0) + 1
    return cnt
