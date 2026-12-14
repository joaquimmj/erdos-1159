# Closure depth experiments.
# (1) Round depth D(q) of the join-meet closure of the standard quadrangle in PG(2,q).
# (2) Ring-round depth R(p) of generating F_p from {0,1} with +,-,*,^-1 (all at once per round).
import sys, math
import numpy as np
from pg import PG


def quad_closure_rounds(q):
    G = PG(q)
    Q = np.zeros(G.N, bool)
    for v in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]:
        Q[G.idx[G.normalize(v)]] = True
    sizes = [int(Q.sum())]
    while True:
        L = G.I[:, Q].sum(1) >= 2
        newQ = Q | (G.I[L].sum(0) >= 2)
        if newQ.sum() == Q.sum():
            break
        Q = newQ; sizes.append(int(Q.sum()))
    return G.N, sizes


def ring_rounds(p):
    A = np.zeros(p, bool); A[[0, 1]] = True
    r = 0; hist = [2]
    while not A.all():
        el = np.nonzero(A)[0]
        B = A.copy()
        B[(-el) % p] = True
        nz = el[el != 0]
        B[np.array([pow(int(a), p - 2, p) for a in nz])] = True
        S = (el[:, None] + el[None, :]) % p; B[S.ravel()] = True
        M = (el[:, None] * el[None, :]) % p; B[M.ravel()] = True
        A = B; r += 1; hist.append(int(A.sum()))
    return r, hist


def primes(a, b):
    return [n for n in range(a, b) if n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))]


if __name__ == '__main__':
    print('# (1) quadrangle closure in PG(2,q): sizes after each round; final size; depth')
    for q in [9, 25, 27, 49] + primes(3, 62):
        N, sz = quad_closure_rounds(q)
        print('q=%3d N=%5d depth=%d sizes=%s closed_size=%d %s' % (
            q, N, len(sz) - 1, sz, sz[-1], 'WHOLE PLANE' if sz[-1] == N else 'proper subplane'))
    print('# (2) ring-round depth R(p) from {0,1}; lower bound from |A_k| <= ~ 2*4^(2^k)-ish')
    out = {}
    for p in primes(3, 3000):
        r, h = ring_rounds(p)
        out.setdefault(r, []).append(p)
    for r in sorted(out):
        ps = out[r]
        print('R=%d: %d primes, min %d max %d ; log2log2(max)=%.2f' % (r, len(ps), ps[0], ps[-1], math.log2(math.log2(ps[-1]))))
