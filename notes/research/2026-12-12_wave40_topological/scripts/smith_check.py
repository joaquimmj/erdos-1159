"""Smith congruence chi(K) = chi(K^g) mod p for a translation g of order p, on the
cubical solution complex K of (1..C)-sets.  K^g = cubical complex of the
g-invariant sets in the lattice of unions of g-orbits."""
import sys
from run_enum import get
kind, q, C = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
F, P, L, tr, S = get(kind, q, C)
n = len(P); perm = tr(1)
act = lambda s: sum(1 << perm[x] for x in range(n) if s >> x & 1)
inv = [int(s) for s in S if act(int(s)) == int(s)]
# orbit count of a g-invariant set
def norb(s):
    seen = 0; k = 0
    for x in range(n):
        if s >> x & 1 and not seen >> x & 1:
            k += 1; y = x
            while not seen >> y & 1:
                seen |= 1 << y; y = perm[y]
    return k
chi = 0
for B in inv:
    for A in inv:
        if A & ~B == 0:
            chi += (-1) ** norb(B & ~A)
print(f"{kind}(2,{q}) C={C}: |F^g| = {len(inv)}, chi(K^g) = {chi}, p = {F.p}")
