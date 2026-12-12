"""Small-excess line-free t-fold blocking sets in PG(2,p), p prime (upper bounds for any true
'Ball-type' theorem |B| >= (t + kappa)(p+1)).

(a) Conic exterior: the external points of a conic form a line-free ((p-1)/2)-fold blocking set of size
    p(p+1)/2 = ((p-1)/2 + 1/2)(p+1): Ball's bound is attained (checked for the listed p).
(b) Random set of density rho, then greedy deletion of points whose lines all keep >= t points
    (keeps fold >= t and line-freeness): excess E = |B| - t(p+1), reported in units of p and p^2 for the
    fold ratios t/p met at the window centres of C = 5, 6, 7 (0.375, 0.40, 0.4167).
"""
import sys
import numpy as np
from plane import GF, Plane


def conic_exterior(Pl):
    F, q = Pl.F, Pl.q
    on = np.zeros(Pl.n, dtype=bool)
    for i in range(Pl.n):
        x, y, z = Pl.coords(i)
        if (F.mul[x, x] + F.mul[y, y] - F.mul[z, z]) % q == 0 if F.r == 1 else False:
            on[i] = True
    # external point: on exactly 2 tangent lines; tangent line = line with exactly 1 conic point
    cl = on[Pl.LP].sum(1)
    tang = (cl == 1)
    ext = (tang[Pl.LP].sum(1) == 2) & ~on
    return ext


def greedy_tfold(Pl, rho, t, rng):
    q = Pl.q
    B = rng.random(Pl.n) < rho
    cnt = B[Pl.LP].sum(1)
    if cnt.min() < t or cnt.max() == q + 1:
        return None
    for P in rng.permutation(np.flatnonzero(B)):
        Ls = Pl.LP[P]
        if (cnt[Ls] > t).all():
            B[P] = False; cnt[Ls] -= 1
    return B, cnt


def main():
    for p in (11, 13, 31, 61, 101):
        Pl = Plane(GF(p))
        E = conic_exterior(Pl)
        cnt = E[Pl.LP].sum(1)
        t = int(cnt.min())
        print(f'conic exterior p={p}: |B|={int(E.sum())} fold={t} (=(p-1)/2: {t == (p-1)//2}) '
              f'line-free={int(cnt.max()) < p+1} excess/(p+1) = {(E.sum() - t*(p+1))/(p+1):.3f}')
    sys.stdout.flush()
    rng = np.random.default_rng(20261212)
    for p in (101, 151, 211):
        Pl = Plane(GF(p))
        for alpha in (0.375, 0.40, 0.4167):
            t = int(round(alpha * p))
            best = None
            for rho in np.linspace(alpha + 0.02, alpha + 0.20, 10):
                r = greedy_tfold(Pl, rho, t, rng)
                if r is None:
                    continue
                B, cnt = r
                ex = int(B.sum()) - t * (p + 1)
                if best is None or ex < best[0]:
                    best = (ex, rho, int(cnt.min()), int(cnt.max()))
            if best:
                ex = best[0]
                print(f'random+greedy p={p} t={t} ({t/p:.3f}p): excess {ex} = {ex/p:.2f} p = {ex/p**2:.4f} p^2 '
                      f'(rho={best[1]:.3f}, fold={best[2]}, max line count={best[3]} < p+1)')
            sys.stdout.flush()


if __name__ == '__main__':
    main()
