"""Exact exponential-sum identity (memo eq. (F)), checked at q=2 with M=4 > q+1:
N = sum_{theta in (Z/M)^lines} prod_L c(theta_L) * prod_P (1 + e((H^T theta)_P / M)),
c(t) = (1/M) sum_{a=1..C} e(-a t/M).  Also prints the theta=0 (first-moment) term."""
import itertools, cmath
from plane import plane
q, M = 2, 4
P, lines, idx, A, Mul = plane(q); n = len(P)
ptl = [[li for li, l in enumerate(lines) if p in l] for p in range(n)]
e = lambda x: cmath.exp(2j * cmath.pi * x / M)
for C in (1, 2, 3):
    c = [sum(e(-a * t) for a in range(1, C + 1)) / M for t in range(M)]
    tot = 0
    for th in itertools.product(range(M), repeat=n):
        w = 1
        for t in th: w *= c[t]
        if w == 0: continue
        for p in range(n): w *= 1 + e(sum(th[l] for l in ptl[p]))
        tot += w
    main = 2 ** n * (C / M) ** n
    print(f"q=2 C={C}: Fourier sum = {tot.real:.6f} (imag {abs(tot.imag):.1e}); theta=0 term = {main:.4f}")
