"""Covering and bijective centres of plane cubics (memo section 3, 'prime vs char 3').
For a cubic point set X (smooth points; a cusp/node is not in X) and a point P not in X:
   miss(P) = #lines through P with no point of X,   one(P) = #lines through P with exactly one.
P is a COVERING centre if miss(P) = 0 and BIJECTIVE if one(P) = q+1.
Prop O needs a bijective centre (or a covering centre with one(P) large).
Usage: python3 centres.py > ../out/centres.txt"""
import random
import sys

from gfq import *

rng = random.Random(77)


MONO = [(3,0,0),(0,3,0),(0,0,3),(2,1,0),(2,0,1),(1,2,0),(0,2,1),(1,0,2),(0,1,2),(1,1,1)]


def ev(F, coef, pt):
    m, a = F.mul, F.add
    tot = 0
    for c, e in zip(coef, MONO):
        if c:
            t = c
            for v, k in zip(pt, e):
                for _ in range(k):
                    t = int(m[t, v])
            tot = int(a[tot, t])
    return tot


def partial(F, coef, i):
    """coefficients of d/dx_i as a cubic-shaped list over quadratic monomials (returned as function)."""
    p = F.p
    def f(pt):
        m, a = F.mul, F.add
        tot = 0
        for c, e in zip(coef, MONO):
            if c and e[i] % p:
                cc = c
                for _ in range(e[i] - 1):
                    cc = int(a[cc, c])  # e[i] * c
                t = cc
                for j, (v, k) in enumerate(zip(pt, e)):
                    for _ in range(k - (1 if j == i else 0)):
                        t = int(m[t, v])
                tot = int(a[tot, t])
        return tot
    return f


def census(P, X, label, extra=None):
    Xs = set(X)
    L = P.loads(X)
    q = P.q
    cov = bij = near = 0
    best = (10 ** 9, None, 0)
    hm = []
    for pt in P.points():
        if pt in Xs:
            continue
        ls = P.lines_through(pt)
        m = int(np.sum(L[ls] == 0))
        o = int(np.sum(L[ls] == 1))
        hm.append(m)
        if m == 0:
            cov += 1
            if o == q + 1:
                bij += 1
        if m <= 1 and o >= q:
            near += 1
        if m < best[0]:
            best = (m, pt, o)
    hm = np.array(hm)
    return '%-40s q=%3d |X|=%3d covering=%3d bijective=%3d near-bijective(miss<=1,one>=q)=%3d min miss=%d mean miss/(q+1)=%.3f' % (
        label, q, len(X), cov, bij, near, best[0], hm.mean() / (q + 1))


def smooth(F, coef, pts):
    """no singular point over F_q (adequate for absolutely irreducible cubics with |X| in the Hasse range)."""
    ds = [partial(F, coef, i) for i in range(3)]
    for pt in pts:
        if ev(F, coef, pt) == 0 and all(d(pt) == 0 for d in ds):
            return False
    return True


def main():
    for (p, r) in [(5, 1), (7, 1), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1), (29, 1), (31, 1), (37, 1), (41, 1),
                   (43, 1), (47, 1), (53, 1), (59, 1), (61, 1), (3, 2), (3, 3), (3, 4), (2, 3), (2, 5), (5, 2), (7, 2)]:
        F = GF(p, r)
        P = PlaneQ(F)
        q = F.q
        pts = P.points()
        if p != 3:
            coef = [1, 1, 1] + [0] * 7
            X = [pt for pt in pts if ev(F, coef, pt) == 0]
            print(census(P, X, 'Fermat (smooth) q mod 3 = %d' % (q % 3)))
        neg1 = int(F.neg[1])
        coef = [neg1, 0, 0, 0, 0, 0, 0, 0, 1, 0]  # -x^3 + y z^2
        X = [pt for pt in pts if ev(F, coef, pt) == 0 and pt != (0, 1, 0)]
        print(census(P, X, 'cuspidal yz2=x3 minus cusp'))
        done = tries = 0
        hb = 2 * q ** 0.5 + 1
        while done < 3 and tries < 400:
            tries += 1
            coef = [rng.randrange(q) for _ in range(10)]
            X = [pt for pt in pts if ev(F, coef, pt) == 0]
            if abs(len(X) - (q + 1)) > hb or not smooth(F, coef, X):
                continue
            print(census(P, X, 'random smooth cubic #%d' % (done + 1)))
            done += 1
        sys.stdout.flush()
        print()


if __name__ == '__main__':
    main()
