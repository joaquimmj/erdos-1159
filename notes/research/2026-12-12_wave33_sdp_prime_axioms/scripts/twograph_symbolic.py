"""Two-graph (1..4)-sets S_q = {(x, x^3)} u {(x, -x^3)} u {(0:1:0)} in PG(2,q), q = 3^r, r odd.

(1) Closed-form line type (proved in memo Sec. 3 by the F_3-linearity of x -> x^3 -+ m x):
      s = 2q, t1 = 2q(q-1)/3 + 2, t2 = q, t3 = 2(q-1), t4 = (q-1)(q-3)/3.
(2) Symbolic check of the three moment identities.
(3) Symbolic margins of the prime-only counting axioms (Blokhuis, Ball on U = {x_L >= 2} and on
    U_23 = {x_L in {2,3}}), with the floor fold and with the true fold.
(4) Numerical confirmation at q = 27 and q = 243 (full incidence computation): line type, the
    true fold min_P |U n P*|, minimality (every point of S on a tangent), line-freeness of U.
"""
import sys
import numpy as np
import sympy as sp
from plane import GF, Plane, two_graph

q = sp.symbols('q', positive=True)
s = 2 * q
t = {1: 2 * q * (q - 1) / 3 + 2, 2: q, 3: 2 * (q - 1), 4: (q - 1) * (q - 3) / 3}
N = q ** 2 + q + 1
print('moment identities (should be 0 0 0):',
      sp.simplify(sum(t.values()) - N),
      sp.simplify(sum(j * t[j] for j in t) - s * (q + 1)),
      sp.simplify(sum(j * (j - 1) * t[j] for j in t) - s * (s - 1)))
T = s - q - 1                                   # = q - 1 = 2 (mod 3) for q = 3^r
U = t[2] + t[3] + t[4]
fold = (T + 1) / 3                              # ceil(T/3) since T = 2 mod 3; = q/3
print('|U| =', sp.expand(U), ' floor fold =', sp.simplify(fold))
print('Blokhuis margin s - 3(q+1)/2 =', sp.expand(s - sp.Rational(3, 2) * (q + 1)))
print('Ball margin on U, |U| - (fold+1/2)(q+1) =', sp.factor(sp.expand(U - (fold + sp.Rational(1, 2)) * (q + 1))))
print('excess E_U = |U| - fold (q+1) =', sp.expand(U - fold * (q + 1)))
U23 = t[2] + t[3]
print('U_23: fold 1 (T = 2 mod 3); Ball margin |U_23| - 3(q+1)/2 =', sp.expand(U23 - sp.Rational(3, 2) * (q + 1)))
print('W28 Prop.3 quantity 2t2+t3 =', sp.expand(2 * t[2] + t[3]), ' (needs >= (3q+5)/2 at T = 2 mod 3)')

for r in (3, 5):
    Pl = Plane(GF(3, r)); qq = Pl.q
    S = two_graph(Pl)
    ind = np.zeros(Pl.n, dtype=np.int64); ind[S] = 1
    x = Pl.loads(ind)
    typ = [int((x == j).sum()) for j in range(1, 5)]
    pred = [int(v.subs(q, qq)) for v in t.values()]
    XL = x[Pl.LP]                              # loads of the lines through each point
    nU = (XL >= 2).sum(1)
    inS = ind.astype(bool)
    tang_in = (XL[inS] == 1).sum(1)
    full = int((nU == qq + 1).sum())
    print(f'q={qq}: s={len(S)} type={typ} predicted={pred} match={typ == pred}; '
          f'true fold min|U n P*| = {int(nU.min())} (off S: {int(nU[~inS].min())}, on S: {int(nU[inS].min())}), '
          f'floor fold = {qq // 3}; minimal (every S-point on a tangent): {bool(tang_in.min() >= 1)}; '
          f'dual lines in U: {full}; |U| = {int((x >= 2).sum())}; '
          f'E_U(true fold) = {int((x >= 2).sum()) - int(nU.min()) * (qq + 1)}')
    sys.stdout.flush()
