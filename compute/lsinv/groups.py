#!/usr/bin/env python3
"""Subgroups G of PGL(3,p), p prime, given by generator matrices (pure Python, no numpy).

Copied and adapted from compute/sweep/gsweep.py (gens_for) and compute/sweep/groups3.py so that this directory is
self-contained. The groups are the same as in the sweep (same Singer matrix search order, same generators), except
that the exceptional groups are given by their generators instead of the full element list.

A matrix M acts on points (column vectors) by v -> M v and on lines (dual vectors) by L -> M^{-T} L, which is the
cofactor matrix of M up to a scalar.

Specs:
  singer:d:f   subgroup of order d of a Singer cycle (d | p^2+p+1); f=1 adds the Frobenius (order 3)
  torus:m      diag(a,b,1), a,b in mu_m (m | p-1), extended by all coordinate permutations (order 6 m^2)
  toruscyc:m   same, extended only by the 3-cycle (order 3 m^2)
  kr:r         split torus K_r = <diag(g, g^r, 1)>, g a primitive root mod p (cyclic, order p-1); the family of
               waves 9/10 (torus_scan.py) that gave the cap-7 sets at p = 173 (r = 7) and p = 197 (r = 19).
               candidate_specs lists one r per class under the 6 coordinate permutations (same canon as
               torus_scan.py / kr.py), skipping r with gcd(r, p-1) > K or gcd(r-1, p-1) > K as kr.py does
               (then a line through a triangle vertex gets more than K points from any torus orbit it meets)
  hesse (216), hesse_sub (36)    need p = 1 mod 3
  klein (168)                    needs p = 1 mod 7 (this construction uses a 7th root of unity)
  icosa (60)                     needs p = +-1 mod 5
  octa (24), tetra (12)          any odd p
"""
import sys


def isprime(n):
    return n > 1 and all(n % r for r in range(2, int(n ** .5) + 1))


def prime_factors(n):
    f, q = [], 2
    while q * q <= n:
        if n % q == 0:
            f.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: f.append(n)
    return f


def divisors(n):
    ds = [1]
    m, q = n, 2
    while q * q <= m:
        if m % q == 0:
            e = 0
            while m % q == 0: m //= q; e += 1
            ds = [d * q ** k for d in ds for k in range(e + 1)]
        q += 1
    if m > 1: ds = [d * k for d in ds for k in (1, m)]
    return sorted(ds)


def mmul(A, B, p):
    return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j] + A[i][2] * B[2][j]) % p for j in range(3)] for i in range(3)]


def mpow(M, e, p):
    R = [[int(i == j) for j in range(3)] for i in range(3)]
    B = [r[:] for r in M]
    while e:
        if e & 1: R = mmul(R, B, p)
        B = mmul(B, B, p); e >>= 1
    return R


def is_scalar(M):
    return all(M[i][j] == 0 for i in range(3) for j in range(3) if i != j) and M[0][0] == M[1][1] == M[2][2]


def cofactor(M, p):
    """cofactor matrix; equals det(M) * M^{-T}, i.e. the action on lines up to a scalar."""
    C = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [k for k in range(3) if k != i]; c = [k for k in range(3) if k != j]
            m = M[r[0]][c[0]] * M[r[1]][c[1]] - M[r[0]][c[1]] * M[r[1]][c[0]]
            C[i][j] = (m if (i + j) % 2 == 0 else -m) % p
    return C


def prim_root(p):
    fac = prime_factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): return g


def root_of_unity(n, p):
    assert (p - 1) % n == 0
    return pow(prim_root(p), (p - 1) // n, p)


def sqrt_mod(a, p):
    for x in range(p):
        if x * x % p == a % p: return x
    return None


def singer_matrix(p):
    """companion matrix of x^3 = a + b x + c x^2 whose image in PGL(3,p) has order N = p^2+p+1 (same search order
    as gsweep.singer_matrix)."""
    N = p * p + p + 1
    fac = prime_factors(N)
    for a in range(1, p):
        # the norm a of a generator of GF(p^3)*/GF(p)* is a non-cube when 3 | p-1: skip cubes (they never succeed,
        # so the result is the same matrix as gsweep's search, only faster)
        if p % 3 == 1 and pow(a, (p - 1) // 3, p) == 1: continue
        for b in range(p):
            for c in range(p):
                M = [[0, 0, a], [1, 0, b], [0, 1, c]]
                if not is_scalar(mpow(M, N, p)): continue
                if any(is_scalar(mpow(M, N // q, p)) for q in fac): continue
                return M, (a, b, c)


def frobenius_matrix(p, abc):
    """matrix of u -> u^p on GF(p^3) = F_p[x]/(x^3 - c x^2 - b x - a) in the basis 1, x, x^2."""
    a, b, c = abc

    def mul(u, v):
        r = [0] * 5
        for i in range(3):
            for j in range(3): r[i + j] = (r[i + j] + u[i] * v[j]) % p
        for k in (4, 3):
            t = r[k]; r[k] = 0
            r[k - 3] = (r[k - 3] + t * a) % p; r[k - 2] = (r[k - 2] + t * b) % p; r[k - 1] = (r[k - 1] + t * c) % p
        return r[:3]

    def pw(u, e):
        r = [1, 0, 0]
        while e:
            if e & 1: r = mul(r, u)
            u = mul(u, u); e >>= 1
        return r
    xp = pw([0, 1, 0], p); x2p = mul(xp, xp)
    return [[1, xp[0], x2p[0]], [0, xp[1], x2p[1]], [0, xp[2], x2p[2]]]


T3 = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]


def gens_for(spec, p):
    """list of generator matrices (point action) for the spec."""
    t = spec.split(':'); name = t[0]
    md = lambda G: [[[x % p for x in r] for r in g] for g in G]
    if name == 'singer':
        d, f = int(t[1]), int(t[2]); N = p * p + p + 1
        assert N % d == 0, 'd must divide p^2+p+1'
        M, abc = singer_matrix(p)
        g = [mpow(M, N // d, p)]
        if f: g.append(frobenius_matrix(p, abc))
        return md(g)
    if name in ('torus', 'toruscyc'):
        m = int(t[1]); assert (p - 1) % m == 0
        z = root_of_unity(m, p)
        g = [[[z, 0, 0], [0, 1, 0], [0, 0, 1]], [[1, 0, 0], [0, z, 0], [0, 0, 1]], T3]
        if name == 'torus': g.append([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
        return md(g)
    if name in ('hesse', 'hesse_sub'):
        assert p % 3 == 1
        w = root_of_unity(3, p)
        D = [[1, 0, 0], [0, w, 0], [0, 0, w * w]]
        F = [[1, 1, 1], [1, w, w * w], [1, w * w, w]]
        S = [[1, 0, 0], [0, 1, 0], [0, 0, w]]
        return md([T3, D, F, S] if name == 'hesse' else [T3, D, F])
    if name == 'klein':
        assert p % 7 == 1
        z = root_of_unity(7, p)
        D = [[z, 0, 0], [0, z ** 4, 0], [0, 0, z ** 2]]
        a = lambda k: (pow(z, k, p) - pow(z, 7 - k, p)) % p
        H = [[a(1), a(2), a(4)], [a(2), a(4), a(1)], [a(4), a(1), a(2)]]
        return md([T3, D, H])
    if name == 'icosa':
        assert p % 5 in (1, 4)
        r5 = sqrt_mod(5, p); i2 = pow(2, p - 2, p); phi = (1 + r5) * i2 % p; iphi = pow(phi, p - 2, p)
        D = [[1, 0, 0], [0, p - 1, 0], [0, 0, p - 1]]
        R = [[1, -phi, iphi], [phi, iphi, -1], [iphi, 1, phi]]
        return md([T3, D, R])
    if name == 'kr':
        r = int(t[1]); g = prim_root(p)
        return md([[[g, 0, 0], [0, pow(g, r, p), 0], [0, 0, 1]]])
    if name == 'octa':
        return md([T3, [[0, 1, 0], [1, 0, 0], [0, 0, 1]], [[-1, 0, 0], [0, 1, 0], [0, 0, 1]]])
    if name == 'tetra':
        return md([T3, [[-1, 0, 0], [0, -1, 0], [0, 0, 1]]])
    raise ValueError('unknown spec ' + spec)


def nominal_order(spec, p):
    t = spec.split(':'); name = t[0]
    if name == 'singer': return int(t[1]) * (3 if int(t[2]) else 1)
    if name == 'torus': return 6 * int(t[1]) ** 2
    if name == 'toruscyc': return 3 * int(t[1]) ** 2
    if name == 'kr': return p - 1
    return {'hesse': 216, 'hesse_sub': 36, 'klein': 168, 'icosa': 60, 'octa': 24, 'tetra': 12}[name]


def proj_key(M, p):
    f = [x % p for r in M for x in r]
    for a in f:
        if a:
            inv = pow(a, p - 2, p); return tuple(x * inv % p for x in f)


def closure_order(gens, p, limit=5000):
    """order of the group generated in PGL(3,p) (BFS modulo scalars); None if > limit."""
    I = [[int(i == j) for j in range(3)] for i in range(3)]
    seen = {proj_key(I, p)}; frontier = [I]
    while frontier:
        nf = []
        for h in frontier:
            for g in gens:
                k = mmul(g, h, p); key = proj_key(k, p)
                if key not in seen:
                    seen.add(key); nf.append(k)
                    if len(seen) > limit: return None
        frontier = nf
    return len(seen)


def kr_canon(p, r):
    """canonical form of the exponent lattice {(i, r i)} of K_r under the 6 permutations of the coordinate
    triangle (copied from notes/research/2026-12-10_wave9_construct_triangle/W9-construct/torus_scan.py)."""
    n = p - 1
    K = [(i % n, r * i % n) for i in range(n)]
    maps = [lambda i, j: (i, j), lambda i, j: (j, i), lambda i, j: (-i, j - i), lambda i, j: (j - i, -i),
            lambda i, j: (-j, i - j), lambda i, j: (i - j, -j)]
    return min(tuple(sorted(((a % n), (b % n)) for a, b in (f(i, j) for i, j in K))) for f in maps)


def kr_classes(p, K):
    """one r per class of split tori K_r (2 <= r <= p-2), first r of each class, with gcd(r, p-1) <= K and
    gcd(r-1, p-1) <= K (same selection as kr.py of wave 23)."""
    from math import gcd
    n = p - 1; seen = set(); out = []
    for r in range(2, p - 1):
        if gcd(r, n) > K or gcd(r - 1, n) > K: continue
        c = kr_canon(p, r)
        if c in seen: continue
        seen.add(c); out.append(r)
    return out


def candidate_specs(p, K):
    """all specs of this module that exist at p (Singer subgroups: every divisor d > 1 of p^2+p+1, both f;
    kr:r: one r per class, see kr_classes; torus/toruscyc: every m | p-1 with 3 <= m <= K-1; m = 2 duplicates
    octa/tetra and is left out). Listed in this order: small groups, torus, singer:d:1, kr:r, singer:d:0
    (the driver then reorders by number of point orbits)."""
    N = p * p + p + 1
    c = ['tetra', 'octa']
    if p % 5 in (1, 4): c.append('icosa')
    if p % 3 == 1: c += ['hesse', 'hesse_sub']
    if p % 7 == 1: c.append('klein')
    for m in range(3, K):
        if (p - 1) % m == 0: c += [f'torus:{m}', f'toruscyc:{m}']
    ds = [d for d in divisors(N) if d > 1]
    c += [f'singer:{d}:1' for d in ds]
    c += [f'kr:{r}' for r in kr_classes(p, K)]
    c += [f'singer:{d}:0' for d in ds]
    return c


if __name__ == '__main__':
    p = int(sys.argv[1]); K = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    for s in candidate_specs(p, K):
        n = nominal_order(s, p)
        o = closure_order(gens_for(s, p), p) if n <= 5000 else None
        print(s, 'nominal', n, 'closure', o, 'est_orbits', (p * p + p + 1) // n)
