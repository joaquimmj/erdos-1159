"""Check the explicit uniform degree-4 Positivstellensatz refutation of (1..3)-sets (q>=5) and the degree-2 one for (1..2)-sets,
as exact identities on random 0/1 vectors of PG(2,q), q in {4,5,7,9,27}.
C=3:  sum_L t_L^2 + (k-a)^2 + delta  ==  sum_L g(s_L)(s_L-2),  t_L=-(s_L-1)(s_L-3), g(s)=(s-1)(s-2)(s-3),
      a=(3q+4)/2, delta=(3q^2-12q-4)/4  (>0 iff q>=5).
C=2:  (k-a2)^2 + delta2 == 2*sum_L B_L,  B_L = 1 - s_L + e2(L) = (s_L-1)(s_L-2)/2,  a2=(2q+3)/2, delta2=(4q^2-4q-1)/4 > 0."""
import random
from fractions import Fraction as Fr
from plane import Plane
for q in (4, 5, 7, 9, 27):
    P = Plane(q); N = P.N
    a = Fr(3 * q + 4, 2); delta = Fr(3 * q * q - 12 * q - 4, 4)
    a2 = Fr(2 * q + 3, 2); d2 = Fr(4 * q * q - 4 * q - 1, 4)
    rnd = random.Random(q); ok = True
    for trial in range(20):
        dens = rnd.random()
        x = [1 if rnd.random() < dens else 0 for _ in range(N)]
        k = sum(x); s = [sum(x[i] for i in L) for L in P.lines]
        lhs = sum(Fr((sj - 1) * (sj - 3)) ** 2 for sj in s) + (k - a) ** 2 + delta
        rhs = sum((sj - 1) * (sj - 2) * (sj - 3) * (sj - 2) for sj in s)
        lhs2 = (k - a2) ** 2 + d2
        rhs2 = 2 * sum(Fr((sj - 1) * (sj - 2), 2) for sj in s)
        ok &= (lhs == rhs) and (lhs2 == rhs2)
    print(f'q={q:3d} N={N:4d}  C=3: delta={float(delta):8.2f} ({"refutes" if delta > 0 else "NO certificate"})   C=2: delta2={float(d2):8.2f}   identities hold on 20 random vectors: {ok}')
