"""Finite fields GF(q) (q prime or q in {4,8,9,25,27}) and the planes AG(2,q), PG(2,q).

Points/lines are returned as lists of frozensets of point indices.
Also returns the translation (x,y)->(x+a,y) as a point permutation.
"""
import itertools

IRRED = {4: (2, [1, 1]), 8: (2, [1, 1, 0]), 9: (3, [2, 0]), 25: (5, [2, 0]), 27: (3, [1, 1, 0]),
         16: (2, [1, 1, 0, 0])}
# IRRED[q] = (p, c) meaning x^h = c0 + c1 x + ... (coefficients of the reduction), h = len(c)


class GF:
    def __init__(self, q):
        self.q = q
        if q in IRRED:
            p, c = IRRED[q]
            h = len(c)
        else:
            p, c, h = q, None, 1
        self.p, self.h = p, h
        self.elems = list(itertools.product(range(p), repeat=h))  # little-endian coeffs
        self.idx = {e: i for i, e in enumerate(self.elems)}
        n = q
        self.add = [[0] * n for _ in range(n)]
        self.mul = [[0] * n for _ in range(n)]
        for i, a in enumerate(self.elems):
            for j, b in enumerate(self.elems):
                self.add[i][j] = self.idx[tuple((x + y) % p for x, y in zip(a, b))]
                self.mul[i][j] = self.idx[self._mulpoly(a, b, c)]
        # check field: every nonzero has inverse
        for i in range(1, n):
            assert any(self.mul[i][j] == 1 for j in range(n)), "not a field"
        self.neg = [next(j for j in range(n) if self.add[i][j] == 0) for i in range(n)]
        self.inv = [None] + [next(j for j in range(n) if self.mul[i][j] == 1) for i in range(1, n)]

    def _mulpoly(self, a, b, c):
        p, h = self.p, self.h
        if h == 1:
            return ((a[0] * b[0]) % p,)
        prod = [0] * (2 * h - 1)
        for i in range(h):
            for j in range(h):
                prod[i + j] += a[i] * b[j]
        for d in range(2 * h - 2, h - 1, -1):
            co = prod[d]
            prod[d] = 0
            for k in range(h):
                prod[d - h + k] += co * c[k]
        return tuple(x % p for x in prod[:h])


def affine_plane(q):
    F = GF(q)
    pts = [(x, y) for x in range(q) for y in range(q)]
    pid = {pt: i for i, pt in enumerate(pts)}
    lines = []
    for m in range(q):
        for b in range(q):
            lines.append(frozenset(pid[(x, F.add[F.mul[m][x]][b])] for x in range(q)))
    for c in range(q):
        lines.append(frozenset(pid[(c, y)] for y in range(q)))
    def transl(a, b=0):
        return [pid[(F.add[x][a], F.add[y][b])] for (x, y) in pts]
    return F, pts, lines, transl


def projective_plane(q):
    F = GF(q)
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    pid = {pt: i for i, pt in enumerate(pts)}
    def normalize(v):
        for k in (2, 1, 0):
            if v[k] != 0:
                iv = F.inv[v[k]]
                return tuple(F.mul[iv][c] for c in v)
        raise ValueError
    lines = []
    for L in pts:  # dual coordinates
        S = []
        for i, P in enumerate(pts):
            s = 0
            for a, b in zip(L, P):
                s = F.add[s][F.mul[a][b]]
            if s == 0:
                S.append(i)
        lines.append(frozenset(S))
    def transl(a, b=0):
        out = []
        for (x, y, z) in pts:
            if z == 1:
                out.append(pid[(F.add[x][a], F.add[y][b], 1)])
            else:
                out.append(pid[(x, y, z)])
        return out
    return F, pts, lines, transl


if __name__ == "__main__":
    for q in (3, 4, 5, 7, 8, 9):
        F, P, L, t = projective_plane(q)
        assert len(P) == q * q + q + 1 and all(len(l) == q + 1 for l in L)
        for a, b in itertools.combinations(range(len(P)), 2):
            assert sum(1 for l in L if a in l and b in l) == 1
        F, P, L, t = affine_plane(q)
        assert all(len(l) == q for l in L) and len(L) == q * q + q
    print("planes ok")
