"""Exact check of the even Bonferroni identity used in Theorems G, G', G_rob.
(a) polynomial identity  sum_{i=0}^J (-1)^i binom(x,i) = (-1)^J binom(x-1,J)  in Q[x], J = 0..40 (sympy, exact);
(b) for C = 1..60, J = 2*ceil(C/2): the length-J sum is exactly 0 at L = 1..C, exactly 1 at L = 0,
    and a nonnegative integer at every L in 0..2000 (exact integers);
(c) consequence for laws: for any law P on {0,1,2,...} with finite support,
    sum_{i<=J} (-1)^i M_i/i! = sum_L P(L) * sum_{i<=J}(-1)^i binom(L,i)   (M_i = falling factorial moments),
    checked on 2000 random rational laws on {0..C+6} (exact Fractions)."""
import sympy as sp, random
from math import comb, ceil, perm
from fractions import Fraction
x = sp.symbols('x')
def bx(i):
    r = sp.Integer(1)
    for k in range(i): r *= (x - k)
    return r / sp.factorial(i)
for J in range(0, 41):
    lhs = sp.expand(sum((-1)**i * bx(i) for i in range(J + 1)))
    rhs = sp.expand((-1)**J * bx(J).subs(x, x - 1))
    assert sp.simplify(lhs - rhs) == 0, J
print("(a) polynomial identity holds exactly for J = 0..40")
for C in range(1, 61):
    J = 2 * ceil(C / 2)
    vals = [sum((-1)**i * comb(L, i) for i in range(J + 1)) for L in range(0, 2001)]
    assert vals[0] == 1
    assert all(v == 0 for v in vals[1:C + 1]), C
    assert all(v >= 0 for v in vals), C
    assert all(vals[L] == comb(L - 1, J) for L in range(1, 2001))
print("(b) C = 1..60, J = 2*ceil(C/2): sum = 1 at L=0, 0 at L=1..C, = binom(L-1,J) >= 0 for L <= 2000: ok")
random.seed(1)
for trial in range(2000):
    C = random.randint(1, 12); J = 2 * ceil(C / 2); top = C + 6
    w = [random.randint(0, 9) for _ in range(top + 1)]
    if trial % 2 == 0: w[0] = 0; w[C + 1:] = [0] * (top - C)   # law supported on {1..C}
    if sum(w) == 0: continue
    P = [Fraction(a, sum(w)) for a in w]
    M = [sum(P[L] * perm(L, i) for L in range(top + 1)) for i in range(J + 1)]
    bon = sum(Fraction((-1)**i, 1) * M[i] / Fraction(perm(i, i)) for i in range(J + 1))
    direct = sum(P[L] * sum((-1)**i * comb(L, i) for i in range(J + 1)) for L in range(top + 1))
    assert bon == direct
    if trial % 2 == 0: assert bon == 0
    assert bon >= P[0]
print("(c) 2000 random exact laws: Bonferroni sum = sum_L P(L) binom-sum; = 0 on {1..C}-laws; >= P(0) always: ok")
