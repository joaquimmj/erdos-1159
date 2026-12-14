"""Singer perfect difference set for PG(2,q), q = p^h, from GF(q^3) = GF(p^{3h}).
Points of PG(2,q) = F_{q^3}^* / F_q^* = Z_N (N = q^2+q+1); line W = F_q + F_q*w (w primitive),
D = { i mod N : w^i in W }.  Usage: python3 dset.py p h outfile"""
import sys, random
import numpy as np
from sympy import factorint, Poly, GF
from sympy.abc import X

def polymulmod(a, b, f, p):
    n = len(f) - 1
    r = [0] * (2 * n - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    for k in range(len(r) - 1, n - 1, -1):  # f monic, f = sum f[i] x^i
        c = r[k]
        if c:
            for i in range(n + 1):
                r[k - n + i] = (r[k - n + i] - c * f[i]) % p
    return r[:n]

def polypow(e, f, p):
    n = len(f) - 1
    res = [1] + [0] * (n - 1); base = [0, 1] + [0] * (n - 2)
    while e:
        if e & 1: res = polymulmod(res, base, f, p)
        base = polymulmod(base, base, f, p); e >>= 1
    return res

def primitive_poly(p, n, rng):
    M = p ** n - 1; primes = list(factorint(M))
    one = [1] + [0] * (n - 1)
    while True:
        f = [rng.randrange(p) for _ in range(n)] + [1]
        if f[0] == 0: continue
        if not Poly(sum(c * X ** i for i, c in enumerate(f)), X, modulus=p).is_irreducible: continue
        if all(polypow(M // r, f, p) != one for r in primes):
            return f

def rank_mod_p(A, p):
    A = [list(r) for r in A]; rk = 0; ncol = len(A[0]); piv = []
    for c in range(ncol):
        pr = next((i for i in range(rk, len(A)) if A[i][c] % p), None)
        if pr is None: continue
        A[rk], A[pr] = A[pr], A[rk]; inv = pow(A[rk][c], p - 2, p)
        A[rk] = [x * inv % p for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] % p:
                t = A[i][c]; A[i] = [(x - t * y) % p for x, y in zip(A[i], A[rk])]
        piv.append(c); rk += 1
    return rk, A[:rk], piv

def nullspace_rows(B, p):
    """B: list of row vectors spanning W (dim k in F_p^n). Return functionals (rows) whose kernel is W."""
    n = len(B[0]); rk, R, piv = rank_mod_p(B, p)
    free = [c for c in range(n) if c not in piv]
    funcs = []
    # W = rowspace(R). Annihilator: vectors y with R y = 0 ... we need functionals phi with phi(w)=0 for w in W:
    # phi in nullspace of R (as R phi^T = 0).
    for fc in free:
        y = [0] * n; y[fc] = 1
        for i, c in enumerate(piv):
            y[c] = (-R[i][fc]) % p
        funcs.append(y)
    return funcs

def main():
    p, h, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    q = p ** h; N = q * q + q + 1; n = 3 * h
    rng = random.Random(12345)
    f = primitive_poly(p, n, rng)
    zeta = polypow(N, f, p)                      # generator of F_q^*
    basis = []; z = [1] + [0] * (n - 1)
    for a in range(h):
        basis.append(z); basis.append(polymulmod(z, [0, 1] + [0] * (n - 2), f, p)); z = polymulmod(z, zeta, f, p)
    rk = rank_mod_p(basis, p)[0]; assert rk == 2 * h, rk
    Phi = np.array(nullspace_rows(basis, p), dtype=np.int64)   # h x n
    # companion matrix for multiplication by w: coefficient vectors as columns
    Mc = np.zeros((n, n), dtype=np.int64)
    for i in range(n - 1): Mc[i + 1, i] = 1
    for i in range(n): Mc[i, n - 1] = (-f[i]) % p
    B = 4096
    V = np.zeros((n, B), dtype=np.int64); v = np.zeros(n, dtype=np.int64); v[0] = 1
    for j in range(B):
        V[:, j] = v; v = Mc @ v % p
    MB = np.eye(n, dtype=np.int64)
    for _ in range(B): MB = Mc @ MB % p
    D = []; i0 = 0
    while i0 < N:
        vals = Phi @ V % p
        idx = np.nonzero(~vals.any(axis=0))[0] + i0
        D.extend(int(i) for i in idx if i < N)
        V = MB @ V % p; i0 += B
    assert len(D) == q + 1, (len(D), q + 1)
    # verify difference property on a sample
    Ds = set(D); cnt = {}
    for a in D[:50]:
        for b in D:
            if a != b:
                d = (a - b) % N; cnt[d] = cnt.get(d, 0) + 1
    assert max(cnt.values()) == 1
    with open(out, 'w') as fo:
        fo.write(f"{q} {N} {q+1}\n" + " ".join(map(str, sorted(D))) + "\n")
    print("ok", p, h, q, N, "poly", f)
if __name__ == "__main__":
    main()
