"""PG(2,q) incidence for q = p or q = p^k (small), pure python.
points: list of normalised triples; lines: list of sorted point-index lists.
Also a Singer cycle (as a point permutation) found by search over GL(3,q)
companion matrices of primitive cubics (used for orbit aggregation)."""
import itertools


def _poly_irreducible(p, k):
    for c in itertools.product(range(p), repeat=k):
        f = list(c) + [1]
        if f[0] == 0:
            continue
        ok = True
        for d in range(1, k // 2 + 1):
            for g in itertools.product(range(p), repeat=d):
                gg = list(g) + [1]
                r = f[:]
                while len(r) >= len(gg):
                    lead = r[-1]
                    sh = len(r) - len(gg)
                    for i in range(len(gg)):
                        r[sh + i] = (r[sh + i] - lead * gg[i]) % p
                    r.pop()
                    while r and r[-1] == 0:
                        r.pop()
                if not r:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return f
    raise ValueError


class GF:
    def __init__(self, q):
        p = next(d for d in range(2, q + 1) if q % d == 0)
        k, t = 0, q
        while t > 1:
            assert t % p == 0
            t //= p
            k += 1
        self.q, self.p, self.k = q, p, k
        if k == 1:
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        else:
            f = _poly_irreducible(p, k)
            tovec = lambda a: [(a // p ** i) % p for i in range(k)]
            toint = lambda v: sum(v[i] * p ** i for i in range(k))
            self.add = [[toint([(x + y) % p for x, y in zip(tovec(a), tovec(b))])
                         for b in range(q)] for a in range(q)]

            def pmul(a, b):
                va, vb = tovec(a), tovec(b)
                r = [0] * (2 * k)
                for i in range(k):
                    for j in range(k):
                        r[i + j] = (r[i + j] + va[i] * vb[j]) % p
                for d in range(2 * k - 1, k - 1, -1):
                    c = r[d]
                    if c:
                        for i in range(k + 1):
                            r[d - k + i] = (r[d - k + i] - c * f[i]) % p
                return toint(r[:k])
            self.mul = [[pmul(a, b) for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]


def plane(q):
    F = GF(q)
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((a, b, 1))
    for a in range(q):
        pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    idx = {p: i for i, p in enumerate(pts)}

    def norm(v):
        for c in (2, 1, 0):
            if v[c]:
                iv = F.inv[v[c]]
                return tuple(F.mul[iv][x] for x in v)
        raise ValueError

    def dot(u, v):
        s = 0
        for a, b in zip(u, v):
            s = F.add[s][F.mul[a][b]]
        return s
    lines = []
    for l in pts:  # dual coordinates
        lines.append(sorted(i for i, p in enumerate(pts) if dot(l, p) == 0))
    return F, pts, idx, norm, lines


def singer_perm(q):
    """Point permutation of order N = q^2+q+1 acting regularly (Singer cycle)."""
    F, pts, idx, norm, lines = plane(q)
    N = len(pts)
    for c0, c1, c2 in itertools.product(range(q), repeat=3):
        if c0 == 0:
            continue
        # companion matrix of x^3 + c2 x^2 + c1 x + c0
        M = [[0, 0, F.neg[c0]], [1, 0, F.neg[c1]], [0, 1, F.neg[c2]]]

        def app(v):
            out = []
            for i in range(3):
                s = 0
                for j in range(3):
                    s = F.add[s][F.mul[M[i][j]][v[j]]]
                out.append(s)
            return norm(tuple(out))
        perm = [idx[app(p)] for p in pts]
        # order of perm on point 0
        x, o = 0, 0
        while True:
            x = perm[x]
            o += 1
            if x == 0:
                break
        if o == N:
            return perm
    raise ValueError


if __name__ == "__main__":
    for q in (3, 4, 5, 7, 9):
        F, pts, idx, norm, lines = plane(q)
        N = q * q + q + 1
        assert len(lines) == N and all(len(L) == q + 1 for L in lines)
        s = singer_perm(q)
        print(q, N, "ok")
