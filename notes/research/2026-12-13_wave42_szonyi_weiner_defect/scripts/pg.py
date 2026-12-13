"""GF(q), q = p^r small, and PG(2,q) incidence.

Points are normalised triples (x,y,1), (x,1,0), (1,0,0); lines use the same normal form for their
coordinate vectors [a,b,c] (point (x,y,z) on line iff a x + b y + c z = 0).
Self-contained (written for this memo); conventions follow the wave-39 helpers.
"""
import itertools
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[4]   # .../erdos-1159


def factor(q):
    for p in range(2, q + 1):
        if q % p == 0:
            r, m = 0, q
            while m % p == 0:
                m //= p; r += 1
            assert m == 1, 'not a prime power'
            return p, r


def _polymulmod(a, b, red, p, r):
    pr = [0] * (2 * r - 1)
    for i in range(r):
        if a[i]:
            for j in range(r):
                pr[i + j] = (pr[i + j] + a[i] * b[j]) % p
    for k in range(2 * r - 2, r - 1, -1):      # x^r = sum red[i] x^i
        c = pr[k]
        if c:
            pr[k] = 0
            for i in range(r):
                pr[k - r + i] = (pr[k - r + i] + c * red[i]) % p
    return pr[:r]


class GF:
    def __init__(self, q):
        self.q = q
        p, r = factor(q)
        self.p, self.r = p, r
        if r == 1:
            self.add = np.add.outer(np.arange(q), np.arange(q)) % q
            self.mul = np.multiply.outer(np.arange(q), np.arange(q)) % q
        else:
            dig = lambda a: [(a // p ** i) % p for i in range(r)]
            und = lambda d: sum(d[i] * p ** i for i in range(r))
            D = [dig(a) for a in range(q)]
            # find red so that x has multiplicative order q-1 (primitive => field)
            for cand in itertools.product(range(p), repeat=r):
                red = list(cand)
                if red[0] == 0:
                    continue
                x = [0] * r; x[1 % r] = 1
                cur = [1] + [0] * (r - 1); order = None
                for k in range(1, q):
                    cur = _polymulmod(cur, x, red, p, r)
                    if cur == [1] + [0] * (r - 1):
                        order = k; break
                if order == q - 1:
                    break
            self.red = red
            self.add = np.array([[und([(u + v) % p for u, v in zip(D[a], D[b])]) for b in range(q)] for a in range(q)])
            self.mul = np.array([[und(_polymulmod(D[a], D[b], red, p, r)) for b in range(q)] for a in range(q)])
        for a in range(1, q):
            assert (self.mul[a] == 1).sum() == 1, 'not a field'
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.array([0] + [int(np.where(self.mul[a] == 1)[0][0]) for a in range(1, q)])

    def pw(self, a, e):
        res = 1
        for _ in range(e):
            res = int(self.mul[res, a])
        return res


class PG2:
    def __init__(self, q):
        self.F = F = GF(q)
        self.q = q
        pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
        self.pts = pts
        self.idx = {P: i for i, P in enumerate(pts)}
        self.N = N = len(pts)
        A, M = F.add, F.mul
        P = np.array(pts)
        inc = np.zeros((N, N), dtype=bool)      # inc[line, point]
        for j, (a, b, c) in enumerate(pts):
            v = A[A[M[a, P[:, 0]], M[b, P[:, 1]]], M[c, P[:, 2]]]
            inc[j] = (v == 0)
        assert (inc.sum(1) == q + 1).all() and (inc.sum(0) == q + 1).all()
        self.inc = inc
        self.lines = [np.nonzero(inc[j])[0] for j in range(N)]
        self.ptlines = [np.nonzero(inc[:, i])[0] for i in range(N)]

    def normalise(self, v):
        F = self.F; v = list(v)
        for k in (2, 1, 0):
            if v[k] != 0:
                iv = F.inv[v[k]]
                return tuple(int(F.mul[iv, x]) for x in v)
        raise ValueError(v)

    def index(self, v):
        return self.idx[self.normalise(v)]

    def indicator(self, S):
        x = np.zeros(self.N, dtype=bool); x[list(S)] = True
        return x

    def loads(self, S):
        return self.inc[:, self.indicator(S)].sum(1).astype(int)


def read_coords(path):
    out = []
    for ln in open(path):
        ln = ln.strip()
        if not ln or ln.startswith('#'):
            continue
        out.append(tuple(int(t) for t in ln.replace(',', ' ').split()[:3]))
    return out


def load_set(P, relpath):
    """relpath relative to the repository root (prime-field coordinate files)."""
    return sorted(P.index(v) for v in read_coords(REPO / relpath))
