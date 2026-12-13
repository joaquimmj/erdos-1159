"""PG(2,p) for p prime, vectorised; Singer model; split-torus model.
Points/lines: normalised homogeneous triples (last nonzero coordinate first scan z, then x, then y = 1).
"""
import numpy as np

def points(p):
    P = [(x, y, 1) for x in range(p) for y in range(p)] + [(1, y, 0) for y in range(p)] + [(0, 1, 0)]
    return np.array(P, dtype=np.int64)

def index_of(p, V):
    """index of normalised point(s) V (k x 3), any nonzero representative"""
    V = np.atleast_2d(V) % p
    out = np.empty(len(V), dtype=np.int64)
    inv = np.array([0] + [pow(a, p - 2, p) for a in range(1, p)])
    for i, (x, y, z) in enumerate(V):
        if z:
            c = inv[z]; out[i] = (x * c % p) * p + (y * c % p)
        elif x:
            c = inv[x]; out[i] = p * p + (y * c % p)
        else:
            out[i] = p * p + p
    return out

def index_vec(p, V):
    V = V % p
    inv = np.array([0] + [pow(a, p - 2, p) for a in range(1, p)], dtype=np.int64)
    x, y, z = V[:, 0], V[:, 1], V[:, 2]
    out = np.full(len(V), p * p + p, dtype=np.int64)
    m = z != 0
    c = inv[z[m]]
    out[m] = (x[m] * c % p) * p + (y[m] * c % p)
    m2 = (z == 0) & (x != 0)
    c = inv[x[m2]]
    out[m2] = p * p + (y[m2] * c % p)
    return out

def loads(p, Sidx, P=None):
    """loads of all lines (line i has coordinates P[i]) for the point set Sidx"""
    if P is None: P = points(p)
    Q = P[np.asarray(Sidx)]
    L = np.zeros(len(P), dtype=np.int64)
    for a in range(0, len(Q), 256):
        L += (((P @ Q[a:a + 256].T) % p) == 0).sum(1)
    return L

def primitive_cubic(p):
    """x^3 = c2 x^2 + c1 x + c0 with x of order p^3-1 in F_p[x]/(f)"""
    N3 = p ** 3 - 1
    fac = []; n = N3; d = 2
    while d * d <= n:
        if n % d == 0:
            fac.append(d)
            while n % d == 0: n //= d
        d += 1
    if n > 1: fac.append(n)
    rng = np.random.default_rng(1)
    while True:
        c = [int(v) for v in rng.integers(0, p, 3)]
        if c[0] == 0: continue
        def mul(a, b):
            r = [0] * 5
            for i in range(3):
                for j in range(3):
                    r[i + j] = (r[i + j] + a[i] * b[j]) % p
            for k in (4, 3):
                t = r[k]; r[k] = 0
                for i in range(3): r[k - 3 + i] = (r[k - 3 + i] + t * c[i]) % p
            return r[:3]
        def pw(a, e):
            res = [1, 0, 0]
            while e:
                if e & 1: res = mul(res, a)
                a = mul(a, a); e >>= 1
            return res
        x = [0, 1, 0]
        if pw(x, N3) != [1, 0, 0]: continue
        if all(pw(x, N3 // f) != [1, 0, 0] for f in fac):
            return c

def singer(p):
    """returns perm k -> point index of M^k v0 (k in Z_N) and its inverse; M = companion matrix"""
    c = primitive_cubic(p)
    M = np.array([[0, 0, c[0]], [1, 0, c[1]], [0, 1, c[2]]], dtype=np.int64)
    N = p * p + p + 1
    V = np.zeros((N, 3), dtype=np.int64); v = np.array([1, 0, 0], dtype=np.int64)
    for k in range(N):
        V[k] = v; v = (M @ v) % p
    idx = index_vec(p, V)
    assert len(set(idx.tolist())) == N
    pos = np.empty(N, dtype=np.int64); pos[idx] = np.arange(N)
    return idx, pos, M

def singer_D(p, idx):
    """difference set D = {k : M^k v0 on the line z = 0}"""
    P = points(p)
    return np.nonzero(P[idx][:, 2] == 0)[0]

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]
