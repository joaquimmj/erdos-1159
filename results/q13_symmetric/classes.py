#!/usr/bin/env python3
"""Conjugacy classes of elements of prime order in PGL(3,q), q prime.

Method: every A in GL(3,q) is similar to exactly one rational canonical form (RCF):
  type C : companion(x^3 + a2 x^2 + a1 x + a0), a0 != 0                 (cyclic)
  type D : diag(a) (+) companion((x-a)(x-b)), a,b != 0                   (invariant factors x-a | (x-a)(x-b))
  type S : aI                                                            (scalar)
Completeness check: sum over all RCFs of |GL|/|C_GL(A)| == |GL(3,q)|, with |C_GL(A)| counted by brute
force (nullspace of X -> XA-AX, then count invertible X in it).
g = image of A in PGL has prime order r  <=>  A not scalar and A^r scalar.
PGL-classes of cyclic subgroups <g>: GL-classes of A modulo A ~ mu*A^k (mu in F_q^*, 1<=k<r);
keyed by the similarity invariants (charpoly, minpoly), which determine the 3x3 class.
usage: classes.py q [--bruteforce]   (bruteforce: count PGL element orders over all of GL, small q only)
"""
import sys, itertools, json
import numpy as np

def mat_mul(A, B, q):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) % q for j in range(3)) for i in range(3))

def mat_pow(A, e, q):
    R = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    while e:
        if e & 1: R = mat_mul(R, A, q)
        A = mat_mul(A, A, q); e >>= 1
    return R

def is_scalar(A):
    return all(A[i][j] == 0 for i in range(3) for j in range(3) if i != j) and A[0][0] == A[1][1] == A[2][2] != 0

def companion3(a0, a1, a2, q):
    return ((0, 0, (-a0) % q), (1, 0, (-a1) % q), (0, 1, (-a2) % q))

def rcfs(q):
    for a0 in range(1, q):
        for a1 in range(q):
            for a2 in range(q):
                yield 'C', companion3(a0, a1, a2, q)
    for a in range(1, q):
        for b in range(1, q):
            # companion of (x-a)(x-b) = x^2 - (a+b)x + ab
            yield 'D', ((a, 0, 0), (0, 0, (-a * b) % q), (0, 1, (a + b) % q))
    for a in range(1, q):
        yield 'S', ((a, 0, 0), (0, a, 0), (0, 0, a))

def nullspace(M, q):
    """M: list of rows over F_q. Returns basis of {x : M x = 0}."""
    M = [list(r) for r in M]; n = len(M[0]); piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] % q), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        inv = pow(M[r][c], -1, q); M[r] = [x * inv % q for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % q:
                f = M[i][c]; M[i] = [(x - f * y) % q for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-M[i][f]) % q
        basis.append(v)
    return basis

def centralizer_order(A, q):
    # equations (XA - AX)_{ij} = 0 in unknowns X_{kl} (index 3k+l)
    rows = []
    for i in range(3):
        for j in range(3):
            row = [0] * 9
            for k in range(3):
                row[3 * i + k] += A[k][j]   # X_ik A_kj
                row[3 * k + j] -= A[i][k]   # A_ik X_kj
            rows.append([x % q for x in row])
    B = np.array(nullspace(rows, q), dtype=np.int64)  # d x 9
    d = len(B); cnt = 0
    coeffs = np.indices((q,) * d, dtype=np.int64).reshape(d, -1).T
    for chunk in np.array_split(coeffs, max(1, len(coeffs) // 200000)):
        X = (chunk @ B) % q
        a, b, c, d_, e, f, g, h, i = X.T
        det = (a * (e * i - f * h) - b * (d_ * i - f * g) + c * (d_ * h - e * g)) % q
        cnt += int(np.count_nonzero(det))
    return cnt

def minpoly_charpoly(A, q):
    I = ((1, 0, 0), (0, 1, 0), (0, 0, 1)); A2 = mat_mul(A, A, q)
    tr = sum(A[i][i] for i in range(3)) % q
    m2 = (A[0][0] * A[1][1] - A[0][1] * A[1][0] + A[0][0] * A[2][2] - A[0][2] * A[2][0] + A[1][1] * A[2][2] - A[1][2] * A[2][1]) % q
    det = (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0]) + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])) % q
    char = (tr, m2, det)
    if is_scalar(A): return char, ('deg1', A[0][0])
    # deg 2? A^2 = s A + t I
    # deg 2? A^2 = s A + t I: s is forced by one off-diagonal entry or two distinct diagonal entries
    off = [(i, j) for i in range(3) for j in range(3) if i != j and A[i][j]]
    if off:
        i, j = off[0]; s = A2[i][j] * pow(A[i][j], -1, q) % q
    else:
        i, j = next((i, j) for i in range(3) for j in range(3) if A[i][i] != A[j][j])
        s = (A2[i][i] - A2[j][j]) * pow(A[i][i] - A[j][j], -1, q) % q
    t = (A2[0][0] - s * A[0][0]) % q
    if all((A2[i][j] - s * A[i][j] - t * I[i][j]) % q == 0 for i in range(3) for j in range(3)):
        return char, ('deg2', s, t)
    return char, ('deg3',)

def prime_factors(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0: n //= d
        d += 1
    if n > 1: out.append(n)
    return out

def classify(q, check_sum=True):
    GL = (q**3 - 1) * (q**3 - q) * (q**3 - q * q)
    PGL = GL // (q - 1)
    primes = prime_factors(PGL)
    total = 0; order_count = {r: 0 for r in primes}; reps = {}
    for typ, A in rcfs(q):
        # a scalar commutes with every matrix, so its centralizer is GL itself (avoids a q^9 enumeration)
        csize = (GL if typ == 'S' else centralizer_order(A, q)) if check_sum else None
        if check_sum:
            assert GL % csize == 0
            total += GL // csize
        if typ == 'S': continue
        for r in primes:
            if is_scalar(mat_pow(A, r, q)):
                if check_sum: order_count[r] += GL // csize
                keys = sorted(minpoly_charpoly(mat_mul(((mu, 0, 0), (0, mu, 0), (0, 0, mu)), mat_pow(A, k, q), q), q)
                              for mu in range(1, q) for k in range(1, r))
                reps.setdefault((r, tuple(map(str, keys[0]))), (typ, A))
    pgl_counts = {r: c // (q - 1) for r, c in order_count.items()} if check_sum else None
    if check_sum:
        assert all(c % (q - 1) == 0 for c in order_count.values())
    return dict(q=q, GL=GL, PGL=PGL, primes=primes, class_sum=total, class_sum_ok=(total == GL),
                pgl_prime_order_counts=pgl_counts,
                reps=[dict(r=k[0], type=v[0], A=v[1]) for k, v in sorted(reps.items())])

def bruteforce_counts(q):
    """Order counts of PGL(3,q) elements of prime order r, by brute force over all of GL(3,q)."""
    PGL = (q**3 - 1) * (q**3 - q) * (q**3 - q * q) // (q - 1)
    primes = prime_factors(PGL); cnt = {r: 0 for r in primes}
    allm = np.array(list(itertools.product(range(q), repeat=9)), dtype=np.int64).reshape(-1, 3, 3)
    def det(X):
        return (X[:, 0, 0] * (X[:, 1, 1] * X[:, 2, 2] - X[:, 1, 2] * X[:, 2, 1]) - X[:, 0, 1] * (X[:, 1, 0] * X[:, 2, 2] - X[:, 1, 2] * X[:, 2, 0]) + X[:, 0, 2] * (X[:, 1, 0] * X[:, 2, 1] - X[:, 1, 1] * X[:, 2, 0])) % q
    G = allm[det(allm) != 0]
    off = np.ones((3, 3), bool); np.fill_diagonal(off, False)
    def scal(P):
        return (P[:, off] == 0).all(1) & (P[:, 0, 0] == P[:, 1, 1]) & (P[:, 1, 1] == P[:, 2, 2])
    nonscal = ~scal(G)
    for r in primes:
        P = G.copy()
        for _ in range(r - 1): P = np.einsum('nij,njk->nik', P, G) % q
        cnt[r] = int((scal(P) & nonscal).sum()) // (q - 1)
    return cnt

if __name__ == '__main__':
    q = int(sys.argv[1])
    res = classify(q)
    if '--bruteforce' in sys.argv:
        res['bruteforce_counts'] = bruteforce_counts(q)
        res['bruteforce_agrees'] = res['bruteforce_counts'] == res['pgl_prime_order_counts']
    res['unipotent_check'] = res['pgl_prime_order_counts'][q] == q**6 - 1  # Steinberg: q^6 unipotents in GL(3,q)
    print(json.dumps(res, default=str))
