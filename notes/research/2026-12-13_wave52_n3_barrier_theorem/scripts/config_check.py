"""Lemma 2 (configuration lemma) check at p = 101:
(i) for random affine A, B, m, b on F_p^3, the 8 points P_eps = (X, Y), X = -B/A, Y = b + m X, have an incidence
    system (cube of lines q_eps = x + eps.h through P_eps) of rank <= 7 that is consistent;
(ii) completion: from P_eps (eps != 111) the solution line of cubes is computed and the pencil centre of its
    111-lines equals P_111;
(iii) random 8-tuples: rank 8 in all but about 1/p of the cases.
usage: python3 config_check.py"""
import itertools
import numpy as np
p = 101
CUBE = np.array(list(itertools.product((0, 1), repeat=3)))
OE = np.hstack([np.ones((8, 1), int), CUBE])
rng = np.random.default_rng(7)
inv = lambda t: pow(int(t) % p, p - 2, p)


def solve_mod(M, y):
    """row-reduce [M | y] mod p; return (rank, consistent, particular solution, kernel basis)."""
    A = np.concatenate([M % p, (y % p)[:, None]], 1).astype(np.int64)
    r, c = A.shape; c -= 1
    piv = []; row = 0
    for col in range(c):
        nz = [i for i in range(row, r) if A[i, col]]
        if not nz:
            continue
        A[[row, nz[0]]] = A[[nz[0], row]]
        A[row] = A[row] * inv(A[row, col]) % p
        for i in range(r):
            if i != row and A[i, col]:
                A[i] = (A[i] - A[i, col] * A[row]) % p
        piv.append(col); row += 1
    cons = all(A[i, c] == 0 for i in range(row, r))
    x0 = np.zeros(c, np.int64)
    for i, col in enumerate(piv):
        x0[col] = A[i, c]
    free = [j for j in range(c) if j not in piv]
    ker = []
    for f in free:
        v = np.zeros(c, np.int64); v[f] = 1
        for i, col in enumerate(piv):
            v[col] = (-A[i, f]) % p
        ker.append(v)
    return row, cons, x0, ker


def system(P):
    """unknowns (m0, m1, m2, m3, b0, b1, b2, b3): line eps: y = m(eps) x + b(eps), m(eps) = m0 + sum eps_i m_i."""
    M = np.array([np.concatenate([X * OE[e], OE[e]]) for e, (X, Y) in enumerate(P)]) % p
    y = np.array([Y for (X, Y) in P])
    return M, y


ok1 = ok2 = 0; N = 300
for t in range(N):
    A, B, m, b = [rng.integers(0, p, 4) for _ in range(4)]
    a_ = OE @ A % p; B_ = OE @ B % p
    if (a_ == 0).any():
        continue
    X = (-B_ * np.array([inv(t) for t in a_])) % p
    Y = (OE @ b + (OE @ m) * X) % p
    P = list(zip(X.tolist(), Y.tolist()))
    M, y = system(P)
    rk, cons, x0, ker = solve_mod(M, y)
    ok1 += (rk <= 7 and cons)
    # completion from the first 7
    M7, y7 = M[:7], y[:7]
    rk7, c7, x7, k7 = solve_mod(M7, y7)
    if rk7 == 7 and len(k7) == 1:
        # 111-line along the solution line: m(t) = m0 + t dm, b(t) = b0 + t db ; centre = intersection of t=0, t=1 lines
        def line(sol):
            return (int(OE[7] @ sol[:4] % p), int(OE[7] @ sol[4:] % p))
        (m1, b1), (m2, b2) = line(x7), line((x7 + k7[0]) % p)
        if m1 != m2:
            Xc = (b2 - b1) * inv(m1 - m2) % p; Yc = (m1 * Xc + b1) % p
            ok2 += ((Xc, Yc) == P[7])
print('quadratic-map configurations: rank<=7 & consistent: %d / %d; completion recovers P_111: %d' % (ok1, N, ok2))
deg = 0; T = 20000
for t in range(T):
    P = [(int(rng.integers(p)), int(rng.integers(p))) for _ in range(8)]
    M, y = system(P)
    if solve_mod(M, y)[0] < 8:
        deg += 1
print('random 8-tuples with rank < 8: %d / %d (1/p = %.4f, observed %.4f)' % (deg, T, 1 / p, deg / T))
