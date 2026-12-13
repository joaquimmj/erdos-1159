"""Singer line profile L mod m, Gauss sums and load moments (deepen2).

Model: PG(2,q) = F_Q^*/F_q^*, Q = q^3, N = q^2+q+1, H = subgroup of index m (order d = N/m).
The H-coset of a point x is read off from x^((Q-1)/m), an m-th root of unity in F_Q.
ell_1 = {x : Tr_{Q/q}(x) = 0}. L(c) = number of points of ell_1 in coset c (c in Z_m).
Works for any prime power q = p^r (F_Q built as F_p[X]/(f), deg f = 3r).
"""
import random
import numpy as np
from sympy import factorint, isprime
from sympy.polys.galoistools import gf_irreducible_p
from sympy.polys.domains import ZZ


def find_irreducible(p, n, seed=1):
    rng = random.Random(seed)
    while True:
        f = [1] + [rng.randrange(p) for _ in range(n)]
        if f[-1] != 0 and gf_irreducible_p(f, p, ZZ):
            return f


class GF:
    """F_{p^n}, elements are tuples of n coefficients (low degree first)."""

    def __init__(self, p, n, seed=1):
        self.p, self.n = p, n
        f = find_irreducible(p, n, seed)       # high degree first, monic
        # X^n = -sum_{i<n} f[n-i] X^i
        self.red = [(-f[n - i]) % p for i in range(n)]

    def mul(self, a, b):
        p, n = self.p, self.n
        prod = [0] * (2 * n - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        prod[i + j] += ai * bj
        for k in range(2 * n - 2, n - 1, -1):
            c = prod[k] % p
            if c:
                for i in range(n):
                    prod[k - n + i] += c * self.red[i]
            prod[k] = 0
        return tuple(x % p for x in prod[:n])

    def pow(self, a, e):
        r = tuple([1] + [0] * (self.n - 1))
        while e:
            if e & 1:
                r = self.mul(r, a)
            e >>= 1
            if e:
                a = self.mul(a, a)
        return r

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))


def line_profile(p, r, m, seed=1):
    """Return (q, N, L) with L a numpy int array of length m (coset counts of ell_1)."""
    q = p ** r
    n = 3 * r
    Q = q ** 3
    N = q * q + q + 1
    assert N % m == 0
    F = GF(p, n, seed)
    one = tuple([1] + [0] * (n - 1))
    # F_p-matrix of Tr_{Q/q}: columns Tr(X^i)
    basis = [tuple(1 if k == i else 0 for k in range(n)) for i in range(n)]
    cols = []
    for b in basis:
        t = F.add(F.add(b, F.pow(b, q)), F.pow(b, q * q))
        cols.append(t)
    # kernel of the n x n matrix A (A[:,i] = cols[i]) over F_p
    A = [[cols[i][k] for i in range(n)] for k in range(n)]
    ker = nullspace_mod_p(A, p)
    assert len(ker) == 2 * r, (len(ker), r)
    # enumerate kernel elements (q^2), skip 0
    e = (Q - 1) // m
    # generator zeta of mu_m
    rng = random.Random(seed + 7)
    pf = list(factorint(m).keys()) if m > 1 else []
    while True:
        y = tuple(rng.randrange(p) for _ in range(n))
        if not any(y):
            continue
        z = F.pow(y, e)
        if all(F.pow(z, m // l) != one for l in pf):
            break
    table = {}
    w = one
    for i in range(m):
        table[w] = i
        w = F.mul(w, z)
    counts = np.zeros(m, dtype=np.int64)
    dim = len(ker)
    import itertools
    for coeffs in itertools.product(range(p), repeat=dim):
        if not any(coeffs):
            continue
        x = [0] * n
        for c, v in zip(coeffs, ker):
            if c:
                for k in range(n):
                    x[k] += c * v[k]
        x = tuple(v % p for v in x)
        counts[table[F.pow(x, e)]] += 1
    assert np.all(counts % (q - 1) == 0)
    L = counts // (q - 1)
    assert L.sum() == q + 1
    return q, N, L


def line_profile_prime(p, m, seed=1):
    """Faster version for q = p prime: enumerate the q+1 projective points of ell_1 directly."""
    q, n, Q, N = p, 3, p ** 3, p * p + p + 1
    assert N % m == 0
    F = GF(p, 3, seed)
    one = (1, 0, 0)
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    cols = [F.add(F.add(b, F.pow(b, q)), F.pow(b, q * q)) for b in basis]
    A = [[cols[i][k] for i in range(3)] for k in range(3)]
    ker = nullspace_mod_p(A, p)
    assert len(ker) == 2
    u, v = ker
    e = (Q - 1) // m
    rng = random.Random(seed + 7)
    pf = list(factorint(m).keys()) if m > 1 else []
    while True:
        y = tuple(rng.randrange(p) for _ in range(3))
        if not any(y):
            continue
        z = F.pow(y, e)
        if all(F.pow(z, m // l) != one for l in pf):
            break
    table = {}
    w = one
    for i in range(m):
        table[w] = i
        w = F.mul(w, z)
    L = np.zeros(m, dtype=np.int64)
    pts = [u] + [tuple((v[k] + s * u[k]) % p for k in range(3)) for s in range(p)]
    for x in pts:
        L[table[F.pow(x, e)]] += 1
    return q, N, L


def nullspace_mod_p(A, p):
    rows, cols = len(A), len(A[0])
    M = [list(r) for r in A]
    piv = []
    rr = 0
    for c in range(cols):
        pr = next((i for i in range(rr, rows) if M[i][c] % p), None)
        if pr is None:
            continue
        M[rr], M[pr] = M[pr], M[rr]
        inv = pow(M[rr][c], p - 2, p)
        M[rr] = [(x * inv) % p for x in M[rr]]
        for i in range(rows):
            if i != rr and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rr])]
        piv.append(c)
        rr += 1
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * cols
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-M[i][fc]) % p
        basis.append(tuple(v))
    return basis


def loads(L, T):
    """Lambda(c) = sum_{t in T} L(t - c), c in Z_m."""
    m = len(L)
    Lam = np.zeros(m, dtype=np.int64)
    idx = np.arange(m)
    for t in T:
        Lam += L[(t - idx) % m]
    return Lam


def fact_moment(x, j):
    x = x.astype(np.float64)
    out = np.ones_like(x)
    for i in range(j):
        out *= (x - i)
    return out.mean()


def gauss(L):
    """g_u = sum_c L(c) e(u c / m); |g_u|^2 = q for u != 0, g_0 = q+1."""
    return np.fft.fft(L.astype(np.float64)).conj()


def sm_bound(j, mu, m, q):
    """Theorem SM error bound for |M_j - mu^j|."""
    from math import comb
    b = comb(j, 2) * (mu ** j + mu ** (j - 1)) / (q + 1)
    ff = 1
    for r in range(1, j + 1):
        ff *= (j - r + 1)
        if r >= 3:
            b += ff * mu ** (j - r / 2) * m ** (r / 2 - 1)
    return b
