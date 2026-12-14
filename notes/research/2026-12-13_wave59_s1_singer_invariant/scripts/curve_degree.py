"""Theorem B check: least degree e of a plane curve containing one orbit of a Singer subgroup H (|H| = d).
Theorem B: d <= 3 e^2.  The vanishing conditions have F_p coefficients, so the least degree over F_p-bar
equals the least degree over F_p, computed by a rank computation mod p.  Primes p only.
Usage: python3 curve_degree.py plist dmax
"""
import sys, math
import numpy as np
from singer import is_prime, divisors, primitive_poly

def points(p):
    f = primitive_poly(p, 3); c0, c1, c2 = f[0], f[1], f[2]
    N = p * p + p + 1; P = []; x = [1, 0, 0]
    for i in range(N):
        P.append(tuple(x)); a0, a1, a2 = x
        x = [(-a2 * c0) % p, (a0 - a2 * c1) % p, (a1 - a2 * c2) % p]
    return N, P

def rank_mod(M, p):
    M = M.copy() % p; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c]: piv = i; break
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = (M[r] * inv) % p
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows: break
    return r

def emin(pts, p):
    e = 1
    while True:
        mons = [(a, b, e - a - b) for a in range(e + 1) for b in range(e + 1 - a)]
        if len(mons) > len(pts):
            return e  # more monomials than points: a curve exists
        M = np.array([[pow(x, a, p) * pow(y, b, p) * pow(z, c, p) % p for (a, b, c) in mons] for (x, y, z) in pts],
                     dtype=np.int64)
        if rank_mod(M, p) < len(mons):
            return e
        e += 1

if __name__ == "__main__":
    ps = [int(a) for a in sys.argv[1].split(",")]; dmax = int(sys.argv[2])
    worst = None
    for p in ps:
        N, P = points(p)
        for d in divisors(N):
            if d < 2 or d > dmax or d == N: continue
            m = N // d
            for r in sorted({0, 1, 2} & set(range(m))):  # orbits of cosets r + mZ_N
                orb = [P[i] for i in range(r, N, m)]
                e = emin(orb, p)
                ratio = d / (3 * e * e)
                print(p, d, m, r, "emin", e, "sqrt(d/3)=%.2f" % math.sqrt(d / 3), "sqrt(4d/3)=%.2f" % math.sqrt(4 * d / 3),
                      "d/(3e^2)=%.3f" % ratio, flush=True)
                assert d <= 3 * e * e, "Theorem B violated"
