"""Proposition SR2 check: the union of two conics is a (k,4)-arc with k = 2q+1 (two conics meeting in one point), at least the lower end
of the cap-4 moment window 2q + 2.5 - sqrt(6q + 2.25), and for C >= 5 at least the lower end of the
cap-C window.  Conics x^2 = yz and x^2 = t*yz + u*z^2 for a few (t,u); report the best union."""
import math
from sets import plane

def window(q, C):
    b = (C + 1) * (q + 1) - q; c = C * (q * q + q + 1)
    d = b * b - 4 * c
    return ((b - math.sqrt(d)) / 2, (b + math.sqrt(d)) / 2) if d >= 0 else None

for q in [5, 7, 9, 11, 13, 17, 19, 23, 25, 27, 29, 31, 37]:
    P = plane(q); F = P.F
    def conic(t, u):
        out = set()
        for i, (x, y, z) in enumerate(P.pts):
            lhs = F.mul[x][x]
            rhs = F.add[F.mul[t][F.mul[y][z]]][F.mul[u][F.mul[z][z]]]
            if lhs == rhs:
                out.add(i)
        return out
    A = conic(1, 0); best = None
    for t in range(1, q):
        for u in range(q):
            B = conic(t, u)
            if B == A:
                continue
            U = sorted(A | B); mx = max(P.loads(U))
            if mx <= 4 and (best is None or len(U) > best[0]):
                best = (len(U), t, u)
    w4 = window(q, 4); w5 = window(q, 5)
    print(f'q={q:3d} best two-conic (k,4)-arc k={best[0]} (2q-2={2*q-2}); window C=4 [{w4[0]:.1f},{w4[1]:.1f}], C=5 [{w5[0]:.1f},{w5[1]:.1f}]', flush=True)
