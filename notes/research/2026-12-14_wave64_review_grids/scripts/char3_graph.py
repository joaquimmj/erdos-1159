"""Calibration: over F_27 the graph U = {(x, x^3, 1)} is an exact collinear
Steiner triple system with 27 > (27-1)/2 points, so the bound of sts_sign.md
(external notes, research/alteration, bf806bc) is false over F_{3^r}.
F_27 = F_3[t]/(t^3 - t + 1), elements as integers 0..26 in base 3."""
from collections import Counter
from itertools import product

def to(v):  return v[0]+3*v[1]+9*v[2]
def fr(n):  return (n % 3, n//3 % 3, n//9)
def add(a, b): return to(tuple((x+y) % 3 for x, y in zip(fr(a), fr(b))))
def mul(a, b):
    A, B = fr(a), fr(b)
    c = [0]*5
    for i in range(3):
        for j in range(3):
            c[i+j] += A[i]*B[j]
    for k in (4, 3):            # t^3 = t - 1
        c[k-2] += c[k]; c[k-3] -= c[k]; c[k] = 0
    return to(tuple(x % 3 for x in c[:3]))
neg = lambda a: to(tuple((-x) % 3 for x in fr(a)))

q = 27
cube = [mul(x, mul(x, x)) for x in range(q)]
hist = Counter()
for m, c in product(range(q), repeat=2):          # lines y = m x + c
    hist[sum(1 for x in range(q) if add(cube[x], neg(mul(m, x))) == c)] += 1
hist[1] += q                                        # vertical lines
hist[0] += 1                                        # line at infinity
n = q
print("line intersection histogram:", dict(sorted(hist.items())), " total lines:", sum(hist.values()), "= q^2+q+1:", q*q+q+1)
assert set(hist) <= {0, 1, 3} and hist[3] == n*(n-1)//6
print("exact system with n = 27 points; (q-1)/2 =", (q-1)//2, "; lhs of (1) with p replaced by q:", n*n-(3*q+7)*n+3*(q*q+q+1), "(> 0)")
print("t0 =", hist[0], " n =", n, " n*q^2/p^2 =", n*q*q//9)
