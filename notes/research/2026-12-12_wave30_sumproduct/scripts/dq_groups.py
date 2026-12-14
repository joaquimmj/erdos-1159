"""Generators of collineation groups of PG(2,q) used for invariant cap searches."""
import itertools
import numpy as np
from dq_plane import matmul


def factor(n):
    f, d = [], 2
    while d * d <= n:
        if n % d == 0:
            f.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        f.append(n)
    return f


def mpow(F, M, e):
    R = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    B = M
    while e:
        if e & 1:
            R = matmul(F, R, B)
        B = matmul(F, B, B)
        e >>= 1
    return R


def is_scalar(M):
    return M[0][1] == M[0][2] == M[1][0] == M[1][2] == M[2][0] == M[2][1] == 0 and M[0][0] == M[1][1] == M[2][2]


def proj_order_divides(F, M, n):
    return is_scalar(mpow(F, M, n))


def proj_order(F, M, bound):
    for d in sorted(x for x in range(1, bound + 1) if bound % x == 0):
        if proj_order_divides(F, M, d):
            return d
    return None


def singer(F):
    q = F.q
    N = q * q + q + 1
    for a, b, c in itertools.product(range(q), repeat=3):
        if c == 0:
            continue
        # x^3 - a x^2 - b x - c ; companion
        M = [[0, 0, c], [1, 0, b], [0, 1, a]]
        if not proj_order_divides(F, M, N):
            continue
        if all(not proj_order_divides(F, M, N // r) for r in factor(N)):
            return M
    raise ValueError


def torus2(F, m):
    """block (A, 1) with A in GL(2,q) irreducible-or-split of order exactly m, eigenvalues != 1 for nontrivial powers"""
    q = F.q
    for t, n in itertools.product(range(q), range(1, q)):
        A = [[0, int(F.neg[n]), 0], [1, t, 0], [0, 0, 1]]
        if mpow(F, A, m) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]] and all(mpow(F, A, m // r) != [[1, 0, 0], [0, 1, 0], [0, 0, 1]] for r in factor(m)):
            # no nontrivial power has eigenvalue 1 on the block (i.e. fixed point off (0:0:1))
            return A
    raise ValueError


def sym2(F, g):
    a, b, c, d = g
    two = int(F.add[1, 1])
    mu, ad = F.mul, F.add
    return [[int(mu[a, a]), int(mu[two, mu[a, b]]), int(mu[b, b])],
            [int(mu[a, c]), int(ad[mu[a, d], mu[b, c]]), int(mu[b, d])],
            [int(mu[c, c]), int(mu[two, mu[c, d]]), int(mu[d, d])]]


def diag(F, z1, z2):
    return [[1, 0, 0], [0, z1, 0], [0, 0, z2]]
