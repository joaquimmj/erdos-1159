"""Shared helpers: GF(p^r), PG(2,q) dual load on G = F_q^2 (= F_p^{2r}), the exact Gowers engine (gowers.c).
Group indexing: (m, b) -> m + q*b, field elements are ints whose base-p digits are polynomial coefficients.
Dual load h(m,b) = |S ∩ {y = m x + b}| (+1 if the point at infinity of slope m is in S); f = h - E h."""
import os
import sys
import subprocess
import tempfile
import struct
import numpy as np
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, *[os.pardir] * 4))
_BIN = {}


def _irreducible(p, r):
    """first primitive polynomial x^r + sum c_k x^k over F_p (by order of x)."""
    import itertools
    for red in itertools.product(range(p), repeat=r):
        if red[0] == 0:
            continue
        cur = [1] + [0] * (r - 1)
        for e in range(1, p ** r):
            # multiply by x
            top = cur[-1]
            cur = [0] + cur[:-1]
            cur = [(cur[k] - top * red[k]) % p for k in range(r)]
            if cur == [1] + [0] * (r - 1):
                if e == p ** r - 1:
                    return list(red)
                break
    raise ValueError


class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        self.digs = np.array([[(a // p ** k) % p for k in range(r)] for a in range(q)], dtype=np.int64)
        self.w = p ** np.arange(r)
        if r == 1:
            self.exp = np.array([pow(self._g(p), e, p) for e in range(q - 1)], dtype=np.int64)
        else:
            red = _irreducible(p, r)
            exp = np.zeros(q - 1, dtype=np.int64)
            cur = [1] + [0] * (r - 1)
            for e in range(q - 1):
                exp[e] = sum(c * p ** k for k, c in enumerate(cur))
                top = cur[-1]
                cur = [0] + cur[:-1]
                cur = [(cur[k] - top * red[k]) % p for k in range(r)]
            self.exp = exp
        self.log = np.zeros(q, dtype=np.int64)
        self.log[self.exp] = np.arange(q - 1)
        self.neg = ((-self.digs) % p) @ self.w
        # trace: sum of Frobenius conjugates
        tr = np.zeros(q, dtype=np.int64)
        for a in range(q):
            acc, y = 0, a
            for _ in range(r):
                acc = self.add(acc, y)
                y = self.pw(y, p)
            tr[a] = acc
        assert tr.max() < p
        self.tr = tr

    @staticmethod
    def _g(p):
        for g in range(2, p):
            if all(pow(g, (p - 1) // f, p) != 1 for f in range(2, p) if (p - 1) % f == 0 and all(f % k for k in range(2, f))):
                return g
        return 1

    def add(self, a, b):
        return ((self.digs[a] + self.digs[b]) % self.p) @ self.w

    def mul(self, a, b):
        a = np.asarray(a); b = np.asarray(b)
        out = self.exp[(self.log[a] + self.log[b]) % (self.q - 1)]
        return np.where((a == 0) | (b == 0), 0, out)

    def pw(self, x, e):
        if x == 0:
            return 0 if e > 0 else 1
        return int(self.exp[(self.log[x] * e) % (self.q - 1)])

    def powv(self, xs, e):
        xs = np.asarray(xs)
        out = self.exp[(self.log[xs] * e) % (self.q - 1)]
        return np.where(xs == 0, 0 if e > 0 else 1, out)


def dual_load(F, pts, inf_slopes=(), vinf=False):
    """pts: iterable of affine (x, y); inf_slopes: slopes m whose point at infinity is in S.
    Returns h as array of shape (q, q) indexed [m, b] (non-vertical lines only)."""
    q = F.q
    h = np.zeros((q, q), dtype=np.int64)
    pts = np.array(list(pts), dtype=np.int64).reshape(-1, 2)
    ms = np.arange(q)
    for x, y in pts:
        # b = y - m x
        mx = F.mul(ms, np.full(q, x))
        b = F.add(np.full(q, y), F.neg[mx])
        h[ms, b] += 1
    for m in inf_slopes:
        h[m, :] += 1
    return h


def to_group(h):
    """flat array on G with index m + q*b."""
    return np.ascontiguousarray(np.asarray(h, dtype=float).T.ravel())


def binary():
    if 'g' not in _BIN:
        dd = tempfile.mkdtemp(prefix='w46_')
        out = os.path.join(dd, 'gowers')
        subprocess.check_call(['gcc', '-O3', '-march=native', '-o', out, os.path.join(HERE, 'gowers.c'), '-lm'],
                              stderr=subprocess.DEVNULL)
        _BIN['g'] = out
    return _BIN['g']


def gowers_sum(f, p, n, d, orbits=None):
    """S_d (see gowers.c). orbits: list of (index, weight) for mode 1."""
    payload = struct.pack('4i', p, n, d, 0 if orbits is None else 1) + np.asarray(f, dtype=np.float64).tobytes()
    if orbits is not None:
        payload += struct.pack('i', len(orbits))
        for i, w in orbits:
            payload += struct.pack('=id', int(i), float(w))
    out = subprocess.run([binary()], input=payload, capture_output=True, check=True).stdout.split()
    return float(out[0]), int(out[1])


def N_d(f, p, n, d, orbits=None):
    """normalised N_d = |G| ||f||_{U^d}^{2^d} / (E f^2)^{2^{d-1}}, f centred here. Returns (N_d, ||f||^{2^d}, v)."""
    f = np.asarray(f, dtype=float)
    f = f - f.mean()
    G = f.size
    v = float((f ** 2).mean())
    S, _ = gowers_sum(f, p, n, d, orbits)
    U = S / G ** (d - 2) / G ** 4
    return G * U / v ** (2 ** (d - 1)), U, v


def read_triples(path):
    T = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        T.append(tuple(map(int, line.split()[:3])))
    return T


def set_from_triples(F, triples):
    """projective points (a:b:c) -> affine pts (a/c, b/c), slopes at infinity (b/a for (a:b:0)), vinf for (0:1:0)."""
    p = F.p
    pts, inf, vinf = [], [], False
    for a, b, c in triples:
        a, b, c = a % p, b % p, c % p
        if c:
            ci = pow(c, p - 2, p)
            pts.append((a * ci % p, b * ci % p))
        elif a:
            inf.append(b * pow(a, p - 2, p) % p)
        else:
            vinf = True
    return pts, inf, vinf


def projective_loads_ok(F, pts, inf, vinf, lo, hi):
    """check loads of all q^2+q+1 lines lie in [lo, hi]."""
    q = F.q
    h = dual_load(F, pts, inf)
    vert = np.zeros(q, dtype=np.int64)
    for x, y in pts:
        vert[x] += 1
    vert += int(vinf)
    linf = len(inf) + int(vinf)
    allv = np.concatenate([h.ravel(), vert, [linf]])
    return int(allv.min()) >= lo and int(allv.max()) <= hi, int(allv.min()), int(allv.max())


def random_affine(F, s, rng):
    q = F.q
    idx = rng.choice(q * q, s, replace=False)
    return [(int(i // q), int(i % q)) for i in idx]
