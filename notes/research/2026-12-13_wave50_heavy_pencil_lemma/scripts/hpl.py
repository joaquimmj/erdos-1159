"""Heavy-pencil lemma toolkit (W50-heavy-pencil-lemma).

GF(q), q = p^r <= 243, by tables; PG(2,q) with points normalised (first nonzero coordinate = 1).
Two independent checkers for line loads and pencil profiles:

  A: loads of ALL lines by table dot products (line x point incidence, chunked); the pencil
     profile at V is read off by enumerating the lines through V (points of the dual line).
  B: projection from V: for every P in S minus {V}, the line V x P (cross product), normalised
     with the LAST nonzero coordinate = 1 (a different normalisation from A), multiplicities by
     sorting; [V in S] added.

Both return, for every point V, the multiset of loads of the q+1 lines through V
(B only for lines carrying >= 1 point of S minus {V}; the rest have load [V in S]).
"""
import re
import numpy as np


def factor_pp(q):
    for p in range(2, q + 1):
        if q % p == 0:
            r, t = 0, q
            while t % p == 0:
                t //= p; r += 1
            assert t == 1, 'not a prime power'
            return p, r


class GF:
    def __init__(self, q):
        self.q = q
        p, r = factor_pp(q)
        self.p, self.r = p, r
        if r == 1:
            a = np.arange(q)
            self.add = (a[:, None] + a[None, :]) % q
            self.mul = (a[:, None] * a[None, :]) % q
        else:
            # find a monic irreducible polynomial of degree r over F_p (brute force)
            def digits(x):
                return [(x // p ** i) % p for i in range(r)]
            def num(d):
                return sum(int(c) * p ** i for i, c in enumerate(d))
            irr = None
            for tail in range(p ** r):
                f = digits(tail) + [1]          # f = X^r + sum tail_i X^i
                # irreducible iff no root and (for r <= 5) no factor of degree <= r//2
                if self._irreducible(f, p, r):
                    irr = f; break
            self.irr = irr
            D = np.array([digits(x) for x in range(q)])
            self.add = np.array([[num((D[x] + D[y]) % p) for y in range(q)] for x in range(q)])
            mul = np.zeros((q, q), dtype=np.int64)
            for x in range(q):
                for y in range(x, q):
                    prod = [0] * (2 * r - 1)
                    for i in range(r):
                        if D[x][i]:
                            for j in range(r):
                                prod[i + j] = (prod[i + j] + D[x][i] * D[y][j]) % p
                    for k in range(2 * r - 2, r - 1, -1):
                        c = prod[k]
                        if c:
                            for i in range(r):
                                prod[k - r + i] = (prod[k - r + i] - c * irr[i]) % p
                            prod[k] = 0
                    mul[x, y] = mul[y, x] = num(prod[:r])
            self.mul = mul
        self.neg = np.array([int(np.where(self.add[x] == 0)[0][0]) for x in range(q)])
        inv = np.zeros(q, dtype=np.int64)
        for x in range(1, q):
            inv[x] = int(np.where(self.mul[x] == 1)[0][0])
        self.inv = inv
        self.sub = self.add[:, self.neg]          # sub[x, y] = x - y
        # Frobenius x -> x^p
        self.frob = np.array([self.pow(x, p) for x in range(q)])

    @staticmethod
    def _irreducible(f, p, r):
        # test by checking no polynomial of degree 1..r//2 divides f (brute force, tiny cases)
        def polymod(a, b):
            a = a[:]
            while len(a) >= len(b) and any(a):
                if a[-1] == 0:
                    a.pop(); continue
                c = a[-1] * pow(b[-1], p - 2, p) % p
                sh = len(a) - len(b)
                for i in range(len(b)):
                    a[sh + i] = (a[sh + i] - c * b[i]) % p
                a.pop()
            return a
        for d in range(1, r // 2 + 1):
            for t in range(p ** d):
                g = [(t // p ** i) % p for i in range(d)] + [1]
                rem = polymod(f, g)
                if not any(rem):
                    return False
        return True

    def pow(self, x, e):
        y = 1
        for _ in range(e):
            y = int(self.mul[y, x])
        return y


class Plane:
    def __init__(self, q):
        self.F = F = GF(q)
        self.q = q
        pts = [(0, 0, 1)] + [(0, 1, z) for z in range(q)] + [(1, y, z) for y in range(q) for z in range(q)]
        self.pts = np.array(pts, dtype=np.int64)
        self.N = len(pts)
        self.idx = {tuple(P): i for i, P in enumerate(pts)}
        # index arithmetic: first-nonzero-normalised coordinates -> index
        self.code = np.full(q ** 3, -1, dtype=np.int64)
        for i, (a, b, c) in enumerate(pts):
            self.code[a * q * q + b * q + c] = i

    def norm_first(self, V):
        """normalise rows of V (k x 3) to first nonzero = 1; returns indices (-1 for zero rows)."""
        F, q = self.F, self.q
        V = np.asarray(V)
        piv = np.where(V[:, 0] != 0, V[:, 0], np.where(V[:, 1] != 0, V[:, 1], V[:, 2]))
        zero = (V == 0).all(1)
        piv = np.where(zero, 1, piv)
        iv = F.inv[piv]
        W = F.mul[V, iv[:, None]]
        out = self.code[W[:, 0] * q * q + W[:, 1] * q + W[:, 2]]
        out[zero] = -1
        return out

    def dot(self, L, P):
        """L: (m x 3), P: (k x 3) -> m x k matrix of L.P"""
        F = self.F
        t = F.mul[L[:, None, 0], P[None, :, 0]]
        t = F.add[t, F.mul[L[:, None, 1], P[None, :, 1]]]
        t = F.add[t, F.mul[L[:, None, 2], P[None, :, 2]]]
        return t

    def cross(self, U, W):
        F = self.F
        def m(a, b):
            return F.mul[a, b]
        x = F.sub[m(U[:, 1], W[:, 2]), m(U[:, 2], W[:, 1])]
        y = F.sub[m(U[:, 2], W[:, 0]), m(U[:, 0], W[:, 2])]
        z = F.sub[m(U[:, 0], W[:, 1]), m(U[:, 1], W[:, 0])]
        return np.stack([x, y, z], 1)


def loads_A(PL, S, chunk=4000):
    """loads of all N lines (line i has coordinates PL.pts[i])."""
    P = PL.pts[S]
    ld = np.zeros(PL.N, dtype=np.int64)
    for a in range(0, PL.N, chunk):
        D = PL.dot(PL.pts[a:a + chunk], P)
        ld[a:a + chunk] = (D == 0).sum(1)
    return ld


def lines_through_all(PL):
    """for every point V, the indices of the q+1 lines through V (= points of the dual line V)."""
    q = PL.q
    out = np.zeros((PL.N, q + 1), dtype=np.int64)
    for a in range(0, PL.N, 2000):
        D = PL.dot(PL.pts[a:a + 2000], PL.pts)      # V . L
        for i in range(D.shape[0]):
            out[a + i] = np.where(D[i] == 0)[0]
    return out


def profile_A(PL, S, LT=None):
    ld = loads_A(PL, S)
    if LT is None:
        LT = lines_through_all(PL)
    return ld, ld[LT]          # N x (q+1) pencil loads


def profile_B(PL, S):
    """pencil loads by projection; normalisation last-nonzero = 1, sorted counts."""
    F, q = PL.F, PL.q
    P = PL.pts[S]
    inS = np.zeros(PL.N, bool); inS[S] = True
    prof = np.zeros((PL.N, q + 1), dtype=np.int64)
    for v in range(PL.N):
        V = PL.pts[v]
        others = P[~(P == V).all(1)]
        L = PL.cross(np.broadcast_to(V, others.shape), others)
        # normalise last nonzero = 1
        piv = np.where(L[:, 2] != 0, L[:, 2], np.where(L[:, 1] != 0, L[:, 1], L[:, 0]))
        W = F.mul[L, F.inv[piv][:, None]]
        key = W[:, 0] * q * q + W[:, 1] * q + W[:, 2]
        _, cnt = np.unique(key, return_counts=True)
        base = int(inS[v])
        row = np.full(q + 1, base, dtype=np.int64)
        row[:len(cnt)] = cnt + base
        prof[v] = np.sort(row)[::-1]
    return prof


def h_from_profile(prof, t):
    return (prof >= t).sum(1)


def read_points(path):
    pts = []
    with open(path, errors='ignore') as fh:
        for line in fh:
            s = line.strip()
            if s.startswith('c points'):
                pts += [tuple(int(x) for x in m) for m in re.findall(r'(\d+),(\d+),(\d+)', s)]
                continue
            if not s or s[0] in '#c%':
                continue
            parts = s.replace(',', ' ').replace('(', ' ').replace(')', ' ').split()
            if len(parts) == 3 and all(x.lstrip('-').isdigit() for x in parts):
                pts.append(tuple(int(x) for x in parts))
    return pts


def to_indices(PL, pts):
    A = np.array(pts, dtype=np.int64) % PL.q
    idx = PL.norm_first(A)
    assert (idx >= 0).all()
    return np.unique(idx)
