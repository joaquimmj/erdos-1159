# PG(2,q) toolkit for q = p^r (p prime, r <= 4): field tables, points, lines, incidence,
# semilinear collineations as permutations.  Points/lines normalised: first nonzero coordinate = 1.
import numpy as np, itertools

IRRED = {(3, 2): [1, 0, 1], (3, 3): [1, 2, 0, 1], (3, 4): [2, 1, 0, 0, 1],
         (2, 4): [1, 1, 0, 0, 1], (5, 2): [2, 1, 1], (2, 3): [1, 1, 0, 1]}  # low->high, monic

def factor(q):
    for p in range(2, q + 1):
        if q % p == 0:
            r, t = 0, q
            while t % p == 0:
                t //= p; r += 1
            assert t == 1
            return p, r

class GF:
    def __init__(self, q):
        self.q = q; p, r = factor(q); self.p, self.r = p, r
        tv = lambda a: [(a // p ** i) % p for i in range(r)]
        ti = lambda v: sum(int(c) * p ** i for i, c in enumerate(v))
        self.vec = np.array([tv(a) for a in range(q)], dtype=np.int64)  # F_p-coordinates
        self.add = np.array([[ti([(x + y) % p for x, y in zip(tv(a), tv(b))]) for b in range(q)] for a in range(q)])
        self.neg = np.array([ti([(-x) % p for x in tv(a)]) for a in range(q)])
        if r == 1:
            self.mul = np.array([[a * b % p for b in range(q)] for a in range(q)])
        else:
            f = IRRED[(p, r)]
            def pm(a, b):
                A, B = tv(a), tv(b); C = [0] * (2 * r - 1)
                for i in range(r):
                    for j in range(r):
                        C[i + j] = (C[i + j] + A[i] * B[j]) % p
                for d in range(2 * r - 2, r - 1, -1):
                    c = C[d]
                    if c:
                        for i in range(r + 1):
                            C[d - r + i] = (C[d - r + i] - c * f[i]) % p
                return ti(C[:r])
            self.mul = np.array([[pm(a, b) for b in range(q)] for a in range(q)])
        self.sub = np.array([[self.add[a, self.neg[b]] for b in range(q)] for a in range(q)])
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.nonzero(self.mul[a] == 1)[0][0])
        self.frob = np.array([self.pw(a, p) for a in range(q)])
        # primitive element
        for g in range(2, q):
            if len({self.pw(g, k) for k in range(q - 1)}) == q - 1:
                self.g = g; break
        else:
            self.g = 1 if q == 2 else 2

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = int(self.mul[r, a])
        return r

class PG:
    def __init__(self, q):
        F = self.F = GF(q); self.q = q
        pts = []
        for x in itertools.product(range(q), repeat=3):
            nz = [c for c in x if c]
            if nz and nz[0] == 1:
                pts.append(x)
        self.pts = np.array(pts, dtype=np.int64); self.N = len(pts)
        self.idx = {tuple(map(int, x)): i for i, x in enumerate(pts)}
        P = self.pts; M = F.mul; A = F.add
        lines = np.zeros((self.N, q + 1), dtype=np.int64)
        for i in range(self.N):  # line i has coefficient vector pts[i]
            a = P[i]
            d = A[A[M[a[0], P[:, 0]], M[a[1], P[:, 1]]], M[a[2], P[:, 2]]]
            lines[i] = np.nonzero(d == 0)[0]
        self.lines = lines
        self.pl = np.zeros((self.N, q + 1), dtype=np.int64)  # lines through each point
        cnt = np.zeros(self.N, dtype=np.int64)
        for L in range(self.N):
            for P_ in lines[L]:
                self.pl[P_, cnt[P_]] = L; cnt[P_] += 1

    def norm(self, v):
        v = [int(c) for c in v]
        for c in v:
            if c:
                ic = int(self.F.inv[c]); return tuple(int(self.F.mul[ic, t]) for t in v)
        raise ValueError

    def apply(self, Mx, e=0):
        """permutation of points under x -> Mx^(p^e) (column vector convention)."""
        F = self.F; P = self.pts.copy()
        for _ in range(e):
            P = F.frob[P]
        out = np.zeros((self.N, 3), dtype=np.int64)
        for i in range(3):
            acc = np.zeros(self.N, dtype=np.int64)
            for j in range(3):
                acc = F.add[acc, F.mul[Mx[i][j], P[:, j]]]
            out[:, i] = acc
        return np.array([self.idx[self.norm(o)] for o in out])

    def line_perm(self, perm):
        """induced permutation on lines (lines indexed by coefficient vectors)."""
        # line L -> line through images of two of its points
        out = np.zeros(self.N, dtype=np.int64)
        key = {}
        for L in range(self.N):
            key[tuple(sorted(self.lines[L][:2]))] = L
        setlines = [set(map(int, l)) for l in self.lines]
        for L in range(self.N):
            a, b = perm[self.lines[L][0]], perm[self.lines[L][1]]
            # find line through a and b
            la = set(map(int, self.pl[a])); lb = set(map(int, self.pl[b]))
            out[L] = (la & lb).pop()
        return out

    def loads(self, S):
        x = np.zeros(self.N, dtype=np.int64); x[list(S)] = 1
        return x[self.lines].sum(1)

def det3(F, M):
    m = F.mul; a = F.add; s = F.sub
    t1 = m[M[0][0], s[m[M[1][1], M[2][2]], m[M[1][2], M[2][1]]]]
    t2 = m[M[0][1], s[m[M[1][0], M[2][2]], m[M[1][2], M[2][0]]]]
    t3 = m[M[0][2], s[m[M[1][0], M[2][1]], m[M[1][1], M[2][0]]]]
    return int(a[s[t1, t2], t3])

def orbits(perms, N):
    seen = -np.ones(N, dtype=np.int64); orbs = []
    for i in range(N):
        if seen[i] >= 0: continue
        o = [i]; seen[i] = len(orbs); k = 0
        while k < len(o):
            u = o[k]; k += 1
            for pm in perms:
                v = int(pm[u])
                if seen[v] < 0:
                    seen[v] = len(orbs); o.append(v)
        orbs.append(o)
    return orbs, seen
