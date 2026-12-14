# Checks of the algebraic identities of memo Sections 1-4 (prime p, small sets):
#  (I1) Frobenius-Euler: sum_i X_i^p dR/dX_i = R * g,  g = sum_{P in S} (P.X)^(p-1);  g(L) = s - n_L (mod p).
#  (I2) f = X x X^(p) restricted to the dual line l_P is M_P(X) * P (P rational).
#  (I3) dim of I^(C) (mult >= C at all rational points) versus dim of (f1,f2,f3)^C in degree C(p+1)+e.
import sys, itertools, random
import numpy as np
from ff import Field, rank
from gf import PG

def pmul(A, B, p):
    C = {}
    for ma, ca in A.items():
        for mb, cb in B.items():
            m = (ma[0] + mb[0], ma[1] + mb[1], ma[2] + mb[2])
            C[m] = (C.get(m, 0) + ca * cb) % p
    return {m: c for m, c in C.items() if c}
def padd(A, B, p, s=1):
    C = dict(A)
    for m, c in B.items(): C[m] = (C.get(m, 0) + s * c) % p
    return {m: c for m, c in C.items() if c}
def lin(P, p): return {m: c % p for m, c in zip([(1, 0, 0), (0, 1, 0), (0, 0, 1)], P) if c % p}
def ppow(A, k, p):
    R = {(0, 0, 0): 1}
    for _ in range(k): R = pmul(R, A, p)
    return R
def deriv(A, i, p):
    C = {}
    for m, c in A.items():
        if m[i]:
            n = list(m); n[i] -= 1; C[tuple(n)] = (C.get(tuple(n), 0) + c * m[i]) % p
    return {m: c for m, c in C.items() if c}
def ev(A, v, p):
    return sum(c * pow(v[0], m[0], p) * pow(v[1], m[1], p) * pow(v[2], m[2], p) for m, c in A.items()) % p

def check_I1(p, S, G):
    R = {(0, 0, 0): 1}
    for i in S: R = pmul(R, lin(G.P[i], p), p)
    lhs = {}
    for i in range(3):
        Xp = {tuple(p if j == i else 0 for j in range(3)): 1}
        lhs = padd(lhs, pmul(Xp, deriv(R, i, p), p), p)
    g = {}
    for i in S: g = padd(g, ppow(lin(G.P[i], p), p - 1, p), p)
    rhs = pmul(R, g, p)
    ok1 = (lhs == rhs)
    Ss = set(S); ok2 = all(ev(g, G.P[j], p) == (len(S) - len(Ss.intersection(G.L[j]))) % p for j in range(G.N))
    return ok1, ok2

def check_I2(p, G):
    ok = True
    for i, P in enumerate(G.P):
        for j in G.L[i]:
            X = G.P[j]; Xp = tuple(pow(x, p, p) for x in X)
            f = ((X[1] * Xp[2] - X[2] * Xp[1]) % p, (X[2] * Xp[0] - X[0] * Xp[2]) % p, (X[0] * Xp[1] - X[1] * Xp[0]) % p)
            # f must be parallel to P (here X rational so X^(p)=X and f=0; test with non-rational X below)
            ok &= (f == (0, 0, 0))
    # non-rational test: X on l_P over GF(p^2) -> f parallel to P
    q = p * p; F = Field(q).F; rng = random.Random(1)
    def emb(a): return a  # prime-field element a in GF(p^2) is the int a (low coefficient)
    def fr(a):
        r = 1
        for _ in range(p): r = F.mul[r][a]
        return r
    cnt = 0
    for i, P in enumerate(G.P):
        # basis u,v of P^perp over GF(p): two rational points on l_P
        L = list(G.L[i]); u, v = G.P[L[0]], G.P[L[1]]
        for _ in range(5):
            t = rng.randrange(p, q)  # non-prime-field element
            X = tuple(F.add[emb(u[k])][F.mul[t][emb(v[k])]] for k in range(3))
            Xp = tuple(fr(x) for x in X)
            def sub(a, b): return F.add[a][F.neg[b]]
            f = (sub(F.mul[X[1]][Xp[2]], F.mul[X[2]][Xp[1]]), sub(F.mul[X[2]][Xp[0]], F.mul[X[0]][Xp[2]]),
                 sub(F.mul[X[0]][Xp[1]], F.mul[X[1]][Xp[0]]))
            # parallel to P: f x P = 0
            Pe = tuple(emb(c) for c in P)
            cr = (sub(F.mul[f[1]][Pe[2]], F.mul[f[2]][Pe[1]]), sub(F.mul[f[2]][Pe[0]], F.mul[f[0]][Pe[2]]),
                  sub(F.mul[f[0]][Pe[1]], F.mul[f[1]][Pe[0]]))
            ok &= (cr == (0, 0, 0)) and f != (0, 0, 0); cnt += 1
    return ok, cnt

def monos(d): return [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]

def hasse_rows(p, G, D, C):
    """linear functionals: all Hasse derivatives of order < C at every rational point (affine chart where coord=1)."""
    M = monos(D); rows = []
    from math import comb
    for v in G.P:
        k = max(i for i in range(3) if v[i])  # normalized: v[k]=1, dehomogenize X_k=1
        others = [i for i in range(3) if i != k]
        for a in range(C):
            for b in range(C - a):
                row = []
                for m in M:
                    i1, i2 = others
                    c = comb(m[i1], a) * comb(m[i2], b) * pow(v[i1], m[i1] - a, p) * pow(v[i2], m[i2] - b, p) \
                        if m[i1] >= a and m[i2] >= b else 0
                    row.append(c % p)
                rows.append(row)
    return M, rows

def check_I3(p, C, e):
    G = PG(p); Fd = Field(p); D = C * (p + 1) + e
    M, rows = hasse_rows(p, G, D, C)
    dimI = len(M) - rank(Fd, rows)
    f = [ {(0, p, 1): 1, (0, 1, p): p - 1}, {(1, 0, p): 1, (p, 0, 1): p - 1}, {(p, 1, 0): 1, (1, p, 0): p - 1} ]
    idx = {m: j for j, m in enumerate(M)}; gens = []
    for al in monos(C):
        fa = {(0, 0, 0): 1}
        for i in range(3): fa = pmul(fa, ppow(f[i], al[i], p), p)
        for mb in monos(e):
            g = pmul(fa, {mb: 1}, p); row = [0] * len(M)
            for m, c in g.items(): row[idx[m]] = c
            gens.append(row)
    dimF = rank(Fd, gens)
    return dimI, dimF

if __name__ == '__main__':
    rng = random.Random(3)
    for p in (5, 7):
        G = PG(p)
        for trial in range(3):
            S = rng.sample(range(G.N), 2 * p)
            print('I1 p=%d |S|=%d' % (p, len(S)), check_I1(p, S, G))
        if p == 5: print('I2 p=%d (X over GF(25))' % p, check_I2(p, G))
    for p, C, e in [(3, 2, 0), (3, 2, 1), (3, 2, 2), (5, 2, 0), (5, 2, 1), (5, 2, 3), (5, 3, 0), (5, 3, 2), (5, 4, 0), (7, 2, 0), (7, 3, 0), (7, 3, 2)]:
        dI, dF = check_I3(p, C, e)
        print('I3 p=%d C=%d e=%d  dim I^(C)=%d  dim (f)^C=%d  equal=%s' % (p, C, e, dI, dF, dI == dF), flush=True)
