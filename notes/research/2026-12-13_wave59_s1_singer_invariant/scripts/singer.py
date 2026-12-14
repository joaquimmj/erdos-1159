"""Singer difference sets of PG(2,q) and coset-union load functions.

Points of PG(2,q) = Z_N (N = q^2+q+1), point i <-> g^i F_q^*, g a primitive element of F_{q^3}.
Lines = translates D + j of D = {i : g^i in W}, W a 2-dimensional F_q-subspace.
For prime q we use W = ker Tr_{q^3/q}; for q = p^r (r > 1) we use W = F_q + F_q g (discrete-log table).
"""
import itertools

def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def factor(n):
    f = {}; i = 2
    while i * i <= n:
        while n % i == 0:
            f[i] = f.get(i, 0) + 1; n //= i
        i += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for pr, e in factor(n).items():
        ds = [d * pr**k for d in ds for k in range(e + 1)]
    return sorted(ds)

# ---------- polynomials over F_p as tuples (low degree first) ----------
def pmulmod(a, b, f, p):
    n = len(f) - 1  # f monic, degree n
    r = [0] * (2 * n - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    for k in range(len(r) - 1, n - 1, -1):
        c = r[k]
        if c:
            for t in range(n + 1):
                r[k - n + t] = (r[k - n + t] - c * f[t]) % p
    return r[:n]

def order_is_full(f, p):
    """Is x primitive mod f (f assumed irreducible test implicit: order p^n-1)."""
    n = len(f) - 1
    M = p**n - 1
    def pw(e):
        res = [1] + [0] * (n - 1); base = [0, 1] + [0] * (n - 2)
        while e:
            if e & 1: res = pmulmod(res, base, f, p)
            base = pmulmod(base, base, f, p); e >>= 1
        return res
    one = [1] + [0] * (n - 1)
    if pw(M) != one: return False
    for r in factor(M):
        if pw(M // r) == one: return False
    return True

def primitive_poly(p, n):
    for coeffs in itertools.product(range(p), repeat=n):
        if coeffs[0] == 0: continue
        f = list(coeffs) + [1]
        if order_is_full(f, p):
            return f
    raise ValueError

def singer_D(q):
    """Return (N, sorted list D) for PG(2,q)."""
    fq = factor(q); assert len(fq) == 1
    p, r = next(iter(fq.items()))
    N = q * q + q + 1
    n = 3 * r
    f = primitive_poly(p, n)
    if r == 1:
        # trace functional on basis 1, x, x^2: Tr(x^i) via iteration of Frobenius is avoided:
        # Tr is F_p-linear; compute Tr(x^j) for j=0,1,2 by Newton: f = x^3 + c2 x^2 + c1 x + c0
        c0, c1, c2 = f[0], f[1], f[2]
        s1 = (-c2) % p
        s2 = (s1 * s1 - 2 * c1) % p  # e1^2 - 2 e2, e2 = c1
        tr = (3 % p, s1, s2)
        D = []
        x = [1, 0, 0]
        for i in range(N):
            if (tr[0] * x[0] + tr[1] * x[1] + tr[2] * x[2]) % p == 0:
                D.append(i)
            # multiply by x
            a0, a1, a2 = x
            x = [(-a2 * c0) % p, (a0 - a2 * c1) % p, (a1 - a2 * c2) % p]
        assert len(D) == q + 1
        return N, D
    # prime power: discrete log table
    size = p**n
    def enc(v):
        s = 0
        for c in reversed(v): s = s * p + c
        return s
    dlog = [-1] * size
    x = [1] + [0] * (n - 1); g = [0, 1] + [0] * (n - 2)
    elems = []
    for i in range(size - 1):
        dlog[enc(x)] = i; elems.append(x)
        x = pmulmod(x, g, f, p)
    Fq = [[0] * n] + [elems[(j * N) % (size - 1)] for j in range(q - 1)]
    D = set()
    for a in Fq:
        for b in Fq:
            v = [(a[t] + pmulmod(b, g, f, p)[t]) % p for t in range(n)]
            e = enc(v)
            if e: D.add(dlog[e] % N)
    D = sorted(D)
    assert len(D) == q + 1, (q, len(D))
    return N, D

def check_difference_set(N, D):
    cnt = [0] * N
    for a in D:
        for b in D:
            if a != b: cnt[(a - b) % N] += 1
    return all(c == 1 for c in cnt[1:])

def L_of(N, D, m):
    L = [0] * m
    for x in D: L[x % m] += 1
    return L

def loads(L, T):
    m = len(L)
    return [sum(L[(t - j) % m] for t in T) for j in range(m)]
