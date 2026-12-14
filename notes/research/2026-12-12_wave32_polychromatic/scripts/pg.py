# Small finite-field / PG(2,q) toolkit (prime q and q = 4, 8, 9, 25, 27, 49).
# Copied from the wave-32 mobius_helfgott scripts, with GF(4), GF(8) added.
# Element encoding and point order follow the wave-19 gf.py convention, so that
# index-based point sets (sets_q9.json, sets_q27.json) load unchanged.
import numpy as np

IRRED = {4: [1, 1, 1], 8: [1, 1, 0, 1], 16: [1, 1, 0, 0, 1], 9: [2, 2, 1], 25: [2, 4, 1], 27: [1, 2, 0, 1], 49: [3, 1, 1]}  # low->high, monic


def factor(q):
    for p in range(2, q + 1):
        if q % p == 0:
            h, r = 0, q
            while r % p == 0:
                r //= p; h += 1
            assert r == 1
            return p, h


class GF:
    def __init__(self, q):
        self.q = q; p, h = factor(q); self.p, self.h = p, h
        tv = lambda a: [(a // p ** i) % p for i in range(h)]
        ti = lambda v: sum(c * p ** i for i, c in enumerate(v))
        self.add = np.array([[ti([(x + y) % p for x, y in zip(tv(a), tv(b))]) for b in range(q)] for a in range(q)])
        if h == 1:
            self.mul = np.array([[a * b % p for b in range(q)] for a in range(q)])
        else:
            f = IRRED[q]
            def pm(a, b):
                A, B = tv(a), tv(b); C = [0] * (2 * h - 1)
                for i in range(h):
                    for j in range(h):
                        C[i + j] = (C[i + j] + A[i] * B[j]) % p
                for d in range(2 * h - 2, h - 1, -1):
                    c = C[d]
                    if c:
                        for i in range(h + 1):
                            C[d - h + i] = (C[d - h + i] - c * f[i]) % p
                return ti(C[:h])
            self.mul = np.array([[pm(a, b) for b in range(q)] for a in range(q)])
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.array([0] + [int(np.where(self.mul[a] == 1)[0][0]) for a in range(1, q)])
        # sanity: multiplicative group has no zero divisors
        assert all((self.mul[a, 1:] != 0).all() for a in range(1, q))


class PG:
    def __init__(self, q):
        F = self.F = GF(q); self.q = q
        P = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
        self.P = np.array(P); self.N = N = len(P)
        self.idx = {tuple(v): i for i, v in enumerate(P)}
        A = self.P
        d = F.add[F.add[F.mul[A[:, None, 0], A[None, :, 0]], F.mul[A[:, None, 1], A[None, :, 1]]],
                  F.mul[A[:, None, 2], A[None, :, 2]]]
        self.I = (d == 0)            # I[line, point]; line u has dual coords P[u]
        self.Lpts = [np.nonzero(self.I[l])[0] for l in range(N)]

    def normalize(self, v):
        F = self.F
        for i in (2, 1, 0):
            if v[i]:
                iv = F.inv[v[i]]
                return tuple(int(F.mul[iv, c]) for c in v)
        raise ValueError

    def join(self, a, b):
        return int(np.nonzero(self.I[:, a] & self.I[:, b])[0][0])

    def meet(self, l, m):
        return int(np.nonzero(self.I[l] & self.I[m])[0][0])

    def loads(self, S):
        x = np.zeros(self.N, bool); x[list(S)] = True
        return self.I[:, x].sum(1)


def read_coords(path, G):
    S = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        v = tuple(int(t) % G.q for t in line.split()[:3])
        S.append(G.idx[G.normalize(v)])
    return sorted(set(S))
