"""Finite fields GF(p^r) on numpy arrays, and PG(2,q) helpers (points/lines as index 0..q^2+q).

Index convention for a normalised triple (last nonzero coordinate = 1):
  (x, y, 1) -> x*q + y ;  (x, 1, 0) -> q*q + x ;  (1, 0, 0) -> q*q + q.
"""
import itertools
import numpy as np


class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        self.prime = (r == 1)
        if self.prime:
            self.invt = np.zeros(q, dtype=np.int64)
            for a in range(1, q):
                self.invt[a] = pow(a, -1, p)
        else:
            dig = np.array([[(e // p ** k) % p for k in range(r)] for e in range(q)])
            w = np.array([p ** k for k in range(r)])
            self.addt = np.array([((dig[a] + dig) % p) @ w for a in range(q)])
            self.negt = ((-dig) % p) @ w
            exp = None
            for tail in itertools.product(range(p), repeat=r):
                if tail[0] == 0:
                    continue
                cur = [1] + [0] * (r - 1)
                seen = []
                for _ in range(q - 1):
                    seen.append(sum(c * p ** k for k, c in enumerate(cur)))
                    nxt = [0] + cur
                    c = nxt[r]
                    nxt = nxt[:r]
                    if c:
                        nxt = [(nxt[k] - c * tail[k]) % p for k in range(r)]
                    cur = nxt
                if len(set(seen)) == q - 1:
                    exp = seen
                    break
            log = np.zeros(q, dtype=np.int64)
            for k, e in enumerate(exp):
                log[e] = k
            self.mult = np.zeros((q, q), dtype=np.int64)
            ex = np.array(exp + exp)
            for a in range(1, q):
                self.mult[a, 1:] = ex[log[a] + log[1:]]
            self.invt = np.zeros(q, dtype=np.int64)
            for a in range(1, q):
                self.invt[a] = ex[(q - 1 - log[a]) % (q - 1)]

    def add(self, a, b):
        return (a + b) % self.p if self.prime else self.addt[a, b]

    def neg(self, a):
        return (-a) % self.p if self.prime else self.negt[a]

    def mul(self, a, b):
        return (a * b) % self.p if self.prime else self.mult[a, b]

    def inv(self, a):
        return self.invt[a]

    def pw(self, a, n):
        res, b = 1, int(a)
        while n:
            if n & 1:
                res = int(self.mul(res, b))
            b = int(self.mul(b, b))
            n >>= 1
        return res

    def dot(self, A, B):
        """A: (..., 3), B: (..., 3) broadcastable -> dot product in the field."""
        t = self.add(self.mul(A[..., 0], B[..., 0]), self.mul(A[..., 1], B[..., 1]))
        return self.add(t, self.mul(A[..., 2], B[..., 2]))


def all_points(F):
    q = F.q
    a = np.arange(q)
    X, Y = np.meshgrid(a, a, indexing='ij')
    aff = np.stack([X.ravel(), Y.ravel(), np.ones(q * q, dtype=np.int64)], axis=1)
    inf = np.stack([a, np.ones(q, dtype=np.int64), np.zeros(q, dtype=np.int64)], axis=1)
    return np.concatenate([aff, inf, np.array([[1, 0, 0]])]).astype(np.int64)


def index_of(F, V):
    """V: (n,3) array of nonzero vectors -> projective index."""
    q = F.q
    x, y, z = V[:, 0], V[:, 1], V[:, 2]
    out = np.full(len(V), q * q + q, dtype=np.int64)
    mz = z != 0
    iz = F.inv(z[mz])
    out[mz] = F.mul(x[mz], iz) * q + F.mul(y[mz], iz)
    my = (~mz) & (y != 0)
    out[my] = q * q + F.mul(x[my], F.inv(y[my]))
    return out


def loads(F, P, chunk=None):
    """loads of all lines (in all_points order, used as line coordinates) for point array P (s,3)."""
    L = all_points(F)
    N = len(L)
    if chunk is None:
        chunk = max(1, 4_000_000 // max(1, len(P)))
    out = np.zeros(N, dtype=np.int64)
    for i in range(0, N, chunk):
        v = F.dot(L[i:i + chunk, None, :], P[None, :, :])
        out[i:i + chunk] = (v == 0).sum(axis=1)
    return out


def points_on(F, Ls):
    """Ls: (m,3) line coordinates -> (m, q+1) array of point indices on each line."""
    q = F.q
    m = len(Ls)
    a, b, c = Ls[:, 0], Ls[:, 1], Ls[:, 2]
    A = np.zeros((m, 3), dtype=np.int64)
    B = np.zeros((m, 3), dtype=np.int64)
    m2 = c != 0
    ic = F.inv(c[m2])
    A[m2, 0] = 1; A[m2, 2] = F.neg(F.mul(a[m2], ic))
    B[m2, 1] = 1; B[m2, 2] = F.neg(F.mul(b[m2], ic))
    m1 = (~m2) & (b != 0)
    ib = F.inv(b[m1])
    A[m1, 0] = 1; A[m1, 1] = F.neg(F.mul(a[m1], ib))
    B[m1, 2] = 1
    m0 = (~m2) & (~m1)
    A[m0, 1] = 1
    B[m0, 2] = 1
    out = np.zeros((m, q + 1), dtype=np.int64)
    out[:, q] = index_of(F, B)
    for mu in range(q):
        V = np.stack([F.add(A[:, k], F.mul(mu, B[:, k])) for k in range(3)], axis=1)
        out[:, mu] = index_of(F, V)
    return out


def read_set(path, F):
    S = set()
    for ln in open(path):
        ln = ln.split('#')[0].split()
        if len(ln) == 3:
            v = np.array([[int(t) % F.p for t in ln]])
            S.add(int(index_of(F, v)[0]))
    return np.array(sorted(S))


def model_set(F, spec):
    """'sa:t'  char-3 two-graph set {(x, x^t)} u {(x, nu x^t)} u {(0:1:0)}, nu a nonsquare;
       'binary' five-graph family of the external notes (research/alteration, bf806bc), q = 2^(2j-1);
       'random:n:seed'."""
    q = F.q
    pts = []
    if spec.startswith('sa:'):
        t = int(spec.split(':')[1])
        sq = set(int(F.mul(a, a)) for a in range(1, q))
        nu = next(a for a in range(2, q) if a not in sq)
        pts.append((0, 1, 0))
        for x in range(q):
            pts.append((x, F.pw(x, t), 1))
            pts.append((x, int(F.mul(nu, F.pw(x, t))), 1))
    elif spec == 'binary':
        j = (F.r + 1) // 2
        t = 2 ** j
        pts.append((0, 1, 0))
        for d in [1, 2, 4, 8, 15]:
            a = F.pw(d, t - 1)
            for x in range(q):
                pts.append((x, int(F.mul(a, F.pw(x, t))), 1))
    elif spec.startswith('random:'):
        _, n, seed = spec.split(':')
        rng = np.random.default_rng(int(seed))
        return np.sort(rng.choice(q * q + q + 1, int(n), replace=False))
    else:
        raise ValueError(spec)
    return np.unique(index_of(F, np.array(pts, dtype=np.int64)))
