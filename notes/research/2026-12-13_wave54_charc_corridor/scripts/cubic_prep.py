"""Coordinates for the Singer model and a forced 'essential smooth-cubic points' instance.
Point i <-> w^i = a + b w + c w^2 (a,b,c in F_q), so (a:b:c) are projective coordinates in which the
Singer lines are the F_q-linear lines and D = {c = 0}.  Picks m points A of the Fermat cubic
x^3 + y^3 + z^3 = 0 (smooth for p != 3) and, for each a in A, a line L_a through a with L_a meeting
A only in a; writes FIX (the points of A) and FORBID (all other points of all L_a), and checks that
no point of A is forbidden.  usage: python3 cubic_prep.py p h Dfile m seed outfile"""
import sys, random
import numpy as np
from dset import primitive_poly, polypow, polymulmod

def main():
    p, h, Dfile, m, seed, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    q = p ** h; N = q * q + q + 1; n = 3 * h
    f = primitive_poly(p, n, random.Random(12345))     # same field model as dset.py
    with open(Dfile) as fh:
        fh.readline(); D = np.array(fh.read().split(), dtype=np.int64)
    zeta = polypow(N, f, p); w = [0, 1] + [0] * (n - 2)
    # F_p-basis zeta^a w^b (a<h, b<3), as columns
    cols = []; za = [1] + [0] * (n - 1)
    zp = []
    for a in range(h):
        zp.append(za); za = polymulmod(za, zeta, f, p)
    for b in range(3):
        wb = polypow(b, f, p) if b else [1] + [0] * (n - 1)
        for a in range(h):
            cols.append(polymulmod(zp[a], wb, f, p))
    B = np.array(cols, dtype=np.int64).T % p           # n x n, columns basis
    # inverse mod p (Gauss-Jordan)
    A = np.concatenate([B, np.eye(n, dtype=np.int64)], axis=1)
    for c in range(n):
        r = next(i for i in range(c, n) if A[i, c] % p); A[[c, r]] = A[[r, c]]
        A[c] = A[c] * pow(int(A[c, c]), p - 2, p) % p
        for i in range(n):
            if i != c and A[i, c]: A[i] = (A[i] - A[i, c] * A[c]) % p
    Binv = A[:, n:]
    # F_q arithmetic: element = vector of h coords in basis zeta^a -> integer code; log table via zeta powers
    def code(v): return int(sum(int(v[a]) * p ** a for a in range(h)))
    # zeta^k in basis zeta^a: compute via polynomial powers and Binv (first h coords, b=0 block)
    logt = {}; e = [1] + [0] * (n - 1)
    for k in range(q - 1):
        c = Binv @ np.array(e) % p; assert not c[h:].any(); logt[code(c[:h])] = k; e = polymulmod(e, zeta, f, p)
    assert len(logt) == q - 1
    explist = [0] * (q - 1)
    for cd, k in logt.items(): explist[k] = cd
    def cube(cd): return 0 if cd == 0 else explist[(3 * logt[cd]) % (q - 1)]
    def add(c1, c2):
        r = 0
        for a in range(h):
            r += ((c1 // p ** a + c2 // p ** a) % p) * p ** a
        return r
    # coordinates of every point i
    coords = np.zeros((N, 3), dtype=np.int64)
    Mc = np.zeros((n, n), dtype=np.int64)
    for i in range(n - 1): Mc[i + 1, i] = 1
    for i in range(n): Mc[i, n - 1] = (-f[i]) % p
    v = np.zeros(n, dtype=np.int64); v[0] = 1
    for i in range(N):
        c = Binv @ v % p
        coords[i] = [code(c[0:h]), code(c[h:2 * h]), code(c[2 * h:3 * h])]
        v = Mc @ v % p
    assert all(coords[i, 2] == 0 for i in D[:20])       # D = {c = 0}
    E = [i for i in range(N) if add(add(cube(coords[i, 0]), cube(coords[i, 1])), cube(coords[i, 2])) == 0]
    print("q", q, "|E(F_q)| =", len(E))
    rng = random.Random(seed); Eset = set(E)
    A = []; forbid = set(); lines = []
    cand = E[:]; rng.shuffle(cand)
    for a in cand:
        if len(A) >= m: break
        if a in forbid: continue
        Ds = list(D); rng.shuffle(Ds)
        for d in Ds:                                      # line L = a - d contains a
            L = (a - d) % N; pts = (L + D) % N
            if any(int(x) in Eset and int(x) != a and (int(x) in A) for x in pts): continue
            if any(int(x) in A for x in pts): continue
            # L must not contain other chosen A-points (checked) ; new forbidden points must avoid A
            A.append(a); lines.append(L)
            for x in pts:
                if int(x) != a: forbid.add(int(x))
            break
    assert not (set(A) & forbid)
    with open(out, "w") as fo:
        fo.write(f"{len(A)} {len(forbid)}\n" + " ".join(map(str, A)) + "\n" + " ".join(map(str, sorted(forbid))) + "\n")
    print("A", len(A), "forbidden", len(forbid))
if __name__ == "__main__":
    main()
