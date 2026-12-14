# Lemma D check: fibre excess polynomials G_D = prod_{L through D, L != l_inf} (X - x_L)^(n_L - 1) for D not in S.
# G_D lies in F_q[X^p] iff every exponent n_L - 1 is divisible by p.  We count points D not in S for which
# this holds for ALL lines through D except possibly one (the chosen line at infinity).
import sys
from sets import q9_sets, q27_sets, prime_sets, check
from ff import PG, loads
def stat(name, q, C, S):
    G = PG(q); L = loads(G, S); Ss = set(S); p = G.F.p
    good = 0; tot = 0
    for D in range(G.N):
        if D in Ss: continue
        tot += 1
        bad = [l for l in G.ptlines[D] if (L[l] - 1) % p != 0]
        if len(bad) <= 1: good += 1
    return dict(name=name, q=q, p=p, C=C, s=len(S), pth_power_pencils=good, nonS_points=tot)
for name, q, C, S in q9_sets()[:3] + q27_sets() + prime_sets()[:6]:
    print(stat(name, q, C, S))
