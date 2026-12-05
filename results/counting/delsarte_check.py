"""Delsarte/MacWilliams test of the integer line-type vectors of cap-4 sets (research brief 2026-12-05, L05): every vector passes
for q = 11 (s = 17..32) and q = 13 (s = 20..37), so dual positivity adds nothing to the two moment identities."""
from fractions import Fraction as F
from math import comb
def kraw(j, i, n, q):
    return sum((-1)**h * (q-1)**(j-h) * comb(i, h) * comb(n-i, j-h) for h in range(j+1))
def vectors(q, s):
    N = q*q + q + 1
    for t4 in range(N+1):
        a, b, c = N - t4, s*(q+1) - 4*t4, s*(s-1) - 12*t4
        if (c - 2*(b-a)) % 2: continue
        t3 = (c - 2*(b-a)) // 2; t2 = (b-a) - 2*t3; t1 = a - t2 - t3
        if min(t1, t2, t3) >= 0: yield (t1, t2, t3, t4)
def passes(q, s, t):
    A = {0: 1}
    for i, v in enumerate(t, 1):
        if v: A[s-i] = A.get(s-i, 0) + (q-1)*v
    for j in range(1, s+1):
        B = F(sum(a*kraw(j, w, s, q) for w, a in A.items()), q**3)
        if B < 0 or (j <= 2 and B != 0): return False
    return True
for q in (11, 13):
    for s in range(1, 4*q):
        vs = list(vectors(q, s))
        if vs: print(q, s, len(vs), sum(passes(q, s, t) for t in vs))
