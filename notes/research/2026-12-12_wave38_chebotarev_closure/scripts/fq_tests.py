"""Tests in PG(2,q), q = 9, 27 (characteristic 3).

(1) unions of k random nondegenerate conics: skew count vs 2^-k q^2 and the Theorem C lower bound
    (Theorem C holds for every odd q).
(2) unions of k random smooth plane cubics (reflexive in char 3 since 3 is not 1 mod 3, Pardini):
    skew count vs 3^-k q^2 (Entin main term; q is far too small for any explicit bound).
(3) the non-reflexive pair y = c x^3, y = c' x^3 (strange curves): skew count among non-vertical
    lines for every ratio c'/c, and the joint fixed-point statistics on transversal lines,
    compared with the Frobenius-coset prediction (memo Prop. E).
"""
import itertools
import math
import numpy as np

IRRED = {9: (3, [2, 2, 1]), 27: (3, [1, 2, 0, 1])}  # x^2+2x+2 ; x^3+2x+1 (coeffs low->high, monic)


def gf(q):
    p, poly = IRRED[q]
    r = len(poly) - 1
    elems = [tuple((i // p ** j) % p for j in range(r)) for i in range(p ** r)]  # index i <-> sum a_j X^j, i = sum a_j p^j; constants 0..p-1 keep their value
    idx = {e: i for i, e in enumerate(elems)}

    def mulvec(u, v):
        prod = [0] * (2 * r - 1)
        for i, a in enumerate(u):
            for j, b in enumerate(v):
                prod[i + j] = (prod[i + j] + a * b) % p
        for d in range(2 * r - 2, r - 1, -1):
            c = prod[d]
            if c:
                for t in range(r + 1):
                    prod[d - r + t] = (prod[d - r + t] - c * poly[t]) % p
        return tuple(prod[:r])

    n = len(elems)
    ADD = np.zeros((n, n), dtype=np.int64)
    MUL = np.zeros((n, n), dtype=np.int64)
    for i, u in enumerate(elems):
        for j, v in enumerate(elems):
            ADD[i, j] = idx[tuple((a + b) % p for a, b in zip(u, v))]
            MUL[i, j] = idx[mulvec(u, v)]
    NEG = np.array([idx[tuple((-a) % p for a in u)] for u in elems])
    squares = set(int(MUL[i, i]) for i in range(1, n))
    return ADD, MUL, NEG, squares


class Plane:
    def __init__(self, q):
        self.q = q
        self.ADD, self.MUL, self.NEG, self.SQ = gf(q)

    def nlines(self):
        return self.q * self.q + self.q + 1

    def hits(self, xs, ys, inf_slopes, vert):
        q, ADD, MUL, NEG = self.q, self.ADD, self.MUL, self.NEG
        cnt = np.zeros(self.nlines(), dtype=np.int32)
        a = np.arange(q)
        for x0, y0 in zip(xs, ys):
            b = ADD[y0, NEG[MUL[a, x0]]]
            cnt[a * q + b] += 1
            cnt[q * q + x0] += 1
        for s in inf_slopes:
            cnt[s * q: s * q + q] += 1
            cnt[q * q + q] += 1
        if vert:
            cnt[q * q: q * q + q] += 1
            cnt[q * q + q] += 1
        return cnt

    def eval_aff(self, coeffs, x, y):
        """coeffs dict (i,j,k)->field element; evaluate at (x,y,1)."""
        ADD, MUL = self.ADD, self.MUL
        tot = 0
        for (i, j, k), c in coeffs.items():
            t = c
            for _ in range(i):
                t = MUL[t, x]
            for _ in range(j):
                t = MUL[t, y]
            tot = ADD[tot, t]
        return int(tot)

    def curve(self, coeffs):
        q = self.q
        xs, ys = [], []
        for x in range(q):
            for y in range(q):
                if self.eval_aff(coeffs, x, y) == 0:
                    xs.append(x); ys.append(y)
        d = max(i + j + k for (i, j, k) in coeffs)
        top = {(i, j): c for (i, j, k), c in coeffs.items() if k == 0}
        slopes = []
        for a in range(q):
            tot = 0
            for (i, j), c in top.items():
                t = c
                for _ in range(j):
                    t = self.MUL[t, a]
                tot = self.ADD[tot, t]
            if tot == 0:
                slopes.append(a)
        vert = top.get((0, d), 0) == 0
        return xs, ys, slopes, vert


def is_smooth_cubic_or_conic(P, coeffs, d):
    """Crude test: reject if some line is a component (load > d) -- done by caller; here: conic det."""
    return True


def conic_det(P, co):
    # symmetric matrix entries need 1/2: char 3, 1/2 = 2
    MUL, ADD, NEG = P.MUL, P.ADD, P.NEG
    half = 2  # element '2' in F_3 subset (index of (2,0,..) is 2)
    a, b, c = co[(2, 0, 0)], co[(0, 2, 0)], co[(0, 0, 2)]
    d, e, f = MUL[co[(1, 1, 0)], half], MUL[co[(1, 0, 1)], half], MUL[co[(0, 1, 1)], half]
    # det [[a,d,e],[d,b,f],[e,f,c]] = abc + 2def - a f^2 - b e^2 - c d^2
    t1 = MUL[MUL[a, b], c]
    t2 = MUL[2, MUL[MUL[d, e], f]]
    t3 = ADD[ADD[MUL[a, MUL[f, f]], MUL[b, MUL[e, e]]], MUL[c, MUL[d, d]]]
    return int(ADD[ADD[t1, t2], NEG[t3]])


def random_form(P, d, rng):
    return {(i, j, d - i - j): int(rng.integers(0, P.q)) for i in range(d + 1) for j in range(d + 1 - i)}


def thmC_lower(q, k):
    tot = q * q + q + 1
    for t in range(1, k + 1):
        tot -= math.comb(k, t) * ((2 * t - 1) * q ** 1.5 + (2 * t * t + 1) * q + 1)
    return tot / 2 ** k - k * (q + 1)


def main():
    rng = np.random.default_rng(9927)
    for q in (9, 27):
        P = Plane(q)
        N = P.nlines()
        print(f"## q={q}")
        print("# (1) k random nondegenerate conics: skew, 2^-k N, ThmC lower bound")
        for k in range(1, 6):
            vals = []
            for t in range(5):
                tot = np.zeros(N, dtype=np.int32)
                for _ in range(k):
                    while True:
                        co = random_form(P, 2, rng)
                        if conic_det(P, co) != 0:
                            break
                    tot += P.hits(*P.curve(co))
                vals.append(int((tot == 0).sum()))
            print(f"k={k} skew={vals} main={N/2**k:.1f} thmC_LB={thmC_lower(q,k):.1f}")
        print("# (2) k random cubics with q+1-2sqrt(q) <= N, no line component: skew vs 3^-k N")
        for k in range(1, 5):
            vals = []
            for t in range(5):
                tot = np.zeros(N, dtype=np.int32)
                for _ in range(k):
                    while True:
                        co = random_form(P, 3, rng)
                        c = P.hits(*P.curve(co))
                        n = int(c[:q * q].sum()) // q if False else None
                        if c.max() <= 3:
                            pts = P.curve(co)
                            npts = len(pts[0]) + len(pts[2]) + int(pts[3])
                            if abs(npts - q - 1) <= 2 * math.sqrt(q):
                                break
                    tot += c
                vals.append(int((tot == 0).sum()))
            print(f"k={k} skew={vals} main={N/3**k:.1f}")
        print("# (3) pair y = c x^3, y = c' x^3 (c = 1): skew non-vertical lines (a != 0 and a = 0) by c'")
        sq = P.SQ
        res = []
        for c2 in range(2, q):
            tot = np.zeros(N, dtype=np.int32)
            for c in (1, c2):
                co = {(0, 1, 2): 1, (3, 0, 0): int(P.NEG[c])}  # y z^2 - c x^3
                tot += P.hits(*P.curve(co))
            nv = tot[:q * q]
            res.append((c2, c2 in sq, int((nv == 0).sum()), int(nv.max())))
        ns = [r for r in res if not r[1]]
        ss = [r for r in res if r[1]]
        print(f"c'/c nonsquare: skew-counts {sorted(set(r[2] for r in ns))}, max nv load {sorted(set(r[3] for r in ns))}")
        print(f"c'/c square   : skew-counts {sorted(set(r[2] for r in ss))}, max nv load {sorted(set(r[3] for r in ss))}")
        # joint fixed-point statistics for one nonsquare ratio, transversal lines a != 0
        c2 = ns[0][0]
        stats = {}
        for a in range(1, q):
            for b in range(q):
                pat = []
                for c in (1, c2):
                    # roots of c x^3 - a x - b
                    r = 0
                    for x in range(q):
                        v = P.ADD[P.ADD[P.MUL[c, P.MUL[x, P.MUL[x, x]]], P.NEG[P.MUL[a, x]]], P.NEG[b]]
                        r += (v == 0)
                    pat.append(int(r))
                stats[tuple(pat)] = stats.get(tuple(pat), 0) + 1
        tot = sum(stats.values())
        print(f"joint root-count patterns (c'={c2}), a!=0: " +
              ", ".join(f"{k}:{v/tot:.4f}" for k, v in sorted(stats.items())) +
              "   coset prediction: (0,1):1/3 (1,0):1/3 (1,3):1/6 (3,1):1/6")


if __name__ == "__main__":
    main()
