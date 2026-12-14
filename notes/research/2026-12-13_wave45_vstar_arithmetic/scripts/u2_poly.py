"""Search for U2 sets (O = (0:1:0) not in S, every line through O of load exactly 2) of the form
S = {(x, f(x))} u {(x, g(x))} u I,  I = two directions on l_inf,  f, g polynomials over GF(q).

Normalisation: the group (x,y) -> (x+b, y + d x + e) and y -> c y fixes O and every line through
it; it reduces f to 0, x^2 or x^3 (degree <= 3, characteristic != 3; in char 3 also x^3 + x^2
need not reduce, so for q = 3^r we take f in {0, x^2, x^3, x^3+x^2}).  g runs over all polynomials
of degree <= deg_g.  A line y = m x + c (slope m) meets S in N_f + N_g + [m in I] points.
usage: python3 u2_poly.py q deg_g
"""
import sys, itertools
import numpy as np
from plane import GF

q = int(sys.argv[1]); dg = int(sys.argv[2])
F = GF(q)
add = np.array(F.add); mul = np.array(F.mul); sub = np.array(F.sub)
X = np.arange(q)


def evalpoly(co):  # co[i] = coefficient of x^i
    v = np.zeros(q, dtype=np.int64)
    pw = np.zeros(q, dtype=np.int64)  # x^0
    pw[:] = 1
    for c in co:
        v = add[v, mul[c, pw]]
        pw = mul[pw, X]
    return v


def counts(v):
    # N[m, c] = #{x : v(x) = m x + c}: c = v(x) - m x
    N = np.zeros((q, q), dtype=np.int64)
    for m in range(q):
        cvals = sub[v, mul[m, X]]
        N[m] = np.bincount(cvals, minlength=q)
    return N


fs = [(0,), (0, 0, 1), (0, 0, 0, 1)]
if F.p == 3:
    fs.append((0, 0, 1, 1))
found = 0
tested = 0
for fco in fs:
    fv = evalpoly(fco)
    Nf = counts(fv)
    for gco in itertools.product(range(q), repeat=dg + 1):
        gv = evalpoly(gco)
        if np.any(gv == fv):
            continue
        tested += 1
        N = Nf + counts(gv)
        mn, mx = N.min(axis=1), N.max(axis=1)
        ok0 = (mn >= 1) & (mx <= 4)
        ok1 = (mx <= 3)
        # need exactly two slopes in I (I subset ok1), all others ok0
        bad = np.where(~ok0)[0]
        if len(bad) > 2 or not all(ok1[b] for b in bad):
            continue
        cand = [m for m in range(q) if ok1[m]]
        for I in itertools.combinations(cand, 2):
            if all(m in I for m in bad):
                found += 1
                if found <= 5:
                    print('U2 q=%d f=%s g=%s I(slopes)=%s' % (q, fco, gco, I), flush=True)
                break
print('q=%d deg_g=%d tested=%d found=%d' % (q, dg, tested, found))
