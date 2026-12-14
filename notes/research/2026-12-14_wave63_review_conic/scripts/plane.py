"""Small GF(q) and PG(2,q) toolkit for the wave-63 conic/defect review.
Fields: primes, and q = 4, 8, 9, 16, 27 via table arithmetic."""
import numpy as np

IRR = {4: (2, [1, 1, 1]), 8: (2, [1, 1, 0, 1]), 16: (2, [1, 1, 0, 0, 1]),
       9: (3, [2, 2, 1]), 27: (3, [1, 2, 0, 1])}  # low -> high coefficients, monic


class GF:
    def __init__(self, q):
        self.q = q
        if q in IRR:
            p, f = IRR[q]; h = len(f) - 1
        else:
            p, f, h = q, None, 1
        self.p, self.h = p, h
        tv = lambda a: [(a // p ** i) % p for i in range(h)]
        ti = lambda v: sum(c * p ** i for i, c in enumerate(v))
        self.add = np.array([[ti([(x + y) % p for x, y in zip(tv(a), tv(b))]) for b in range(q)] for a in range(q)])
        if h == 1:
            self.mul = np.array([[a * b % p for b in range(q)] for a in range(q)])
        else:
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
        assert all((self.mul[a, 1:] != 0).all() for a in range(1, q)), "not a field"
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.array([0] + [int(np.where(self.mul[a] == 1)[0][0]) for a in range(1, q)])

    def sub(self, a, b):
        return self.add[a, self.neg[b]]

    def sumv(self, arr):
        s = 0
        for x in np.asarray(arr).ravel():
            s = self.add[s, x]
        return s


class PG:
    def __init__(self, q):
        F = self.F = GF(q); self.q = q
        P = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
        self.P = np.array(P); self.N = N = len(P)
        self.idx = {tuple(v): i for i, v in enumerate(P)}
        A = self.P
        d = F.add[F.add[F.mul[A[:, None, 0], A[None, :, 0]], F.mul[A[:, None, 1], A[None, :, 1]]],
                  F.mul[A[:, None, 2], A[None, :, 2]]]
        self.I = (d == 0)            # I[line, point]; line u has dual coordinates P[u]
        self.Lpts = [np.nonzero(self.I[l])[0] for l in range(N)]

    def normalize(self, v):
        F = self.F; v = list(v)
        for i in (2, 1, 0):
            if v[i]:
                c = F.inv[v[i]]
                return tuple(int(F.mul[c, x]) for x in v)
        raise ValueError("zero vector")

    def linval(self, l, pts):
        """value of the linear form with dual coords P[l] at points pts (representatives)."""
        F = self.F; u = self.P[l]; A = self.P[pts]
        return F.add[F.add[F.mul[u[0], A[:, 0]], F.mul[u[1], A[:, 1]]], F.mul[u[2], A[:, 2]]]
