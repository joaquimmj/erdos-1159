"""Construction check: C_l1 u C_l2 u {O} in PG(2,p), where C_l : x^2 - n y^2 = l z^2, n a non-square,
l1/l2 a non-square, O = (0:0:1).  Claim: a (2p+3, 4)-arc for every odd prime p (lines through O have load 3).
Prints size, max load, #external lines for p up to pmax.  Usage: python3 twoconics_centre.py pmax"""
import sys
from sympy import isprime

def run(p):
    sq = {(x*x) % p for x in range(1, p)}
    n = next(c for c in range(2, p) if c not in sq)
    l1 = 1; l2 = n                       # ratio n is a non-square
    P = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
    S = [v for v in P if (v[0]**2 - n*v[1]**2 - l1*v[2]**2) % p == 0 or (v[0]**2 - n*v[1]**2 - l2*v[2]**2) % p == 0]
    S.append((0, 0, 1))
    assert len(set(S)) == len(S)
    loads = [sum(1 for v in S if (L[0]*v[0]+L[1]*v[1]+L[2]*v[2]) % p == 0) for L in P]
    return len(S), max(loads), loads.count(0)

if __name__ == '__main__':
    for p in range(5, int(sys.argv[1])+1):
        if isprime(p):
            k, mx, t0 = run(p)
            print(f"p={p} k={k} (2p+3={2*p+3}) maxload={mx} external_lines={t0}")
