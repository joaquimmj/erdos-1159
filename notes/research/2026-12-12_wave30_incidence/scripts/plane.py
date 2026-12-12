"""PG(2,q) for q = p (prime) or q = 3^r (r = 2..5), with line->point lists.

Elements of GF(q) are ints 0..q-1.  For q = 3^r they are base-3 digit vectors (polynomial
coefficients modulo a fixed irreducible polynomial).  Points and lines share one normalisation:
(x, y, 1), (x, 1, 0), (1, 0, 0).  Point P lies on line L iff P.L = 0, so the list of lines through
point i equals the list of points on line i (same index set): LP serves as both.
"""
import numpy as np

IRRED = {2: [2, 2, 1], 3: [1, 2, 0, 1], 4: [2, 0, 0, 1, 1], 5: [1, 2, 0, 0, 0, 1]}  # low degree first


class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        if r == 1:
            a = np.arange(q)
            self.add = (a[:, None] + a[None, :]) % p
            self.mul = (a[:, None] * a[None, :]) % p
        else:
            assert p == 3
            dig = np.array([[(x // 3 ** i) % 3 for i in range(r)] for x in range(q)])
            w = 3 ** np.arange(r)
            self.add = (((dig[:, None, :] + dig[None, :, :]) % 3) * w).sum(-1)
            mod = IRRED[r]
            # multiplication by polynomial arithmetic
            def pm(a, b):
                prod = [0] * (2 * r - 1)
                for i in range(r):
                    if dig[a][i]:
                        for j in range(r):
                            prod[i + j] = (prod[i + j] + dig[a][i] * dig[b][j]) % 3
                for k in range(2 * r - 2, r - 1, -1):
                    c = prod[k]
                    if c:
                        for i in range(r + 1):
                            prod[k - r + i] = (prod[k - r + i] - c * mod[i]) % 3
                return sum(c * 3 ** i for i, c in enumerate(prod[:r]))
            self.mul = np.zeros((q, q), dtype=np.int64)
            for a in range(q):
                for b in range(a, q):
                    self.mul[a, b] = self.mul[b, a] = pm(a, b)
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            w = np.where(self.mul[a] == 1)[0]
            assert len(w) == 1, 'not a field'
            self.inv[a] = w[0]

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r, a]
        return int(r)


class Plane:
    def __init__(self, F):
        self.F = F
        q = F.q
        self.q = q
        self.n = q * q + q + 1
        # index: (x,y,1) -> x*q+y ; (x,1,0) -> q*q+x ; (1,0,0) -> q*q+q
        self.LP = self._build()

    def idx(self, v):
        x, y, z = (int(t) for t in v)
        F, q = self.F, self.q
        if z:
            iz = F.inv[z]
            return int(F.mul[x, iz]) * q + int(F.mul[y, iz])
        if y:
            return q * q + int(F.mul[x, F.inv[y]])
        return q * q + q

    def coords(self, i):
        q = self.q
        if i < q * q:
            return (i // q, i % q, 1)
        if i < q * q + q:
            return (i - q * q, 1, 0)
        return (1, 0, 0)

    def _build(self):
        F, q = self.F, self.q
        LP = np.zeros((self.n, q + 1), dtype=np.int64)
        xs = np.arange(q)
        for L in range(self.n):
            a, b, c = self.coords(L)
            if b:  # y = -(a x + c)/b on affine part; ideal point (b, -a, 0)
                ib = F.inv[b]
                ys = F.mul[F.neg[F.add[F.mul[a, xs], c]], ib]
                aff = xs * q + ys
                # ideal point (x,y,0) with a x + b y = 0: (1, -a/b, 0) or if a=0 -> (1,0,0)
                if a:
                    m = F.mul[F.neg[a], ib]  # y/x
                    ideal = q * q + int(F.inv[m])  # (1/m, 1, 0)
                else:
                    ideal = q * q + q
                LP[L, :q] = aff
                LP[L, q] = ideal
            elif a:  # x = -c/a ; ideal point (0,1,0)
                x0 = int(F.mul[F.neg[c], F.inv[a]])
                LP[L, :q] = x0 * q + xs
                LP[L, q] = q * q + 0
            else:  # line at infinity z = 0
                LP[L, :q] = q * q + xs
                LP[L, q] = q * q + q
        return LP

    def loads(self, ind):
        """ind: 0/1 (or integer) array on points -> loads on lines."""
        return ind[self.LP].sum(axis=1)


def read_witness(path, Pl):
    S = set()
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        v = [int(t) % Pl.q for t in line.split()[:3]]
        S.add(Pl.idx(v))
    return sorted(S)


def two_graph(Pl):
    """{(x,x^3)} u {(x,-x^3)} u {(0:1:0)}; a (1..4)-set for q = 3^r, r odd."""
    F, q = Pl.F, Pl.q
    S = {q * q}  # (0,1,0)
    for x in range(q):
        y = F.pw(x, 3)
        S.add(x * q + y)
        S.add(x * q + int(F.neg[y]))
    return sorted(S)


def baer(Pl):
    F, q = Pl.F, Pl.q
    import itertools
    sub = [a for a in range(q) if F.pw(a, 3) == a]
    return sorted({Pl.idx(v) for v in itertools.product(sub, repeat=3) if any(v)})


def hermitian(Pl):
    F, q = Pl.F, Pl.q
    e = int(round(q ** 0.5)) + 1
    S = []
    for i in range(Pl.n):
        a, b, c = Pl.coords(i)
        if F.add[F.add[F.pw(a, e), F.pw(b, e)], F.pw(c, e)] == 0:
            S.append(i)
    return S


if __name__ == '__main__':
    # self-test: every line has q+1 distinct points, two lines meet in exactly one point
    for (p, r) in [(7, 1), (3, 2), (3, 3)]:
        F = GF(p, r); Pl = Plane(F)
        assert all(len(set(row)) == Pl.q + 1 for row in Pl.LP)
        rng = np.random.default_rng(1)
        for _ in range(300):
            i, j = rng.choice(Pl.n, 2, replace=False)
            assert len(set(Pl.LP[i]) & set(Pl.LP[j])) == 1
        # symmetric incidence: P on L iff L on P (same index sets)
        for _ in range(300):
            i = int(rng.integers(Pl.n)); j = int(Pl.LP[i][int(rng.integers(Pl.q + 1))])
            assert i in set(Pl.LP[j])
        print('ok', Pl.q)
    for r in (2, 3):
        Pl = Plane(GF(3, r))
        for name, f in [('baer', baer), ('herm', hermitian), ('twograph', two_graph)]:
            if r == 3 and name != 'twograph':
                continue
            S = f(Pl); ind = np.zeros(Pl.n, int); ind[S] = 1; ld = Pl.loads(ind)
            print(Pl.q, name, len(S), ld.min(), ld.max())
