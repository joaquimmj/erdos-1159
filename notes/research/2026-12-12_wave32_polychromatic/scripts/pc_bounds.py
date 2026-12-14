# Upper bounds on the polychromatic number pc(Pi) (= max number of pairwise disjoint
# blocking sets) of a projective plane of order q, Theorem 1 of memo.md:
#   at most one class contains a line (two lines meet);
#   a class disjoint from a line lies in the affine plane: >= 2q-1 points (Jamison,
#   Brouwer-Schrijver; all affine planes of Desarguesian type; for general planes use
#   Bruen instead);
#   a nontrivial blocking set has >= q+sqrt(q)+1 points (Bruen, every plane),
#   and >= 3(p+1)/2 points in PG(2,p), p prime (Blokhuis 1994).
# Caps C do not enter.  usage: python3 pc_bounds.py
import math

def isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))

def bound(q, nontriv_min, affine_min):
    N = q * q + q + 1
    no_line = N // nontriv_min
    with_line = 1 + (N - (q + 1)) // max(affine_min, nontriv_min)
    return max(no_line, with_line)

print('q  prime  bound_Bruen  bound_prime(Blokhuis)  bound/q  BPRS_leading_term=(q+1)/ln(q+1)(not a bound at small q)')
for q in [3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 49, 81, 101, 243, 1009]:
    bru = math.ceil(q + math.sqrt(q) + 1)
    b1 = bound(q, bru, 2 * q - 1)
    b2 = bound(q, math.ceil(3 * (q + 1) / 2), 2 * q - 1) if isprime(q) else None
    b = b2 if b2 is not None else b1
    print(q, isprime(q), b1, b2, round(b / q, 3), round((q + 1) / math.log(q + 1), 2))
