"""Hypothesis check: Szonyi-Weiner (arXiv:1901.09649) Theorem 3.6 at q = 27 (p = 3, h = 3).

Thm 3.6 needs only 17 < q, delta < (floor(sqrt q)+1)(q+1-floor(sqrt q)) and Property 3.5. Thm 1.2 (hence Thm 4.3)
verifies Property 3.5 by pigeonhole and needs q > 27 only for that step. Here we check the pigeonhole step at
q = 27 for each delta separately, using Lemma 2.5(2) (17 < q, delta below the same bound):
  a point with more than q/2 non-k lines has at least n_min = ceil(max(q+1-(delta/(q+1)+2), q-floor(sqrt q)))
  of them; their multiplicities lie in the p-1 residues != k, so some residue occurs on >= ceil(n_min/(p-1)) lines;
  Property 3.5 needs this to be > 2 delta/(q+1) + 5.
Then: for which u in the Theorem-27 window [-1, 6] is F(u) = (6q + 5u - 4 - u^2)/2 the support size of a combination
of EXACTLY ceil(F/(q+1)) distinct lines (c = 1: q+1; c = 2: 2q, 2q+1; c = 3: 3q-3 .. 3q+1)?
"""
from fractions import Fraction as Fr
import math

q, p = 27, 3
r = math.isqrt(q)
bound = (r + 1) * (q + 1 - r)
ok_max = None
rows = []
for d in range(1, bound):
    x = Fr(4 * d, (q + 1) ** 2)
    lem25 = x <= Fr(4, 5)
    nmin = math.ceil(max(q + 1 - (Fr(d, q + 1) + 2), q - r))
    pig = math.ceil(Fr(nmin, p - 1))
    need = 2 * Fr(d, q + 1) + 5
    good = lem25 and pig > need
    if good:
        ok_max = d
    else:
        break
print(f'q={q}: Thm 3.6 bound delta < {bound}; Property 3.5 verified by pigeonhole for all delta <= {ok_max}')


def supports(c):
    if c == 0:
        return {0}
    if c == 1:
        return {q + 1}
    if c == 2:
        return {2 * q, 2 * q + 1}
    if c == 3:
        return set(range(3 * q - 3, 3 * q + 2))
    raise ValueError


print(' u   s    F  ceil(F/28)  F a support of exactly that many lines?')
for u in range(-10, 16):
    F2 = 6 * q + 5 * u - 4 - u * u
    if F2 < 0:
        continue
    F = F2 // 2
    c = -(-F // (q + 1))
    inwin = -1 <= u <= 6
    sup = F in supports(c) if c <= 3 else None
    print(f'{u:3d} {2*q+u:3d} {F:4d} {c:6d}      {sup}   {"(Theorem-27 window)" if inwin else ""}')
