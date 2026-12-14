"""Small self-contained PG(2,q) toolkit (q = p^h, h small) used by the wave-30 dichotomy scripts.
Elements of GF(q) are integers 0..q-1 (base-p digits = polynomial coefficients)."""
import itertools
import numpy as np

def _irred(p, h):
    if h == 1:
        return None
    for tail in itertools.product(range(p), repeat=h):
        f = list(tail) + [1]            # coefficients low..high, monic degree h
        if f[0] == 0:
            continue
        if all(sum(f[i] * pow(a, i, p) for i in range(h + 1)) % p for a in range(p)):
            if h <= 3:
                return f
    raise ValueError

class Field:
    def __init__(self, p, h=1):
        self.p, self.h, self.q = p, h, p ** h
        q = self.q
        if h == 1:
            a = np.arange(q)
            self.add = (a[:, None] + a[None, :]) % p
            self.mul = (a[:, None] * a[None, :]) % p
        else:
            f = _irred(p, h)
            dig = lambda x: [(x // p ** i) % p for i in range(h)]
            und = lambda v: sum(c * p ** i for i, c in enumerate(v))
            self.add = np.array([[und([(u + v) % p for u, v in zip(dig(x), dig(y))]) for y in range(q)] for x in range(q)])
            def pm(x, y):
                a, b = dig(x), dig(y)
                r = [0] * (2 * h - 1)
                for i in range(h):
                    for j in range(h):
                        r[i + j] = (r[i + j] + a[i] * b[j]) % p
                for d in range(2 * h - 2, h - 1, -1):
                    c = r[d]
                    if c:
                        for i in range(h + 1):
                            r[d - h + i] = (r[d - h + i] - c * f[i]) % p
                return und(r[:h])
            self.mul = np.array([[pm(x, y) for y in range(q)] for x in range(q)])
        self.neg = np.array([int(np.nonzero(self.add[x] == 0)[0][0]) for x in range(q)])
        self.inv = np.zeros(q, int)
        for x in range(1, q):
            self.inv[x] = int(np.nonzero(self.mul[x] == 1)[0][0])
    def pw(self, x, e):
        r = 1
        for _ in range(e):
            r = int(self.mul[r, x])
        return r

def points(F):
    q = F.q
    P = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, y, 0) for y in range(q)] + [(0, 1, 0)]
    return P

def normalize(F, v):
    for c in v:
        if c:
            i = F.inv[c]
            return tuple(int(F.mul[i, t]) for t in v)
    raise ValueError

def incidence(F):
    """returns (pts, index dict, line->array of point indices).  Lines are dual points."""
    P = points(F)
    idx = {v: i for i, v in enumerate(P)}
    A = np.array(P)
    lines = []
    for L in P:
        s = F.mul[L[0], A[:, 0]]
        s = F.add[s, F.mul[L[1], A[:, 1]]]
        s = F.add[s, F.mul[L[2], A[:, 2]]]
        lines.append(np.nonzero(s == 0)[0])
    return P, idx, np.array(lines)

def loads_prime(p, S):
    """S: (n,3) int array of points of PG(2,p), p prime; returns load per line (lines = normalized pts)."""
    Lp = np.array(points(Field(p)) if p < 0 else _pts_prime(p))
    S = np.asarray(S, dtype=np.int64)
    out = np.zeros(len(Lp), dtype=np.int64)
    for a in range(0, len(Lp), 20000):
        out[a:a + 20000] = ((Lp[a:a + 20000] @ S.T) % p == 0).sum(axis=1)
    return Lp, out

def _pts_prime(p):
    return [(x, y, 1) for x in range(p) for y in range(p)] + [(1, y, 0) for y in range(p)] + [(0, 1, 0)]

def read_set(path, p):
    S = []
    for line in open(path):
        line = line.strip()
        if line and not line.startswith('#'):
            v = [int(t) % p for t in line.split()]
            # normalise to the convention of points(): (x,y,1), (1,y,0), (0,1,0)
            c = v[2] if v[2] else (v[0] if v[0] else v[1])
            i = pow(c, -1, p); v = [t * i % p for t in v]
            S.append(tuple(v))
    assert len(set(S)) == len(S)
    return S
