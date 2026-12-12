"""Exact moment filter for the signed K_r relaxation (weights -1 / 1 / 2 on curve orbits,
vertex weights in {0,1}).  For a weight profile (a orbits of weight 1, b of weight 2, n of
weight -1; s = a + 2b - n, sum w^2 = a + 4b + n) and coset sums S3 (cosets of P_g), S4 (cosets of
P_g'), the generic loads satisfy exactly
   sum L = s(p-2),   sum L^2 = p*sum w^2 + s^2 (p-2) - g*sum S3^2 - g'*sum S4^2.
With loads in [1,C]:  Phi := sum (L-1)(C-L) = (C+1) s (p-2) - C(p-1) - sum L^2 >= 0, and Phi must be
a sum of parts (L-1)(C-L), 2 <= L <= C-1, whose sum of (L-1) has the residue forced mod (C-1) by
the first moment (h_C = (s(p-2) - (p-1) - sum(L-1)m_L)/(C-1) must be an integer).
Necessary conditions only.  Prints, per (p, r, C), the surviving (n, b, s) and the max n.
usage: moment_filter.py r C p1 p2 ...      """
import sys
from math import gcd
from itertools import product
def vecs(m, tot, lo, hi):
    if m == 1:
        if lo <= tot <= hi: yield (tot,)
        return
    for x in range(lo, hi+1):
        for rest in vecs(m-1, tot-x, lo, hi): yield (x,)+rest
def hist_ok(Phi, C, R, cache={}):
    key = (Phi, C, R)
    if key in cache: return cache[key]
    parts = [((L-1)*(C-L), (L-1) % (C-1)) for L in range(2, C)]
    reach = [set() for _ in range(Phi+1)]; reach[0].add(0)
    for ph in range(Phi+1):
        for res in list(reach[ph]):
            for (f, d) in parts:
                if ph+f <= Phi: reach[ph+f].add((res+d) % (C-1))
    ok = (R % (C-1)) in reach[Phi]; cache[key] = ok; return ok
r, C = int(sys.argv[1]), int(sys.argv[2])
for p in map(int, sys.argv[3:]):
    g, g2 = gcd(r, p-1), gcd(r-1, p-1)
    surv = set()
    for v in [(1,1,1),(0,1,1),(1,0,1),(1,1,0)]:
        for s in range(1, C+1):
            if not (1 <= v[1]+s <= C): continue
            Gs = set()
            # coset sums: v1 + g*S3_j in [1,C]; v3 + g'*S4_j in [1,C]
            lo3 = -((v[0]-1)//g); hi3 = (C-v[0])//g
            lo4 = -((v[2]-1)//g2); hi4 = (C-v[2])//g2
            G3 = {g*sum(x*x for x in t) for t in vecs(g, s, lo3, hi3)}
            G4 = {g2*sum(x*x for x in t) for t in vecs(g2, s, lo4, hi4)}
            for G in {x+y for x in G3 for y in G4}:
                for n in range(0, 40):
                    for b in range(0, 40):
                        a = s - 2*b + n
                        if a < 0: break
                        sw2 = a + 4*b + n
                        Q = p*sw2 + s*s*(p-2) - G
                        Phi = (C+1)*s*(p-2) - C*(p-1) - Q
                        if Phi < 0: break
                        R = s*(p-2) - (p-1)
                        if hist_ok(Phi, C, R): surv.add((n, b, s))
    nmax = max([x[0] for x in surv], default=-1)
    byn = {}
    for (n, b, s) in surv: byn.setdefault(n, []).append((b, s))
    desc = "; ".join(f"n={n}: wpos<={max(s+n for b,s in byn[n])}, b<={max(b for b,s in byn[n])}" for n in sorted(byn))
    print(f"p={p} r={r} C={C} nmax={nmax} | {desc}")
