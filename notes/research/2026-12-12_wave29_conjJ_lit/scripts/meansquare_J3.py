#!/usr/bin/env python3
"""Mean-square (Parseval) form of J_3 is exact.  With L the Singer line-class profile on Z_m (|L^(a)|^2 = p, a != 0):
  C_3(h2,h3) = sum_g L(g)L(g+h2)L(g+h3) = D(h) + dev(h),
  D(h) = [(p+1)^3 + (p+1)p(m[h2=0]-1) + (p+1)p(m[h3=0]-1) + (p+1)p(m[h2=h3]-1)] / m^2   (frequencies with a, b or a+b = 0),
  sum_h dev(h)^2 = (m-1)(m-2) p^3 / m^2   exactly.
So the RMS deviation over patterns is ~ sqrt(p)*lambda: square-root cancellation ON AVERAGE is a theorem; only the
maximum over patterns (what Proposition S needs) is open.  Prints the identity check and the tail of |dev|/mean.
Usage: python3 meansquare_J3.py p m"""
import sys
import numpy as np
p, m = int(sys.argv[1]), int(sys.argv[2])
N = p * p + p + 1; assert N % m == 0
q = p ** 3
def mul(u, v, f):
    r = [0] * 5
    for i in range(3):
        for j in range(3):
            r[i + j] = (r[i + j] + u[i] * v[j]) % p
    for k in (4, 3):
        c0 = r[k]
        if c0:
            r[k] = 0
            for t in range(3):
                r[k - 3 + t] = (r[k - 3 + t] - c0 * f[t]) % p
    return tuple(r[:3])
def primes_of(n):
    fac, t = [], 2
    while t * t <= n:
        if n % t == 0:
            fac.append(t)
            while n % t == 0: n //= t
        t += 1
    return fac + ([n] if n > 1 else [])
def pw(x, e, f):
    r = (1, 0, 0)
    while e:
        if e & 1: r = mul(r, x, f)
        x = mul(x, x, f); e >>= 1
    return r
fq = primes_of(q - 1); f = None
for c in range(1, p):
    for b in range(p):
        for a in range(p):
            if any((z ** 3 + a * z * z + b * z + c) % p == 0 for z in range(p)): continue
            if all(pw((0, 1, 0), (q - 1) // r, (c, b, a)) != (1, 0, 0) for r in fq): f = (c, b, a); break
        if f: break
    if f: break
c, b, a = f; tr = (3 % p, (-a) % p, (a * a - 2 * b) % p)
L = np.zeros(m, dtype=np.int64); z = (1, 0, 0)
for e in range(N):
    if (z[0] * tr[0] + z[1] * tr[1] + z[2] * tr[2]) % p == 0: L[e % m] += 1
    z = mul(z, (0, 1, 0), f)
idx = np.arange(m)
C3 = np.zeros((m, m))
for h2 in range(m):
    for h3 in range(m):
        C3[h2, h3] = np.sum(L * L[(idx + h2) % m] * L[(idx + h3) % m])
H2, H3 = np.meshgrid(idx, idx, indexing='ij')
D = ((p + 1) ** 3 + (p + 1) * p * ((m * (H2 == 0) - 1) + (m * (H3 == 0) - 1) + (m * (H2 == H3) - 1))) / m ** 2
dev = C3 - D
lhs = np.sum(dev ** 2); rhs = (m - 1) * (m - 2) * p ** 3 / m ** 2
gen = (H2 != 0) & (H3 != 0) & (H2 != H3)
mean = (p + 1) ** 3 / m ** 2
r = np.abs(dev[gen]) / mean
print(f'p={p} m={m} lambda={(p+1)/m:.3f}: sum dev^2 = {lhs:.6f}, (m-1)(m-2)p^3/m^2 = {rhs:.6f}; '
      f'mean C3 ~ {mean:.2f}; RMS dev/mean = {np.sqrt(np.mean(dev[gen]**2))/mean:.3f}; max |dev|/mean = {r.max():.3f}; '
      f'fraction of patterns with |dev| > mean/2: {np.mean(r > 0.5):.4f}')
