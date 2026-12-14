"""Independent checks for the review of the external note grid_dispersion.md
(external notes, research/alteration, fc1a5e3).  Pure python3 (+ sympy for one
symbolic identity).  Run:  python3 -B review_checks.py
Sections:
  A. q = 27 and q = 243 graph examples (x, x^t), computed GEOMETRICALLY in
     F_q (not via the parameter rule): cap, triple rule, lambda constant,
     grid count at q = 27.
  B. Identity (3) of section 2.3 (symbolic, sympy).
  C. Section 2.3 linear algebra: kernel of the three equations is 1-dim and
     invertible for random data over F_p.
  D. Chart test on E(F_p): the "rank-one" rate of the ratio lambda (a chart on a
     dense set of triples would force a rate bounded below; the theorem's
     section 3 says three charts cannot coexist for ANY cap-C set over F_p).
  E. Grid density of random Steiner triple systems (random rate ~ c/n), versus
     planar data (STS19 at p = 11, stored cap-4/cap-5 blockers).
"""
import random
import sys
from itertools import combinations, permutations, product
from pathlib import Path

random.seed(20261214)

# ---------------------------------------------------------------- F_{3^r}
def gf3_field(r, modpoly):
    """Elements as tuples of length r over F_3; modpoly monic coeffs low->high, len r+1."""
    q = 3 ** r
    elems = [tuple((i // 3 ** k) % 3 for k in range(r)) for i in range(q)]
    idx = {e: i for i, e in enumerate(elems)}

    def mul(a, b):
        prod = [0] * (2 * r - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    prod[i + j] = (prod[i + j] + x * y) % 3
        for d in range(2 * r - 2, r - 1, -1):
            c = prod[d]
            if c:
                for k in range(r + 1):
                    prod[d - r + k] = (prod[d - r + k] - c * modpoly[k]) % 3
        return tuple(prod[:r])

    M = [[idx[mul(elems[i], elems[j])] for j in range(q)] for i in range(q)]
    A = [[idx[tuple((x + y) % 3 for x, y in zip(elems[i], elems[j]))] for j in range(q)] for i in range(q)]
    # check field: every nonzero has inverse
    for i in range(1, q):
        assert 1 in [M[i][j] for j in range(q)] or idx[tuple([1] + [0] * (r - 1))] in M[i]
    one = idx[tuple([1] + [0] * (r - 1))]
    inv = [None] * q
    for i in range(1, q):
        inv[i] = next(j for j in range(q) if M[i][j] == one)
    neg = [next(j for j in range(q) if A[i][j] == 0) for i in range(q)]
    return q, M, A, inv, neg, one


def section_A():
    print("== A. (x, x^t) over F_{3^(2j+1)}, geometric check")
    for r, modpoly, t in ((3, (1, 2, 0, 1), 3), (5, (1, 2, 0, 0, 0, 1), 9)):
        # x^3 + 2x + 1 irreducible over F_3 ; x^5 + 2x + 1 irreducible over F_3
        q, M, A, inv, neg, one = gf3_field(r, modpoly)
        def pw(a, e):
            res = one
            for _ in range(e):
                res = M[res][a]
            return res
        def sub(a, b):
            return A[a][neg[b]]
        Y = [pw(x, t) for x in range(q)]
        # all nonvertical lines y = m x + c: count points of U
        maxcap = 0
        for m in range(q):
            for c in range(q):
                k = sum(1 for x in range(q) if Y[x] == A[M[m][x]][c])
                maxcap = max(maxcap, k)
        # third point rule and lambda
        lam_vals = set()
        rule_ok = True
        for x in range(q):
            for y in range(q):
                if x == y:
                    continue
                m = M[sub(Y[y], Y[x])][inv[sub(y, x)]]
                pts = [z for z in range(q) if z not in (x, y) and
                       sub(Y[z], Y[x]) == M[m][sub(z, x)]]
                if pts != [neg[A[x][y]]]:
                    rule_ok = False
                z = pts[0]
                # lambda = (z1 - x1)/(y1 - z1)
                lam_vals.add(M[sub(z, x)][inv[sub(y, z)]])
        print(f"q={q} t={t}: max points of U on a nonvertical line = {maxcap}; "
              f"third point is -x-y for all pairs: {rule_ok}; lambda values = "
              f"{sorted(lam_vals)} (one = {one})")
        if q == 27:
            third = [[neg[A[x][y]] if x != y else None for y in range(q)] for x in range(q)]
            cnt = 0
            for X, Yy, Z, W in permutations(range(q), 4):
                a = third[X][Yy]; b = third[Z][W]; c = third[X][Z]; d = third[Yy][W]
                ents = {X, Yy, Z, W, a, b, c, d}
                if len(ents) != 8:
                    continue
                mm = third[a][b]
                if mm == third[c][d] and mm not in ents:
                    cnt += 1
            print(f"  geometric ordered grid count at q=27: {cnt} (note claims 320112)")


# ---------------------------------------------------------------- B
def section_B():
    print("== B. identity (3) of section 2.3, symbolic")
    import sympy as sp
    a1, b1, a2, b2, c1, d1, c2, d2, e1, f1, e2, f2 = sp.symbols('a1 b1 a2 b2 c1 d1 c2 d2 e1 f1 e2 f2')
    s = sp.symbols('s')
    v1 = sp.Matrix([a1, b1]); v2 = sp.Matrix([a2, b2])
    w1 = sp.Matrix([c1, d1]); w2 = sp.Matrix([c2, d2])
    # tangent direction (e1,f1) for v1 and (e2,f2) for v2
    V1 = v1 + s * sp.Matrix([e1, f1]); V2 = v2 + s * sp.Matrix([e2, f2])
    def line(P, Q):
        return sp.Matrix([P[0], P[1], 1]).cross(sp.Matrix([Q[0], Q[1], 1]))
    zh = line(V1, w1).cross(line(V2, w2))
    z = sp.Matrix([zh[0] / zh[2], zh[1] / zh[2]])
    dz = sp.simplify(z.diff(s).subs(s, 0))
    z0 = z.subs(s, 0)
    for v, w, dv in ((v1, w1, sp.Matrix([e1, f1])), (v2, w2, sp.Matrix([e2, f2]))):
        N = sp.Matrix([[-(z0[1] - v[1]), z0[0] - v[0]]])
        # t with z = v + t (w - v)
        tt = (z0[0] - v[0]) / (w[0] - v[0])
        lhs = (N * dz)[0]
        rhs = ((1 - tt) * N * dv)[0]
        print("  N_i(z) dz - (1-t_i) N_i(z) dv_i simplifies to:", sp.simplify(lhs - rhs))


# ---------------------------------------------------------------- C
def section_C(p=10007, trials=2000):
    print(f"== C. kernel of det(N_i L, N_i A_i)=0, i=1..3, random data over F_{p}")
    def rank_mod(Mx, p):
        Mx = [row[:] for row in Mx]
        r = 0
        cols = len(Mx[0])
        for c in range(cols):
            piv = next((i for i in range(r, len(Mx)) if Mx[i][c] % p), None)
            if piv is None:
                continue
            Mx[r], Mx[piv] = Mx[piv], Mx[r]
            iv = pow(Mx[r][c], -1, p)
            Mx[r] = [x * iv % p for x in Mx[r]]
            for i in range(len(Mx)):
                if i != r and Mx[i][c]:
                    f = Mx[i][c]
                    Mx[i] = [(x - f * y) % p for x, y in zip(Mx[i], Mx[r])]
            r += 1
        return r, Mx
    bad = 0
    for _ in range(trials):
        vs = [(random.randrange(p), random.randrange(p)) for _ in range(3)]
        As = []
        for _ in range(3):
            while True:
                a = [random.randrange(p) for _ in range(4)]
                if (a[0] * a[3] - a[1] * a[2]) % p:
                    break
            As.append(a)
        Z = (random.randrange(p), random.randrange(p))
        rows = []
        for (v1, v2), a in zip(vs, As):
            n = (-(Z[1] - v2) % p, (Z[0] - v1) % p)
            na = ((n[0] * a[0] + n[1] * a[2]) % p, (n[0] * a[1] + n[1] * a[3]) % p)
            # L = [[l0,l1],[l2,l3]] ; n L = (n0 l0 + n1 l2, n0 l1 + n1 l3)
            # det(nL, na) = (n0 l0 + n1 l2) na1 - (n0 l1 + n1 l3) na0
            rows.append([n[0] * na[1] % p, -n[0] * na[0] % p, n[1] * na[1] % p, -n[1] * na[0] % p])
        r, R = rank_mod(rows, p)
        if r != 3:
            bad += 1
            continue
        # kernel vector: free column
        piv_cols = [next(c for c in range(4) if R[i][c]) for i in range(3)]
        free = next(c for c in range(4) if c not in piv_cols)
        L = [0] * 4
        L[free] = 1
        for i, c in enumerate(piv_cols):
            L[c] = -R[i][free] % p
        if (L[0] * L[3] - L[1] * L[2]) % p == 0:
            bad += 1
    print(f"  trials={trials}, rank<3 or singular kernel: {bad}")


# ---------------------------------------------------------------- D
def lam(P, Q, R, p):
    # V_P + lam V_Q proportional to V_R, affine points (a,b)
    for k in (0, 1):
        if (Q[k] - R[k]) % p:
            return (R[k] - P[k]) * pow(Q[k] - R[k], -1, p) % p
    raise ValueError


def chart_rate(U, third, p):
    """Return Q * p / (#ordered (x,x',y,y') used), where Q counts
    (x,x',y,y') with y != y' and lambda(x,y)/lambda(x',y) = lambda(x,y')/lambda(x',y').
    Random behaviour gives ~1; a chart on a delta-dense set of triples gives >= ~delta^4 p."""
    n = len(U)
    L = {}
    for x in range(n):
        for y in range(n):
            if x != y and third[x][y] is not None:
                L[x, y] = lam(U[x], U[y], U[third[x][y]], p)
    Q = 0
    tot = 0
    for x, x2 in permutations(range(n), 2):
        cnt = {}
        m = 0
        for y in range(n):
            if (x, y) in L and (x2, y) in L:
                r = L[x, y] * pow(L[x2, y], -1, p) % p
                cnt[r] = cnt.get(r, 0) + 1
                m += 1
        Q += sum(c * (c - 1) for c in cnt.values())
        tot += m * (m - 1)
    return Q * p / tot if tot else float('nan')


def section_D():
    print("== D. chart (rank-one ratio) test")
    for p in (101, 211):
        a, b = 2, 1
        U = [(x, y) for x in range(p) for y in range(p) if (y * y - x ** 3 - a * x - b) % p == 0]
        idx = {P: i for i, P in enumerate(U)}
        n = len(U)
        third = [[None] * n for _ in range(n)]
        for i, j in permutations(range(n), 2):
            (x1, y1), (x2, y2) = U[i], U[j]
            if x1 == x2:
                continue  # third point at infinity
            m = (y2 - y1) * pow(x2 - x1, -1, p) % p
            x3 = (m * m - x1 - x2) % p
            y3 = (y1 + m * (x3 - x1)) % p  # third collinear point (not the group sum)
            k = idx.get((x3, y3))
            if k is not None and k not in (i, j):
                third[i][j] = k
        print(f"  E: y^2=x^3+2x+1 over F_{p}, n={n}: chart-rate (random ~1) = {chart_rate(U, third, p):.3f}")
    # random cap-C set with its collinear triples (random-like control)
    p = 101
    pts = random.sample([(x, y) for x in range(p) for y in range(p)], 3 * p)
    n = len(pts)
    S = set(pts)
    idx = {P: i for i, P in enumerate(pts)}
    third = [[None] * n for _ in range(n)]
    for i, j in permutations(range(n), 2):
        (x1, y1), (x2, y2) = pts[i], pts[j]
        others = []
        for k in range(n):
            if k in (i, j):
                continue
            x3, y3 = pts[k]
            if ((x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)) % p == 0:
                others.append(k)
        if len(others) == 1:
            third[i][j] = others[0]
    print(f"  random 3p-subset of AG(2,{p}) (exact 3-lines only): chart-rate = {chart_rate(pts, third, p):.3f}")


# ---------------------------------------------------------------- E
def random_sts(n):
    """Stinson hill-climbing."""
    pairs_left = {(i, j) for i in range(n) for j in range(n) if i != j}
    third = [[None] * n for _ in range(n)]
    live = {i: set(range(n)) - {i} for i in range(n)}  # points i still uncovered with
    blocks = 0
    target = n * (n - 1) // 6
    while blocks < target:
        x = random.choice([i for i in range(n) if live[i]])
        y, z = random.sample(sorted(live[x]), 2)
        if z in live[y]:
            blocks += 1
        else:
            w = third[y][z]
            # remove block {w,y,z}
            for u, v in ((w, y), (w, z), (y, z)):
                third[u][v] = third[v][u] = None
                live[u].add(v); live[v].add(u)
        for u, v, wv in ((x, y, z), (x, z, y), (y, z, x)):
            third[u][v] = wv; third[v][u] = wv
            live[u].discard(v); live[v].discard(u)
    return third


def grid_density_sample(third, samples=300000):
    n = len(third)
    good = 0
    for _ in range(samples):
        X, Y, Z, W = random.sample(range(n), 4)
        a = third[X][Y]; b = third[Z][W]; c = third[X][Z]; d = third[Y][W]
        if None in (a, b, c, d):
            continue
        ents = {X, Y, Z, W, a, b, c, d}
        if len(ents) != 8:
            continue
        m = third[a][b]
        if m is not None and m == third[c][d] and m not in ents:
            good += 1
    return good / samples


def section_E():
    print("== E. grid density of random STS (fraction of ordered distinct quadruples closing)")
    for n in (19, 31, 43, 67, 99):
        dens = [grid_density_sample(random_sts(n), 200000) for _ in range(3)]
        print(f"  random STS({n}): densities {['%.4f' % d for d in dens]}, n*density ~ {n * sum(dens) / 3:.2f}")
    print("  planar reference: KSTTG STS(19) at p=11: 4104 ordered grids / (19*18*17*16) = "
          f"{4104 / (19 * 18 * 17 * 16):.4f} (n*density = {19 * 4104 / (19 * 18 * 17 * 16):.2f})")


if __name__ == "__main__":
    which = sys.argv[1:] or ["A", "B", "C", "D", "E"]
    for w in which:
        globals()["section_" + w]()
