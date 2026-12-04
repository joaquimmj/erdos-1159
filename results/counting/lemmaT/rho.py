"""rho_j of a pencil: R(X)=prod_c (X-c)^{n(c)} (deg 22 = |A|), G = quotient of R by X^p - X (deg 9),
K monic cubic matching G's X^8,X^7,X^6 coefficients, rho_j = coeff of X^{9-j} in G - K^3 (j=4..9). p = 13."""
import itertools, sys
from collections import Counter
p = 13
def pmul(a, b):  # coefficient lists, highest degree first
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i+j] = (r[i+j] + x*y) % p
    return r
def Gpoly(n):
    R = [1]
    for c in range(p):
        for _ in range(n[c]): R = pmul(R, [1, (-c) % p])
    e = len(R) - 1 - p          # deg G
    return R[:e+1]              # top coefficients of R = coefficients of the quotient (X*G has degree < p)
inv = lambda x: pow(x, p-2, p)
def rho(n):
    G = Gpoly(n); assert len(G) == 10, len(G)
    # K = X^3 + k1 X^2 + k2 X + k3; K^3 coefficients: X^8: 3k1; X^7: 3k2+3k1^2; X^6: 3k3+6k1k2+k1^3
    k1 = G[1]*inv(3) % p
    k2 = (G[2] - 3*k1*k1) * inv(3) % p
    k3 = (G[3] - 6*k1*k2 - k1**3) * inv(3) % p
    K = [1, k1, k2, k3]; K3 = pmul(pmul(K, K), K)
    D = [(g - h) % p for g, h in zip(G, K3)]
    assert D[:4] == [0, 0, 0, 0]
    return D[4:]   # rho_4..rho_9 (coeffs of X^5..X^0)
def arrangements(counts):  # counts: dict size->multiplicity over the 13 intercepts
    sizes = []
    for v, m in counts.items(): sizes += [v]*m
    assert len(sizes) == p
    seen = set()
    for perm in set(itertools.permutations(sizes)) if False else multiset_perms(sizes):
        yield perm
def multiset_perms(items):
    c = Counter(items); keys = sorted(c)
    out = []
    def rec(acc):
        if len(acc) == p: out.append(tuple(acc)); return
        for k in keys:
            if c[k]:
                c[k] -= 1; acc.append(k); rec(acc); acc.pop(); c[k] += 1
    rec([]); return out
