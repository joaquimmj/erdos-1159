"""PG(2,p), p prime: points, lines, group elements, orbit types of small point sets."""
import itertools, numpy as np

class Plane:
    def __init__(self, p):
        self.p = p
        P = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
        self.P = P
        self.N = len(P)
        self.idx = {v: i for i, v in enumerate(P)}
        self.Pa = np.array(P, dtype=np.int64)
        # lines: same coordinates
        inc = (self.Pa @ self.Pa.T) % p == 0  # inc[l, x]
        self.lines = [frozenset(np.nonzero(inc[l])[0].tolist()) for l in range(self.N)]
        self.ptlines = [[l for l in range(self.N) if x in self.lines[l]] for x in range(self.N)]
        self.line_of = {}
        for l, L in enumerate(self.lines):
            for a, b in itertools.combinations(sorted(L), 2):
                self.line_of[(a, b)] = l
        # inverse table
        self.inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]

    def norm(self, v):
        p = self.p
        v = [c % p for c in v]
        for c in reversed(v):
            if c:
                ic = self.inv[c]
                return tuple((x * ic) % p for x in v)
        raise ValueError

    def nv(self, V):
        """normalize array of vectors (n,3) -> point indices"""
        p = self.p
        V = V % p
        out = np.empty(len(V), dtype=np.int64)
        # last nonzero coordinate -> 1
        z = V[:, 2]; y = V[:, 1]; x = V[:, 0]
        inv = np.array(self.inv)
        c = np.where(z != 0, z, np.where(y != 0, y, x))
        W = (V * inv[c][:, None]) % p
        # index computation
        a, b, cc = W[:, 0], W[:, 1], W[:, 2]
        out = np.where(cc == 1, a * p + b, np.where(b == 1, p * p + a, p * p + p))
        return out

    def lineAB(self, a, b):
        return self.line_of[(min(a, b), max(a, b))]

    def collinear(self, a, b, c):
        return np.linalg.det(np.array([self.P[a], self.P[b], self.P[c]], dtype=float)).round() % self.p == 0 if False else \
            (int(round(np.linalg.det(np.array([self.P[a], self.P[b], self.P[c]], dtype=np.int64)))) % self.p == 0)

    def det3(self, a, b, c):
        A, B, C = self.P[a], self.P[b], self.P[c]
        d = (A[0] * (B[1] * C[2] - B[2] * C[1]) - A[1] * (B[0] * C[2] - B[2] * C[0]) + A[2] * (B[0] * C[1] - B[1] * C[0]))
        return d % self.p

    def frame_matrix(self, f):
        """matrix M (columns) with M e1~f0, M e2~f1, M e3~f2, M(1,1,1)~f3"""
        p = self.p
        A = np.array([self.P[f[0]], self.P[f[1]], self.P[f[2]]], dtype=np.int64).T
        d = self.P[f[3]]
        lam = solve_mod(A, np.array(d), p)
        return (A * lam[None, :]) % p

    def perm_of_matrix(self, M):
        return self.nv((self.Pa @ M.T))

def solve_mod(A, b, p):
    A = [list(map(int, r)) for r in A]; b = list(map(int, b))
    n = 3
    M = [A[i] + [b[i]] for i in range(n)]
    for c in range(n):
        r = next(r for r in range(c, n) if M[r][c] % p)
        M[c], M[r] = M[r], M[c]
        iv = pow(M[c][c], p - 2, p)
        M[c] = [(x * iv) % p for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] % p:
                f = M[r][c]
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[c])]
    return np.array([M[i][3] for i in range(n)], dtype=np.int64)

def inv_mod_mat(M, p):
    M = [list(map(int, r)) for r in M]
    n = 3
    A = [M[i] + [1 if j == i else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        r = next(r for r in range(c, n) if A[r][c] % p)
        A[c], A[r] = A[r], A[c]
        iv = pow(A[c][c], p - 2, p)
        A[c] = [(x * iv) % p for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] % p:
                f = A[r][c]
                A[r] = [(x - f * y) % p for x, y in zip(A[r], A[c])]
    return np.array([row[3:] for row in A], dtype=np.int64)

def is_frame(pl, f):
    a, b, c, d = f
    return all(pl.det3(*t) for t in [(a, b, c), (a, b, d), (a, c, d), (b, c, d)])

def stabilizer_perms(pl, S, base_frame=None):
    """All elements of PGL(3,p) stabilising the point set S (|S|<=4 assumed, with S extendable to a frame),
    returned as point permutations (array k x N). Enumerate images of a frame containing S."""
    S = list(S)
    N = pl.N
    # extend S to a frame f (needs S in general position, |S|<=4)
    f = list(S)
    for c in range(N):
        if len(f) == 4: break
        if c in f: continue
        trial = f + [c]
        ok = all(pl.det3(*t) for t in itertools.combinations(trial, 3))
        if ok: f.append(c)
    assert len(f) == 4 and is_frame(pl, f)
    Minv = inv_mod_mat(pl.frame_matrix(f), pl.p)
    perms = []
    k = len(S)
    others = [x for x in range(N)]
    for imgS in itertools.permutations(S):
        rest_needed = 4 - k
        for rest in itertools.permutations(range(N), rest_needed):
            g = list(imgS) + list(rest)
            if len(set(g)) < 4: continue
            if not all(pl.det3(*t) for t in itertools.combinations(g, 3)): continue
            M = (pl.frame_matrix(g) @ Minv) % pl.p
            perms.append(pl.perm_of_matrix(M))
    return np.array(perms)

def cross_ratio(pl, L, a, b, c, d):
    """cross ratio of 4 distinct collinear points a,b,c,d (on line L) as element of GF(p).
    Parametrise: pick coordinates relative to a, b: c = a + t b etc."""
    p = pl.p
    A = np.array(pl.P[a]); B = np.array(pl.P[b])
    def param(x):
        X = np.array(pl.P[x])
        # find (s,t) with X ~ s A + t B
        for s in range(p):
            for t in range(p):
                if (s or t) and all(((s * A + t * B - X * 0) % p) == 0) is False:
                    pass
        return None
    # solve via 2x2 system: X = s A + t B (up to scalar)
    def st(x):
        X = np.array(pl.P[x])
        for s in range(p):
            V = (s * A) % p
            # need t: X*lambda = sA + tB ; brute force over t, lambda
            for t in range(p):
                if s == 0 and t == 0: continue
                W = (s * A + t * B) % p
                if pl.norm(W) == pl.P[x]: return (s, t)
        raise ValueError
    sc, tc = st(c); sd, td = st(d)
    # points in P^1: a=(1,0), b=(0,1), c=(sc,tc), d=(sd,td); cross ratio (a,b;c,d) = (tc/sc)/(td/sd)
    # With a=[1:0] -> param inf? use standard formula with determinants
    def D(u, v): return (u[0] * v[1] - u[1] * v[0]) % p
    ua, ub, uc, ud = (1, 0), (0, 1), (sc, tc), (sd, td)
    num = D(ua, uc) * D(ub, ud) % p
    den = D(ua, ud) * D(ub, uc) % p
    return num * pow(den, p - 2, p) % p

def jclass(pl, lam):
    p = pl.p
    inv = lambda x: pow(x, p - 2, p)
    s = {lam}
    changed = True
    while changed:
        changed = False
        for x in list(s):
            for y in (inv(x), (1 - x) % p):
                if y not in s:
                    s.add(y); changed = True
    return min(s)

class Typer:
    """orbit type of point sets of size <= 4 (and some size-5 sets) under PGL(3,p)."""
    def __init__(self, pl):
        self.pl = pl
        self.cache = {}

    def collinear_set(self, T):
        T = list(T)
        if len(T) <= 2: return True
        return all(self.pl.det3(T[0], T[1], x) == 0 for x in T[2:])

    def __call__(self, T):
        T = frozenset(T)
        if T in self.cache: return self.cache[T]
        pl = self.pl
        n = len(T)
        Tl = sorted(T)
        if n <= 2:
            r = (n,)
        elif n == 3:
            r = (3, 'c') if pl.det3(*Tl) == 0 else (3, 't')
        elif n == 4:
            ncol = sum(1 for t in itertools.combinations(Tl, 3) if pl.det3(*t) == 0)
            if ncol == 0: r = (4, 'Q')
            elif ncol == 1: r = (4, 'T31')
            else:
                a, b, c, d = Tl
                r = (4, 'C', jclass(pl, cross_ratio(pl, None, a, b, c, d)))
        else:
            raise NotImplementedError
        self.cache[T] = r
        return r
