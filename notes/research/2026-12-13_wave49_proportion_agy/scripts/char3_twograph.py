"""Char-3 calibration (q = 9, 27): the two-graph S = {(x, x^3)} u {(x, nu x^3)} u {(0:1:0)}, nu a
non-square, is a (1..4)-set containing every point of the cuspidal cubic E: y z^2 = x^3.
Report loads, |S n E|, the line profile of A = S n E (T = #3-secants), and essential points
(points on a 1-line) inside and outside A.  """
import itertools
import random
from collections import Counter

import numpy as np

random.seed(49)

IRR = {9: (1, 0, 1), 27: (1, 2, 0, 1)}   # x^2+1 ; x^3+2x+1 (coefficients low->high)


class GF:
    def __init__(self, q):
        self.q = q
        r = {9: 2, 27: 3}[q]
        self.r = r
        poly = IRR[q]
        el = list(itertools.product(range(3), repeat=r))  # low->high coefficients
        self.el = el
        self.id = {e: i for i, e in enumerate(el)}

        def mul(a, b):
            prod = [0] * (2 * r - 1)
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    prod[i + j] = (prod[i + j] + x * y) % 3
            for d in range(2 * r - 2, r - 1, -1):
                c = prod[d]
                if c:
                    for k in range(r + 1):
                        prod[d - r + k] = (prod[d - r + k] - c * poly[k]) % 3
            return tuple(prod[:r])
        self.M = np.array([[self.id[mul(a, b)] for b in el] for a in el], dtype=np.int64)
        self.A = np.array([[self.id[tuple((x + y) % 3 for x, y in zip(a, b))] for b in el] for a in el], dtype=np.int64)
        self.N = np.array([self.id[tuple((-x) % 3 for x in a)] for a in el], dtype=np.int64)
        self.inv = [0] * q
        one = self.id[(1,) + (0,) * (r - 1)]
        self.one = one
        for a in range(1, q):
            self.inv[a] = int(np.where(self.M[a] == one)[0][0])

    def add(self, a, b): return int(self.A[a, b])
    def mul(self, a, b): return int(self.M[a, b])
    def neg(self, a): return int(self.N[a])
    def pw(self, a, e):
        r = self.one
        for _ in range(e):
            r = self.mul(r, a)
        return r


def plane(F):
    q = F.q
    P = [(F.one, y, z) for y in range(q) for z in range(q)] + [(0, F.one, z) for z in range(q)] + [(0, 0, F.one)]
    idx = {pt: i for i, pt in enumerate(P)}
    n = len(P)
    M = np.zeros((n, n), dtype=np.int8)
    for i, l in enumerate(P):
        for j, x in enumerate(P):
            s = F.add(F.add(F.mul(l[0], x[0]), F.mul(l[1], x[1])), F.mul(l[2], x[2]))
            if s == 0:
                M[i, j] = 1
    return P, idx, M


def normp(F, v):
    for c in v:
        if c:
            ic = F.inv[c]
            return tuple(F.mul(ic, x) for x in v)


def analyse(q):
    F = GF(q)
    P, idx, M = plane(F)
    squares = {F.mul(x, x) for x in range(1, q)}
    nu = next(x for x in range(1, q) if x not in squares)
    S = set()
    for x in range(q):
        c = F.pw(x, 3)
        for k in (F.one, nu):
            S.add(normp(F, (x, F.mul(k, c), F.one)))
    S.add((0, F.one, 0))
    # store points normalised as in P: (x,y,1) -> normalise to first nonzero = 1
    S = {normp(F, s) for s in S}
    v = np.zeros(len(P), dtype=np.int64)
    for s in S:
        v[idx[s]] = 1
    L = M.astype(np.int64) @ v
    E = [pt for pt in P if F.add(F.mul(pt[1], F.mul(pt[2], pt[2])), F.neg(F.pw(pt[0], 3))) == 0]
    A = [pt for pt in E if pt in S]
    vA = np.zeros(len(P), dtype=np.int64)
    for s in A:
        vA[idx[s]] = 1
    LA = M.astype(np.int64) @ vA
    one = (L == 1)
    ess = {s: int(np.sum(one & (M[:, idx[s]] == 1))) for s in S}
    eA = [ess[s] for s in A]
    eB = [ess[s] for s in S if s not in set(A)]
    print('q=%d nu=%d |S|=%d loads %d..%d |E(F_q)|=%d |A|=%d  A-line profile %s' % (
        q, nu, len(S), L.min(), L.max(), len(E), len(A), dict(sorted(Counter(LA.tolist()).items()))))
    print('   essential: in A %d/%d (tangents mean %.2f min %d), outside A %d/%d (mean %.2f min %d)' % (
        sum(1 for e in eA if e), len(eA), np.mean(eA), min(eA), sum(1 for e in eB if e), len(eB), np.mean(eB), min(eB)))
    return F, P, idx, M, S


if __name__ == '__main__':
    for q in (9, 27):
        analyse(q)
