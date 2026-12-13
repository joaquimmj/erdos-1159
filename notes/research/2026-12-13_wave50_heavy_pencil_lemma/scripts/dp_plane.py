"""Self-contained GF(q) and PG(2,q) for the deepen step (W50-heavy-pencil-lemma, deepen).

GF(p): integers mod p.  GF(9) = F_3[i]/(i^2+1), GF(27) = F_3[t]/(t^3-t-1) (both checked to be fields
at construction).  Points and lines: triples normalised with the first nonzero coordinate = 1;
incidence by dot product.  Independent of hpl.py.
"""
import itertools

MODULI = {9: (3, [1, 0, 1]), 27: (3, [2, 2, 0, 1]), 25: (5, [2, 0, 1]), 49: (7, [1, 0, 1])}
# poly coefficients low -> high: 9: i^2+1 ; 27: t^3 + 2t + 2 = t^3 - t - 1 ; 25: x^2+2 ; 49: x^2+1


class Field:
    def __init__(self, q):
        self.q = q
        if q in MODULI:
            p, f = MODULI[q]
            r = len(f) - 1
        else:
            p, f, r = q, None, 1
            assert all(q % d for d in range(2, int(q ** 0.5) + 1)), 'q must be prime or in MODULI'
        self.p, self.r = p, r
        els = list(itertools.product(range(p), repeat=r))  # little-endian digit tuples
        idx = {e: i for i, e in enumerate(els)}

        def mul(a, b):
            prod = [0] * (2 * r - 1)
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    prod[i + j] = (prod[i + j] + x * y) % p
            for k in range(2 * r - 2, r - 1, -1):
                c = prod[k]
                if c:
                    for i in range(r):
                        prod[k - r + i] = (prod[k - r + i] - c * f[i]) % p
                    prod[k] = 0
            return tuple(prod[:r])
        self.add = [[idx[tuple((x + y) % p for x, y in zip(a, b))] for b in els] for a in els]
        self.mul = [[idx[mul(a, b)] for b in els] for a in els]
        # field check: every nonzero element invertible
        for a in range(1, q):
            assert sum(1 for b in range(q) if self.mul[a][b] == 1) == 1, 'not a field'
        self.inv = [0] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]

    def dot(self, u, v):
        s = 0
        for a, b in zip(u, v):
            s = self.add[s][self.mul[a][b]]
        return s


class Plane:
    def __init__(self, q):
        F = self.F = Field(q)
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((1, x, y))
        for y in range(q):
            pts.append((0, 1, y))
        pts.append((0, 0, 1))
        self.pts = pts
        self.lines = list(pts)
        self.pidx = {P: i for i, P in enumerate(pts)}
        self.on = [[i for i, P in enumerate(pts) if F.dot(L, P) == 0] for L in self.lines]
        self.thru = [[] for _ in pts]
        for j, l in enumerate(self.on):
            for i in l:
                self.thru[i].append(j)
        assert all(len(l) == q + 1 for l in self.on) and all(len(t) == q + 1 for t in self.thru)

    def norm(self, v):
        F = self.F
        for c in v:
            if c:
                ic = F.inv[c]
                return tuple(F.mul[ic][x] for x in v)
        raise ValueError
