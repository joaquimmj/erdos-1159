"""Line profiles L(c) = |line ∩ (class c)| for Singer subgroups of PG(2,q).

prime_profile(p, m): q = p prime, vectorised F_{p^3} arithmetic, line = span(1, X) (all lines are
Singer translates of each other, so the multiset of L-values and every pattern statistic maximised over
patterns does not depend on the line; a different generator of the class group multiplies patterns by a unit).
pp_profile(p, r, m): q = p^r via exp/log tables of F_{q^3}, line = trace-zero line over F_q.
"""
import numpy as np
from sympy import factorint, isprime


def _mul(A, B, p, a, b):
    a0, a1, a2 = A
    b0, b1, b2 = B
    c0 = a0 * b0 % p
    c1 = (a0 * b1 + a1 * b0) % p
    c2 = (a0 * b2 + a1 * b1 + a2 * b0) % p
    c3 = (a1 * b2 + a2 * b1) % p
    c4 = a2 * b2 % p
    # X^3 = aX + b, X^4 = aX^2 + bX
    r0 = (c0 + b * c3) % p
    r1 = (c1 + a * c3 + b * c4) % p
    r2 = (c2 + a * c4) % p
    return (r0, r1, r2)


def _pow(A, e, p, a, b):
    n = A[0].shape[0]
    R = (np.ones(n, dtype=np.int64), np.zeros(n, dtype=np.int64), np.zeros(n, dtype=np.int64))
    base = A
    while e:
        if e & 1:
            R = _mul(R, base, p, a, b)
        e >>= 1
        if e:
            base = _mul(base, base, p, a, b)
    return R


def _irred_cubic(p):
    t = np.arange(p, dtype=np.int64)
    for a in range(1, p):
        for b in range(1, p):
            v = (t * t % p * t - a * t - b) % p
            if not (v == 0).any():
                return a, b
    raise RuntimeError


def prime_profile(p, m, seed=1):
    """Return L (int array of length m), for q = p prime, m | p^2+p+1."""
    N = p * p + p + 1
    assert N % m == 0
    a, b = _irred_cubic(p)
    e = (p ** 3 - 1) // m
    t = np.arange(p, dtype=np.int64)
    A = (t.copy(), np.ones(p, dtype=np.int64), np.zeros(p, dtype=np.int64))  # X + t
    V = _pow(A, e, p, a, b)
    # generator of the m-th roots of unity
    rng = np.random.default_rng(seed)
    fac = list(factorint(m).keys())
    while True:
        z = tuple(np.array([x], dtype=np.int64) for x in rng.integers(0, p, 3))
        if z[0][0] == 0 and z[1][0] == 0 and z[2][0] == 0:
            continue
        w = _pow(z, e, p, a, b)
        ok = True
        for r in fac:
            u = _pow(w, m // r, p, a, b)
            if u[0][0] == 1 and u[1][0] == 0 and u[2][0] == 0:
                ok = False
                break
        if ok:
            break
    # table of powers of w (vectorised by doubling)
    keys = np.empty(m, dtype=np.int64)
    cur = (np.array([1], dtype=np.int64), np.array([0], dtype=np.int64), np.array([0], dtype=np.int64))
    # build in blocks
    P = [(cur[0][0], cur[1][0], cur[2][0])]
    blk = (np.array([1]), np.array([0]), np.array([0]))
    pw = (np.array([1], dtype=np.int64), np.array([0], dtype=np.int64), np.array([0], dtype=np.int64))
    arr = (np.array([1], dtype=np.int64), np.array([0], dtype=np.int64), np.array([0], dtype=np.int64))
    step = w
    while arr[0].shape[0] < m:
        n = arr[0].shape[0]
        stepn = _pow(w, n, p, a, b)
        S = tuple(np.repeat(s, n) for s in stepn)
        new = _mul(arr, S, p, a, b)
        arr = tuple(np.concatenate([x, y]) for x, y in zip(arr, new))
    arr = tuple(x[:m] for x in arr)
    keys = arr[0] + p * arr[1] + p * p * arr[2]
    order = np.argsort(keys)
    sk = keys[order]
    vk = V[0] + p * V[1] + p * p * V[2]
    pos = np.searchsorted(sk, vk)
    assert (sk[pos] == vk).all()
    cls = order[pos]
    L = np.bincount(cls, minlength=m).astype(np.int64)
    L[0] += 1  # the point 1 (= point at infinity of the line span(1,X)) lies in class 0
    return L


# ---------- prime powers via tables ----------

def _prim_poly(p, n, rng):
    Q = p ** n
    fac = list(factorint(Q - 1).keys())
    while True:
        coeffs = list(rng.integers(0, p, n))  # x^n = sum coeffs[i] x^i
        if coeffs[0] == 0:
            continue
        # build powers of x until order known
        def mulx(v):
            top = v[-1]
            w = [0] + v[:-1]
            return [(w[i] + top * coeffs[i]) % p for i in range(n)]
        # quick primitivity test with exponentiation via table-free method: compute x^k by repeated squaring of polys
        def pmul(u, v):
            r = [0] * (2 * n - 1)
            for i, ui in enumerate(u):
                if ui:
                    for j, vj in enumerate(v):
                        r[i + j] = (r[i + j] + ui * vj) % p
            for k in range(2 * n - 2, n - 1, -1):
                c = r[k]
                if c:
                    r[k] = 0
                    for i in range(n):
                        r[k - n + i] = (r[k - n + i] + c * coeffs[i]) % p
            return r[:n]
        def ppow(u, e):
            R = [1] + [0] * (n - 1)
            while e:
                if e & 1:
                    R = pmul(R, u)
                u = pmul(u, u)
                e >>= 1
            return R
        X = [0, 1] + [0] * (n - 2)
        one = [1] + [0] * (n - 1)
        if ppow(X, Q - 1) != one:
            continue
        if all(ppow(X, (Q - 1) // r) != one for r in fac):
            return coeffs


def pp_tables(p, n, seed=3):
    rng = np.random.default_rng(seed)
    coeffs = _prim_poly(p, n, rng)
    Q = p ** n
    digits = np.zeros((Q - 1, n), dtype=np.int64)
    v = [1] + [0] * (n - 1)
    for k in range(Q - 1):
        digits[k] = v
        top = v[-1]
        w = [0] + v[:-1]
        v = [(w[i] + top * coeffs[i]) % p for i in range(n)]
    pw = p ** np.arange(n)
    code = digits @ pw  # integer code of g^k
    log = np.full(Q, -1, dtype=np.int64)
    log[code] = np.arange(Q - 1)
    return digits, code, log, pw


def pp_profile(p, r, m):
    """q = p^r, Q = q^3. Return L on Z_m for the trace-zero line over F_q."""
    q = p ** r
    n = 3 * r
    Q = q ** 3
    N = q * q + q + 1
    assert N % m == 0
    digits, code, log, pw = pp_tables(p, n)
    k = np.arange(Q - 1)
    s = digits.copy()
    for j in (1, 2):
        kk = (k * q ** j) % (Q - 1)
        s = (s + digits[kk]) % p
    tr_zero = (s == 0).all(axis=1)
    pts = np.unique(k[tr_zero] % N)  # projective points of the trace-zero line
    assert len(pts) == q + 1, len(pts)
    L = np.bincount(pts % m, minlength=m).astype(np.int64)
    return L


def window_divisors(p, lam_lo=0.5, lam_hi=6.0, q=None):
    q = p if q is None else q
    N = q * q + q + 1
    f = factorint(N)
    divs = [1]
    for r, e in f.items():
        divs = [d * r ** i for d in divs for i in range(e + 1)]
    return sorted(m for m in divs if 1 < m < N and lam_lo <= (q + 1) / m <= lam_hi)
