"""Least degree d of a nonzero homogeneous form vanishing on S (mod p), vs generic expectation
(the least d with (d+1)(d+2)/2 > |S|).  usage: file p"""
import sys, numpy as np
from pg import read_set

def rank_mod(A, p):
    A = A.copy() % p; r = 0; rows, cols = A.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c]: piv = i; break
        if piv is None: continue
        A[[r, piv]] = A[[piv, r]]
        A[r] = A[r] * pow(int(A[r, c]), -1, p) % p
        nz = np.nonzero(A[:, c])[0]
        for i in nz:
            if i != r: A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
        if r == rows: break
    return r

def mindeg(S, p):
    n = len(S)
    for d in range(1, 40):
        mons = [(a, b, d-a-b) for a in range(d+1) for b in range(d+1-a)]
        M = np.array([[pow(int(x), a, p)*pow(int(y), b, p)*pow(int(z), c, p) % p for (a, b, c) in mons] for x, y, z in S], dtype=np.int64)
        if rank_mod(M, p) < len(mons): return d, len(mons)
    return None, None

if __name__ == '__main__':
    p = int(sys.argv[2]); S = read_set(sys.argv[1], p)
    d, nm = mindeg(S, p)
    gen = next(d for d in range(1, 100) if (d+1)*(d+2)//2 > len(S))
    print(sys.argv[1], '|S|', len(S), 'min degree of vanishing form', d, 'generic', gen)
