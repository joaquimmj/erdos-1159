"""For random A in AG(2,13), |A| = 22: r(m) = P4(m) - F(P1(m),P2(m),P3(m)) (P_k(m) = sum_A (b - m a)^k) is a polynomial
of degree <= 4 in m whose m^4 coefficient equals the same expression for the vertical pencil with intercepts c = -a.
Also: sum_c n_m(c) c^k with n_m = line sizes equals P_k(m) (the CNF computes it from line sizes)."""
import random, sys; sys.path.insert(0, '.')
from rho4f import F, p
from lemmaT import interp_deg
rnd = random.Random(7)
for t in range(300):
    A = rnd.sample([(a, b) for a in range(p) for b in range(p)], 22)
    r = []
    for m in range(p):
        n = [0]*p
        for a, b in A: n[(b - m*a) % p] += 1
        P = [sum(n[c]*pow(c, k, p) for c in range(p)) % p for k in range(5)]
        assert all(P[k] == sum(pow(b - m*a, k, p) for a, b in A) % p for k in range(1, 5))
        r.append((P[4] - F(P[1], P[2], P[3])) % p)
    d, coef = interp_deg(r, p); assert d <= 4, d
    nv = [0]*p
    for a, b in A: nv[(-a) % p] += 1
    Pv = [sum(nv[c]*pow(c, k, p) for c in range(p)) % p for k in range(5)]
    assert coef[4] == (Pv[4] - F(Pv[1], Pv[2], Pv[3])) % p
print('test_rho4poly OK: 300 random sets, deg r <= 4 and vertical value = m^4 coefficient')
