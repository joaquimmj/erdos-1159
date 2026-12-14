"""GF(p^k) (k <= 3) and PG(2,q) in coordinates, with collineation groups.
Independent of gf.py.  Elements are ints 0..q-1 (base-p digits = coefficients)."""
import itertools
import numpy as np


def _polymulmod(a, b, mod, p):
    k = len(mod) - 1
    prod = [0] * (2 * k)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                prod[i + j] = (prod[i + j] + x * y) % p
    for d in range(2 * k - 1, k - 1, -1):
        c = prod[d]
        if c:
            for i in range(k + 1):
                prod[d - k + i] = (prod[d - k + i] - c * mod[i]) % p
    return prod[:k]


def _irreducible(p, k):
    if k == 1:
        return [0, 1]
    for coeffs in itertools.product(range(p), repeat=k):
        mod = list(coeffs) + [1]
        if mod[0] == 0:
            continue
        # irreducible for k <= 3 iff no root (k=2,3); for k=2,3 that suffices
        if all(sum(c * pow(x, i, p) for i, c in enumerate(mod)) % p for x in range(p)):
            return mod
    raise ValueError


class GF:
    def __init__(self, p, k=1):
        assert k <= 3
        self.p, self.k, self.q = p, k, p ** k
        q = self.q
        self.mod = _irreducible(p, k)
        dig = lambda a: [(a // p ** i) % p for i in range(k)]
        und = lambda d: sum(c * p ** i for i, c in enumerate(d))
        D = [dig(a) for a in range(q)]
        self.add = np.array([[und([(x + y) % p for x, y in zip(D[a], D[b])]) for b in range(q)] for a in range(q)], dtype=np.int64)
        self.neg = np.array([und([(-x) % p for x in D[a]]) for a in range(q)], dtype=np.int64)
        self.mul = np.array([[und(_polymulmod(D[a], D[b], self.mod, p)) for b in range(q)] for a in range(q)], dtype=np.int64)
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.where(self.mul[a] == 1)[0][0])
        assert all(self.mul[a, self.inv[a]] == 1 for a in range(1, q))
        # Frobenius x -> x^p
        self.frob = np.array([self.pw(a, p) for a in range(q)], dtype=np.int64)
        # a primitive element
        for g in range(2, q):
            if self.order(g) == q - 1:
                self.gen = g
                break
        else:
            self.gen = 1 if q == 2 else None

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = int(self.mul[r, a])
        return r

    def order(self, a):
        if a == 0:
            return 0
        r, n = a, 1
        while r != 1:
            r = int(self.mul[r, a]); n += 1
        return n


class Plane:
    """PG(2,q): points/lines as normalised triples (last nonzero coord = 1, first nonzero... ) """
    def __init__(self, F):
        self.F = F
        q = F.q
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((x, y, 1))
        for x in range(q):
            pts.append((x, 1, 0))
        pts.append((1, 0, 0))
        self.pts = pts
        self.idx = {P: i for i, P in enumerate(pts)}
        self.N = len(pts)
        P = np.array(pts, dtype=np.int64)
        self.P = P
        # lines: same normalisation of [a:b:c]; incidence a x + b y + c z = 0
        lines = []
        mul, add = F.mul, F.add
        for (a, b, c) in pts:
            v = add[add[mul[a, P[:, 0]], mul[b, P[:, 1]]], mul[c, P[:, 2]]]
            lines.append(np.where(v == 0)[0])
        self.lines = np.array(lines)
        assert self.lines.shape == (self.N, q + 1)

    def normalise(self, v):
        F = self.F
        x, y, z = v
        if z:
            iz = F.inv[z]; return self.idx[(int(F.mul[x, iz]), int(F.mul[y, iz]), 1)]
        if y:
            iy = F.inv[y]; return self.idx[(int(F.mul[x, iy]), 1, 0)]
        return self.idx[(1, 0, 0)]

    def apply(self, M, frob=0):
        """permutation of points induced by v -> M (v^(p^frob))"""
        F = self.F
        P = self.P
        if frob:
            P = P.copy()
            for _ in range(frob):
                P = F.frob[P]
        mul, add = F.mul, F.add
        out = np.zeros((self.N, 3), dtype=np.int64)
        for r in range(3):
            out[:, r] = add[add[mul[M[r][0], P[:, 0]], mul[M[r][1], P[:, 1]]], mul[M[r][2], P[:, 2]]]
        return np.array([self.normalise(tuple(o)) for o in out], dtype=np.int64)

    def loads(self, S):
        ind = np.zeros(self.N, dtype=np.int64); ind[list(S)] = 1
        return ind[self.lines].sum(1)


def matmul(F, A, B):
    return [[int(F.add[F.add[F.mul[A[i][0], B[0][j]], F.mul[A[i][1], B[1][j]]], F.mul[A[i][2], B[2][j]]]) for j in range(3)] for i in range(3)]


def orbits(N, perms):
    parent = list(range(N))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for g in perms:
        for i in range(N):
            a, b = find(i), find(int(g[i]))
            if a != b:
                parent[a] = b
    lab = {}
    orb = np.array([lab.setdefault(find(i), len(lab)) for i in range(N)])
    return orb


def group_closure_size(N, perms, cap=100000):
    """order of permutation group generated (brute force, small groups only)"""
    ident = tuple(range(N))
    seen = {ident}; frontier = [np.arange(N)]
    gens = [np.asarray(g) for g in perms]
    while frontier:
        nf = []
        for h in frontier:
            for g in gens:
                k = g[h]
                t = tuple(k)
                if t not in seen:
                    seen.add(t); nf.append(k)
                    if len(seen) > cap:
                        return None
        frontier = nf
    return len(seen)


def energy_affine(Pl, S, ell):
    """E_+ of S minus line ell, in the affine chart where ell is the line at infinity.
    Chart: choose projective map sending ell to z=0 (via a basis change)."""
    F = Pl.F
    q = F.q
    # line coefficients
    a, b, c = Pl.pts[ell]
    # find matrix M with M^{-T} sending [a,b,c] to [0,0,1]: i.e. new z' = a x + b y + c z
    # pick two more independent forms
    cand = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    # simple robust selection
    for e1, e2 in itertools.combinations(cand, 2):
        if det3(F, [e1, e2, (a, b, c)]) != 0:
            M = [list(e1), list(e2), [a, b, c]]
            break
    A = []
    for i in S:
        x, y, z = Pl.pts[i]
        v = [int(F.add[F.add[F.mul[M[r][0], x], F.mul[M[r][1], y]], F.mul[M[r][2], z]]) for r in range(3)]
        if v[2] == 0:
            continue
        iz = F.inv[v[2]]
        A.append(int(F.mul[v[0], iz]) * q + int(F.mul[v[1], iz]))
    return energy_set(F, A), len(A)


def det3(F, M):
    m, ad, ng = F.mul, F.add, F.neg
    def t(i, j, k):
        return int(m[m[M[0][i], M[1][j]], M[2][k]])
    pos = ad[ad[t(0, 1, 2), t(1, 2, 0)], t(2, 0, 1)]
    neg = ad[ad[t(2, 1, 0), t(0, 2, 1)], t(1, 0, 2)]
    return int(ad[pos, ng[neg]])


def energy_set(F, A):
    """additive energy of A subset F_q^2 given as codes x*q+y; via difference counting"""
    q = F.q
    A = np.array(A, dtype=np.int64)
    x, y = A // q, A % q
    # differences
    dx = F.add[x[:, None], F.neg[x][None, :]]
    dy = F.add[y[:, None], F.neg[y][None, :]]
    code = (dx * q + dy).ravel()
    r = np.bincount(code, minlength=q * q)
    return int((r.astype(np.int64) ** 2).sum())
