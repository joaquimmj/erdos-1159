"""Prime-power YES sets: two graphs {(x, x^p)} u {(x, nu x^p)} (+ points at infinity) in PG(2,p^r).
For q = 3^r this gives cap 4 (W33/W38); for p odd, r >= 2, cap <= p+1.
Returns the first (nu, extra) with all loads in [1, cap].  Coordinates in the Field encoding of pg.py.
"""
import numpy as np
from pg import Field, Plane, loads_A


def twograph(PL, nu):
    F = PL.F; q = PL.q; p = F.p
    pts = []
    for x in range(q):
        y = F.pw(x, p)
        pts.append((1, x, y))          # affine (x,y) written as (1:x:y) in first-nonzero-1 form
        pts.append((1, x, int(F.mul[nu, y])))
    return set(PL.index_of(pts).tolist())


def find(q, cap):
    F = Field(q); PL = Plane(F)
    ideal = [(0, 1, z) for z in range(q)] + [(0, 0, 1)]
    vinf = int(PL.index_of([(0, 0, 1)])[0])   # direction of the 'vertical' x = const lines
    for nu in range(2, q):
        S = twograph(PL, nu)
        ld = loads_A(PL, np.array(sorted(S)))
        if ld.max() > cap:
            continue
        # missed lines: block them by ideal points if possible (greedy over ideal points)
        miss = np.where(ld == 0)[0]
        T = set(S)
        if len(miss):
            for e in ideal:
                ei = int(PL.index_of([e])[0])
                T2 = T | {ei}
                ld2 = loads_A(PL, np.array(sorted(T2)))
                if ld2.max() <= cap and (ld2 == 0).sum() < (loads_A(PL, np.array(sorted(T))) == 0).sum():
                    T = T2
                if loads_A(PL, np.array(sorted(T))).min() >= 1:
                    break
        ldT = loads_A(PL, np.array(sorted(T)))
        if ldT.min() >= 1 and ldT.max() <= cap:
            return PL, nu, np.array(sorted(T))
    return PL, None, None


if __name__ == '__main__':
    import sys
    for q, cap in [(9, 4), (27, 4), (81, 4), (25, 6), (49, 8)]:
        PL, nu, S = find(q, cap)
        if S is None:
            print(q, 'none'); continue
        ld = loads_A(PL, S)
        print(q, 'nu', nu, 's', len(S), 'loads', np.bincount(ld).tolist())
