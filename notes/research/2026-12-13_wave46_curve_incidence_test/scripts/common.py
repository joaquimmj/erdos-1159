"""Shared helpers: GF(q) tables (q prime or 3^r), point sets, line loads, controls,
and a wrapper around the C pencil program curvemax."""
import itertools
import math
import os
import subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
CM = os.path.join(HERE, 'curvemax')


class GF:
    """Elements 0..q-1. Prime q: residues. q = p^r: base-p digit vectors, poly basis."""

    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        if r == 1:
            a = np.arange(q)
            self.add = (a[:, None] + a[None, :]) % p
            self.mul = (a[:, None] * a[None, :]) % p
        else:
            digs = np.array([[(a // p ** k) % p for k in range(r)] for a in range(q)])
            w = p ** np.arange(r)
            self.add = ((digs[:, None, :] + digs[None, :, :]) % p) @ w
            red = self._primitive(p, r)
            exp = np.zeros(q - 1, dtype=np.int64)
            cur = [1] + [0] * (r - 1)
            for e in range(q - 1):
                exp[e] = sum(c * p ** k for k, c in enumerate(cur))
                cur = self._mulx(cur, red, p, r)
            log = np.zeros(q, dtype=np.int64)
            log[exp] = np.arange(q - 1)
            mul = np.zeros((q, q), dtype=np.int64)
            A = np.arange(1, q)
            mul[1:, 1:] = exp[(log[A][:, None] + log[A][None, :]) % (q - 1)]
            self.mul = mul
        self.neg = np.array([int(np.nonzero(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.nonzero(self.mul[a] == 1)[0][0])

    @staticmethod
    def _mulx(cur, red, p, r):
        top = cur[-1]
        new = [0] + cur[:-1]
        return [(new[k] - top * red[k]) % p for k in range(r)]

    @classmethod
    def _primitive(cls, p, r):
        q = p ** r
        for red in itertools.product(range(p), repeat=r):
            if red[0] == 0:
                continue
            cur = [1] + [0] * (r - 1)
            for e in range(1, q):
                cur = cls._mulx(cur, list(red), p, r)
                if cur == [1] + [0] * (r - 1):
                    break
            if e == q - 1 and cur == [1] + [0] * (r - 1):
                return list(red)
        raise ValueError

    def pw(self, x, e):
        y = 1
        for _ in range(e):
            y = int(self.mul[y, x])
        return y

    def norm(self, v):
        a, b, c = (int(t) for t in v)
        for t in (c, b, a):
            if t:
                it = int(self.inv[t])
                return (int(self.mul[a, it]), int(self.mul[b, it]), int(self.mul[c, it]))
        raise ValueError('zero vector')


def all_points(F):
    q = F.q
    P = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
    return np.array(P, dtype=np.int64)


def dot(F, L, P):
    """L: (m,3), P: (n,3) -> (m,n) field values of L.P"""
    t = F.add[F.mul[L[:, None, 0], P[None, :, 0]], F.mul[L[:, None, 1], P[None, :, 1]]]
    return F.add[t, F.mul[L[:, None, 2], P[None, :, 2]]]


def line_loads(F, S):
    L = all_points(F)  # lines have the same coordinates as points
    out = np.zeros(len(L), dtype=np.int64)
    for i in range(0, len(L), 4000):
        out[i:i + 4000] = (dot(F, L[i:i + 4000], S) == 0).sum(1)
    return out


def read_set(F, path):
    pts = set()
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        a, b, c = (int(t) % F.q for t in line.split()[:3])
        pts.add(F.norm((a, b, c)))
    return np.array(sorted(pts), dtype=np.int64)


def random_set(F, s, rng):
    P = all_points(F)
    return P[rng.choice(len(P), s, replace=False)]


def capped_random_set(F, s, C, rng):
    """random greedy: add points in random order while every line keeps load <= C."""
    P = all_points(F)
    L = all_points(F)
    load = np.zeros(len(L), dtype=np.int64)
    chosen = []
    for i in rng.permutation(len(P)):
        on = dot(F, L, P[i:i + 1])[:, 0] == 0
        if load[on].max() < C:
            load[on] += 1
            chosen.append(i)
            if len(chosen) == s:
                return P[chosen]
    return None


def twograph(F):
    q = F.q
    pts = [(x, F.pw(x, 3), 1) for x in range(q)] + [(x, int(F.neg[F.pw(x, 3)]), 1) for x in range(q)]
    pts.append((0, 1, 0))
    return np.array(sorted(set(pts)), dtype=np.int64)


def baer(F):
    pts = set()
    for v in itertools.product(range(3), repeat=3):   # F_3 = {0,1,2} as elements of GF(3^r)
        if any(v):
            pts.add(F.norm(v))
    return np.array(sorted(pts), dtype=np.int64)


def hermitian(F):
    """x^{s+1}+y^{s+1}+z^{s+1} = 0, q = s^2."""
    e = int(round(math.sqrt(F.q))) + 1
    pts = set()
    for v in all_points(F):
        a, b, c = (int(t) for t in v)
        if F.add[F.add[F.pw(a, e), F.pw(b, e)], F.pw(c, e)] == 0:
            pts.add(F.norm(v))
    return np.array(sorted(pts), dtype=np.int64)


def run_cm(F, S, d, mode, param, seed=1):
    q = F.q
    buf = [str(q), ' '.join(map(str, F.add.ravel())), ' '.join(map(str, F.mul.ravel())), str(len(S))]
    buf += ['%d %d %d' % tuple(v) for v in S]
    buf.append('%d %d %d %d' % (d, mode, param, seed))
    out = subprocess.run(['nice', '-n', '19', CM], input='\n'.join(buf) + '\n', capture_output=True, text=True, check=True).stdout
    lines = out.strip().split('\n')
    res = dict(kv.split('=') for kv in lines[0].split())
    res = {k: int(v) for k, v in res.items()}
    res['topdist'] = {int(a): int(b) for a, b in (t.split(':') for t in lines[1].split()[1:])}
    res['curve'] = list(map(int, lines[2].split()[1:]))
    return res


def ncurve(d):
    return (d + 1) * (d + 2) // 2


def detect_m(s, k, T, miss=0.05):
    """smallest m such that T random k-subsets miss a fixed m-point curve with prob < miss."""
    for m in range(k, s + 1):
        pr = math.comb(m, k) / math.comb(s, k)
        if T * pr > -math.log(miss) or (1 - pr) ** T < miss:
            return m
    return None


def first_moment_max(q, s, d):
    """first-moment prediction for the richest degree-d curve in a uniform random s-set:
    smallest m with q^(N_d - 1) * P(Bin(q+1, rho) >= m) < 1, rho = s/(q^2+q+1)."""
    n = q + 1
    rho = s / (q * q + q + 1)
    lognc = (ncurve(d) - 1) * math.log(q)
    for m in range(1, n + 1):
        tail = sum(math.comb(n, j) * rho ** j * (1 - rho) ** (n - j) for j in range(m, min(n, m + 60) + 1))
        if tail > 0 and lognc + math.log(tail) < 0:
            return m
    return n
