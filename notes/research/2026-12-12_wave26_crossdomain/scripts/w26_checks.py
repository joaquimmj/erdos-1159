"""Wave 26 checks: (1) c(PG(2,3)) = 3 by exhaustive search over all 2^13 subsets;
(2) mod-p Schur square of the line code of PG(2,p) is F_p^N (pencil_P * pencil_Q = e_PQ);
(3) Smith normal form of the incidence matrix A of PG(2,p): factors 1, p, p(p+1)."""
import itertools, sys
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

def plane(p):
    pts = []
    for x in range(p):
        for y in range(p):
            pts.append((x, y, 1))
    for x in range(p):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    lines = pts[:]  # dual coordinates
    inc = [[int((a*x + b*y + c*z) % p == 0) for (x, y, z) in pts] for (a, b, c) in lines]
    return pts, inc  # inc[L][P]

def cap_pg23():
    _, inc = plane(3)
    N = len(inc)
    lm = [sum(1 << P for P in range(N) if inc[L][P]) for L in range(N)]
    best = None
    for S in range(1, 1 << N):
        loads = [bin(S & m).count("1") for m in lm]
        if min(loads) >= 1:
            c = max(loads)
            best = c if best is None else min(best, c)
    return best

def rank_mod(rows, p):
    rows = [r[:] for r in rows]; rk = 0; ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [v * inv % p for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def schur(p):
    _, inc = plane(p)
    N = len(inc)
    # code C_p in F_p^{lines}: spanned by pencils (columns of inc), pencil_P[L] = inc[L][P]
    pencils = [[inc[L][P] for L in range(N)] for P in range(N)]
    r1 = rank_mod(pencils, p)
    prods = [[a * b for a, b in zip(pencils[P], pencils[Q])] for P in range(N) for Q in range(P + 1, N)]
    # each product is a unit vector (the line PQ)
    assert all(sum(v) == 1 for v in prods)
    return N, r1, rank_mod(prods + pencils, p)

def snf(p):
    _, inc = plane(p)
    d = smith_normal_form(Matrix(inc), domain=ZZ)
    diag = [abs(d[i, i]) for i in range(d.shape[0])]
    from collections import Counter
    return Counter(diag)

if __name__ == "__main__":
    print("c(PG(2,3)) =", cap_pg23())
    for p in (3, 5, 7, 11, 13):
        N, r1, r2 = schur(p)
        print(f"p={p} N={N} rank C_p={r1} (expected {(p*p+p+2)//2}) rank C_p^*2={r2}")
    for p in (3, 5, 7):
        print(f"p={p} Smith factors:", dict(snf(p)), "expected: 1 x", (p*p+p+2)//2, ",", p, "x", (p*p+p)//2 - 1, ",", p*(p+1), "x 1")
