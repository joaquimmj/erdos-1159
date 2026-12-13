"""Small finite-field toolkit: GF(q), q = p^r, elements are ints 0..q-1 (base-p digits =
polynomial coefficients modulo a fixed irreducible polynomial). Also PG(2,q) line loads."""
import numpy as np

IRRED = {  # monic irreducible polynomials, coefficients low -> high (without the leading 1)
    (3, 2): [2, 2],      # x^2 + 2x + 2 over F_3 (primitive)
    (3, 3): [1, 2, 0],   # x^3 + 2x + 1 over F_3
}


class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        digs = np.array([[(a // p ** k) % p for k in range(r)] for a in range(q)], dtype=np.int64)
        self.digs = digs
        w = p ** np.arange(r)
        self.add = ((digs[:, None, :] + digs[None, :, :]) % p) @ w
        self.neg = ((-digs) % p) @ w
        if r == 1:
            a = np.arange(q)
            self.mul = (a[:, None] * a[None, :]) % p
        else:
            red = IRRED[(p, r)]
            mul = np.zeros((q, q), dtype=np.int64)
            for a in range(q):
                for b in range(q):
                    prod = [0] * (2 * r - 1)
                    for i in range(r):
                        for j in range(r):
                            prod[i + j] += digs[a, i] * digs[b, j]
                    for d in range(2 * r - 2, r - 1, -1):  # x^d = x^{d-r} * x^r, x^r = -sum red_k x^k
                        c = prod[d] % p
                        prod[d] = 0
                        for k in range(r):
                            prod[d - r + k] -= c * red[k]
                    mul[a, b] = sum((prod[k] % p) * p ** k for k in range(r))
            self.mul = mul
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.nonzero(self.mul[a] == 1)[0][0])
        # trace to F_p (as an int 0..p-1)
        tr = np.zeros(q, dtype=np.int64)
        for a in range(q):
            s, x = 0, a
            for _ in range(r):
                s = self.add[s, x]
                x = self.mul[x, self.mul[x, x]] if p == 3 else self._pow(x, p)
            assert s < p
            tr[a] = s
        self.tr = tr

    def _pow(self, x, e):
        y = 1
        for _ in range(e):
            y = self.mul[y, x]
        return y


def set_from_homog(F, triples):
    """affine q x q boolean A[x,y] and ideal array I (index m for slope m, index q for vertical)."""
    q = F.q
    A = np.zeros((q, q), dtype=bool)
    I = np.zeros(q + 1, dtype=bool)
    for a, b, c in triples:
        if F.r == 1:
            a, b, c = a % q, b % q, c % q
        if c != 0:
            ci = F.inv[c]
            A[F.mul[a, ci], F.mul[b, ci]] = True
        elif a != 0:
            I[F.mul[b, F.inv[a]]] = True
        else:
            I[q] = True
    return A, I


def loads(F, A, I):
    """All q^2+q+1 line loads; returns (proj_loads, affine_loads_by_slope (q+1) x q)."""
    q = F.q
    xs = np.arange(q)
    cls = np.zeros((q + 1, q), dtype=np.int64)  # affine part of each line, grouped by parallel class
    for m in range(q):
        Y = F.add[F.mul[m, xs][:, None], np.arange(q)[None, :]]  # Y[x,b] = m x + b
        cls[m] = A[xs[:, None], Y].sum(0)
    cls[q] = A.sum(1)  # vertical lines x = c
    proj = np.concatenate([(cls + I[:, None]).ravel(), [I.sum()]])
    return proj, cls


def fourier(F, A):
    """hat f(xi) = sum_x f(x) omega^{-Tr(xi.x)} for all xi in F_q^2, returned as q x q complex array."""
    p, r, q = F.p, F.r, F.q
    shape = (p,) * (2 * r)
    arr = np.zeros(shape)
    for x in range(q):
        for y in range(q):
            if A[x, y]:
                arr[tuple(F.digs[x]) + tuple(F.digs[y])] = 1
    G = np.fft.fftn(arr)
    # map xi=(u,v) to functional indices k_j = Tr(xi . e_j)
    basis = [p ** k for k in range(r)]
    H = np.zeros((q, q), dtype=complex)
    for u in range(q):
        ku = [F.tr[F.mul[u, e]] for e in basis]
        for v in range(q):
            kv = [F.tr[F.mul[v, e]] for e in basis]
            H[u, v] = G[tuple(ku) + tuple(kv)]
    return H


def falling(x, k):
    out = np.ones_like(x, dtype=float)
    for i in range(k):
        out *= (x - i)
    return out
