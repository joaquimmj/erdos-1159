"""Numerical check of the exact second-moment identity for the 1-D K_r loads:
   sum_gam L(gam)^2 = p*sum_c w_c^2 + s^2 (p-2) - g*sum_j S3_j^2 - g'*sum_j S4_j^2,
   L(gam) = sum_c w_c N_r(c gam), s = sum_c w_c, S3_j / S4_j = sums of w over the cosets of the
   g-th / g'-th powers (g = gcd(r,p-1), g' = gcd(r-1,p-1)).  Random integer w, several p, r."""
import random
from math import gcd
def Ntab(p, r):
    N = [0]*p
    for u in range(1, p-1):
        N[(u+1)*pow(pow(u, r, p), p-2, p) % p] += 1
    return N
def coset_sums(p, w, m):
    # coset of c modulo the m-th powers: c^((p-1)/m) identifies it
    S = {}
    for c in range(1, p):
        key = pow(c, (p-1)//m, p)
        S[key] = S.get(key, 0) + w[c]
    return list(S.values())
random.seed(1)
bad = 0; n = 0
for p in [101, 103, 107, 151, 157, 211, 241]:
    for r in [2, 3, 4, 5, 7]:
        if r >= p-1: continue
        N = Ntab(p, r); g = gcd(r, p-1); g2 = gcd(r-1, p-1)
        for trial in range(5):
            w = [0]+[random.choice([-2,-1,0,0,0,0,1,1,2,3]) for _ in range(1, p)]
            L = [sum(w[c]*N[c*gm % p] for c in range(1, p)) for gm in range(1, p)]
            s = sum(w); lhs = sum(x*x for x in L)
            rhs = p*sum(x*x for x in w) + s*s*(p-2) - g*sum(x*x for x in coset_sums(p, w, g)) \
                  - g2*sum(x*x for x in coset_sums(p, w, g2))
            n += 1; bad += (lhs != rhs)
print("checked", n, "random (p,r,w); mismatches:", bad)
