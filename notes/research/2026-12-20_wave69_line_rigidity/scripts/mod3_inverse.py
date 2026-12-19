#!/usr/bin/env python3
"""Check that the point-line incidence matrix A of PG(2,p) satisfies A^{-1} = A^T + J (mod 3) for p = 1 mod 3.
Usage: python3 -I mod3_inverse.py 7 13 19"""
import itertools, sys
import numpy as np
def plane(p):
    pts = []
    for v in itertools.product(range(p), repeat=3):
        if any(v):
            f = next(c for c in v if c); inv = pow(f, p - 2, p)
            w = tuple(c * inv % p for c in v)
            if w not in pts: pts.append(w)
    return np.array([[1 if sum(a * b for a, b in zip(l, x)) % p == 0 else 0 for x in pts] for l in pts])
for p in map(int, sys.argv[1:] or ['7', '13', '19']):
    A = plane(p); N = len(A); J = np.ones((N, N), int)
    print(p, N, 'A (A^T + J) = I mod 3:', bool(((A @ ((A.T + J) % 3)) % 3 == np.eye(N, dtype=int)).all()))
