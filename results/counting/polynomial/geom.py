"""Small PG(2,p) toolkit (stdlib only): points, lines, point types, polynomial helpers over GF(p)."""
import itertools

def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            inv = pow(x, -1, p)
            return tuple(y * inv % p for y in v)
    raise ValueError('zero vector')

def points(p):
    return sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})

def load(path, p):
    S = [norm(map(int, l.split()), p) for l in open(path) if l.strip() and not l.startswith('#')]
    assert len(set(S)) == len(S)
    return set(S)

def on(L, P, p):
    return sum(a * b for a, b in zip(L, P)) % p == 0

def structure(S, p):
    """lines (as dual points), |l cap S| per line, v(P) = (v1..v4) per point (lines through P meeting S in i)."""
    pts = points(p)
    size = {L: sum(1 for P in S if on(L, P, p)) for L in pts}
    v = {}
    for P in pts:
        c = [0] * 5
        for L in pts:
            if on(L, P, p): c[min(size[L], 4)] += 1
        v[P] = tuple(c[1:5])
    return pts, size, v

# ---- univariate polynomials over GF(p): lists of coefficients, low degree first ----
def trim(a):
    while a and a[-1] == 0: a.pop()
    return a

def padd(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)])

def psub(a, b, p):
    return padd(a, [(-x) % p for x in b], p)

def pmul(a, b, p):
    if not a or not b: return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
    return trim(r)

def pdivexact(a, b, p):
    """a / b, asserting the remainder is 0."""
    a = list(a); q = [0] * max(1, len(a) - len(b) + 1)
    inv = pow(b[-1], -1, p)
    while len(trim(a)) >= len(b):
        d = len(a) - len(b); c = a[-1] * inv % p
        q[d] = c
        for i, y in enumerate(b): a[i + d] = (a[i + d] - c * y) % p
        trim(a)
    assert not a, 'inexact division'
    return trim(q)

def peval(a, x, p):
    r = 0
    for c in reversed(a): r = (r * x + c) % p
    return r

def pshift(a, m, p):
    """a(Y + m)."""
    r = []
    for c in reversed(a): r = padd(pmul(r, [m, 1], p), [c], p)
    return r

def ordat(a, m, p):
    """order of vanishing of a at Y = m (a != 0)."""
    b = pshift(a, m, p); k = 0
    while b[k] == 0: k += 1
    return k

def det_poly(Mx, p):
    """Bareiss fraction-free determinant of a square matrix with entries in GF(p)[Y]."""
    M = [[list(e) for e in row] for row in Mx]; n = len(M); sign = 1; prev = [1]
    for k in range(n - 1):
        if not M[k][k]:
            sw = next((i for i in range(k + 1, n) if M[i][k]), None)
            if sw is None: return []
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = pdivexact(psub(pmul(M[i][j], M[k][k], p), pmul(M[i][k], M[k][j], p), p), prev, p) if True else None
        prev = M[k][k]
    d = M[n - 1][n - 1]
    return d if sign == 1 else [(-x) % p for x in d]

def resultant(f, g, p):
    """f, g: lists (low X-degree first) of GF(p)[Y] coefficients; Sylvester determinant."""
    m, n = len(f) - 1, len(g) - 1
    N = m + n; rows = []
    for i in range(n): rows.append([[] for _ in range(i)] + [list(c) for c in reversed(f)] + [[] for _ in range(N - m - 1 - i)])
    for i in range(m): rows.append([[] for _ in range(i)] + [list(c) for c in reversed(g)] + [[] for _ in range(N - n - 1 - i)])
    return det_poly(rows, p)
