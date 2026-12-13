"""Point sets for the wave-38 joint-uncertainty tests.

Plane(F): PG(2,q) with normalised homogeneous points, incidence matrix, collineations.
Readers for the repository witnesses, the q = 9 Baer subplane and Hermitian unital, the q = 27
two-graph set, uniform random sets, and a simple min-conflicts local search for (1..C)-sets.
gf.py is a verbatim copy of the wave-35 toolkit (GF(q) tables with trace).
Paths are relative to the repository root (run the scripts from there)."""
import os, random
import numpy as np
from gf import GF

ROOT = os.getcwd()


class Plane:
    def __init__(self, F):
        self.F = F
        q = F.q
        self.pts = [(a, b, 1) for a in range(q) for b in range(q)] + [(1, m, 0) for m in range(q)] + [(0, 1, 0)]
        self.idx = {P: i for i, P in enumerate(self.pts)}
        P = np.array(self.pts)
        n = len(self.pts)
        self.n = n
        inc = np.zeros((n, n), dtype=bool)
        for j, L in enumerate(self.pts):          # lines use the same coordinate list (dual)
            v = F.add[F.add[F.mul[P[:, 0], L[0]], F.mul[P[:, 1], L[1]]], F.mul[P[:, 2], L[2]]]
            inc[:, j] = (v == 0)
        self.inc = inc
        self.lines_through = [np.nonzero(inc[i])[0] for i in range(n)]
        self.points_on = [np.nonzero(inc[:, j])[0] for j in range(n)]

    def norm(self, v):
        F = self.F
        if v[2]:
            i = F.inv[v[2]]
            return tuple(int(F.mul[x, i]) for x in v)
        if v[0]:
            i = F.inv[v[0]]
            return tuple(int(F.mul[x, i]) for x in v)
        i = F.inv[v[1]]
        return tuple(int(F.mul[x, i]) for x in v)

    def loads(self, S):
        x = np.zeros(self.n, dtype=np.int64)
        x[list(S)] = 1
        return x @ self.inc.astype(np.int64)

    def apply(self, M, S):
        """image of the point set S under the matrix M (3x3 over F, acting on column vectors)."""
        F = self.F
        out = []
        for i in S:
            v = self.pts[i]
            w = []
            for r in range(3):
                s = 0
                for c in range(3):
                    s = F.add[s, F.mul[M[r][c], v[c]]]
                w.append(int(s))
            out.append(self.idx[self.norm(w)])
        return sorted(out)

    def random_matrix(self, rng):
        F = self.F
        while True:
            M = [[rng.randrange(F.q) for _ in range(3)] for _ in range(3)]
            # determinant
            m = F.mul; a = F.add; ng = F.neg
            def sub(x, y): return a[x, ng[y]]
            d = sub(m[M[0][0], sub(m[M[1][1], M[2][2]], m[M[1][2], M[2][1]])],
                    m[M[0][1], sub(m[M[1][0], M[2][2]], m[M[1][2], M[2][0]])])
            d = a[d, m[M[0][2], sub(m[M[1][0], M[2][1]], m[M[1][1], M[2][0]])]]
            if d:
                return M

    def chart(self, S):
        """affine part A (q x q bool, A[x,y]) and ideal indicator I (index m: point (1,m,0); index q: (0,1,0))."""
        q = self.F.q
        A = np.zeros((q, q), dtype=bool)
        I = np.zeros(q + 1, dtype=bool)
        for i in S:
            a, b, c = self.pts[i]
            if c:
                A[a, b] = True
            elif a:
                I[b] = True
            else:
                I[q] = True
        return A, I


def read_triples(path):
    T = []
    for line in open(os.path.join(ROOT, path)):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        T.append(tuple(map(int, line.split()[:3])))
    return T


def from_triples(Pl, T):
    q = Pl.F.q
    return sorted({Pl.idx[Pl.norm([x % q for x in t])] for t in T})


def baer(Pl):
    F = Pl.F
    sub = [a for a in range(F.q) if F._pow(a, F.p) == a]
    S = set()
    for a in sub:
        for b in sub:
            for c in sub:
                if (a, b, c) != (0, 0, 0):
                    S.add(Pl.idx[Pl.norm([a, b, c])])
    return sorted(S)


def hermitian(Pl):
    F = Pl.F
    e = int(round(F.q ** 0.5)) + 1
    return [i for i, (a, b, c) in enumerate(Pl.pts)
            if F.add[F.add[F._pow(a, e), F._pow(b, e)], F._pow(c, e)] == 0]


def two_graph(Pl):
    """{(x, +-x^3)} in AG(2,27) plus one ideal point chosen to minimise the maximum load (as in wave 35)."""
    F = Pl.F
    S = set()
    for x in range(F.q):
        c = F.mul[x, F.mul[x, x]]
        S.add(Pl.idx[(x, int(c), 1)])
        S.add(Pl.idx[(x, int(F.neg[c]), 1)])
    best = None
    for j in range(F.q * F.q, Pl.n):
        T = S | {j}
        ld = Pl.loads(T)
        if ld.min() >= 1 and (best is None or ld.max() < best[0]):
            best = (ld.max(), sorted(T))
    return best[1]


def random_set(Pl, k, rng):
    return sorted(rng.sample(range(Pl.n), k))


def local_search(Pl, C, size, rng, steps=200000):
    """min-conflicts search for a (1..C)-set of the given size; returns a sorted list or None.
    Cost = sum over lines of max(0, 1-load) + max(0, load-C). Moves: swap one point in, one out."""
    n = Pl.n
    inc = Pl.inc
    S = set(rng.sample(range(n), size))
    ld = Pl.loads(S)

    def cost_of(l):
        return np.maximum(0, 1 - l).sum() + np.maximum(0, l - C).sum()

    cost = cost_of(ld)
    for it in range(steps):
        if cost == 0:
            return sorted(S)
        bad = np.nonzero((ld < 1) | (ld > C))[0]
        L = bad[rng.randrange(len(bad))]
        pts = Pl.points_on[L]
        best = None
        if ld[L] < 1:
            cand = [x for x in pts if x not in S]
            xin = cand[rng.randrange(len(cand))]
            for xout in rng.sample(sorted(S), min(40, len(S))):
                nl = ld + inc[xin] - inc[xout]
                c = cost_of(nl)
                if best is None or c < best[0]:
                    best = (c, xin, xout, nl)
        else:
            cand = [x for x in pts if x in S]
            xout = cand[rng.randrange(len(cand))]
            outside = [x for x in range(n) if x not in S]
            for xin in rng.sample(outside, min(40, len(outside))):
                nl = ld + inc[xin] - inc[xout]
                c = cost_of(nl)
                if best is None or c < best[0]:
                    best = (c, xin, xout, nl)
        c, xin, xout, nl = best
        if c <= cost or rng.random() < 0.02:
            S.discard(xout)
            S.add(xin)
            ld = nl
            cost = c
    return None


PRIME_WITNESSES = [
    ("results/q7_cap4.txt", 7, 4),
    ("results/q11_cap4.txt", 11, 4),
    ("results/q13_cap5.txt", 13, 5),
    ("results/q17_cap5.txt", 17, 5),
    ("results/q19_cap5.txt", 19, 5),
    ("notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/PG2_23_cap5_s55_1.txt", 23, 5),
    ("notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/PG2_29_cap5_s78_1.txt", 29, 5),
    ("notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p31_K5_octa.txt", 31, 5),
    ("notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt", 41, 5),
    ("notes/research/2026-12-11_sweep_p41_151/witnesses/p59_K7.txt", 59, 7),
    ("notes/research/2026-12-11_sweep_p41_151/witnesses/p101_K7.txt", 101, 7),
]
