#!/usr/bin/env python3
"""Check the dictionary between Singer line-class counts and Gaussian periods of F_{p^3}.
Line l0 = {x : Tr(x) = 0} of PG(2,p) = (F_{p^3}^*)/F_p^*, g primitive, m | p^2+p+1, d = (p^2+p+1)/m,
L(gamma) = #{points z of l0 : log z = gamma mod m},  eta_gamma = sum_{x in g^gamma H} exp(2 pi i Tr(x)/p), H = <g^m>.
Claim (elementary): eta_gamma = p*L(gamma) - d.  Also prints |sum_gamma L(gamma) w^gamma|^2 = p for w^m = 1, w != 1.
Usage: python3 gauss_period_check.py p m"""
import sys, cmath
p, m = int(sys.argv[1]), int(sys.argv[2])
N = p * p + p + 1; assert N % m == 0; d = N // m; q = p ** 3
# find a monic irreducible cubic x^3 + a x^2 + b x + c with a primitive root x
def mul(u, v, f):
    r = [0] * 5
    for i in range(3):
        for j in range(3):
            r[i + j] = (r[i + j] + u[i] * v[j]) % p
    for k in (4, 3):  # reduce x^3 = -(a x^2 + b x + c)
        c0 = r[k]
        if c0:
            r[k] = 0
            for t in range(3):
                r[k - 3 + t] = (r[k - 3 + t] - c0 * f[t]) % p
    return tuple(r[:3])
def order_is_full(f):
    x = (0, 1, 0); y = (1, 0, 0); seen = 0
    fac = []; n = q - 1; t = 2
    while t * t <= n:
        if n % t == 0:
            fac.append(t)
            while n % t == 0: n //= t
        t += 1
    if n > 1: fac.append(n)
    def pw(e):
        r = (1, 0, 0); b = x
        while e:
            if e & 1: r = mul(r, b, f)
            b = mul(b, b, f); e >>= 1
        return r
    return all(pw((q - 1) // r) != (1, 0, 0) for r in fac)
f = None
for c in range(1, p):
    for b in range(p):
        for a in range(p):
            ff = (c, b, a)  # x^3 + a x^2 + b x + c
            if any((z ** 3 + a * z * z + b * z + c) % p == 0 for z in range(p)): continue
            if order_is_full(ff): f = ff; break
        if f: break
    if f: break
# trace of x^i: Tr(x^0)=3, Tr(x)=-a, Tr(x^2)=a^2-2b (Newton)
c, b, a = f
tr = (3 % p, (-a) % p, (a * a - 2 * b) % p)
L = [0] * m; eta = [0j] * m
z = (1, 0, 0); w = cmath.exp(2j * cmath.pi / p)
for e in range(q - 1):
    t = (z[0] * tr[0] + z[1] * tr[1] + z[2] * tr[2]) % p
    eta[e % m] += w ** t
    if e < N and t == 0: L[e % m] += 1   # e < N: one representative per projective point
    z = mul(z, (0, 1, 0), f)
err = max(abs(eta[g] - (p * L[g] - d)) for g in range(m))
print(f'p={p} m={m} d={d} sum L={sum(L)} (p+1={p+1})  max|eta - (pL - d)| = {err:.2e}')
dev = max(abs(abs(sum(L[g] * cmath.exp(2j * cmath.pi * k * g / m) for g in range(m))) ** 2 - p) for k in range(1, m))
print(f'max_k |  |L^(k)|^2 - p | = {dev:.2e}   loads histogram:', {v: L.count(v) for v in sorted(set(L))})
