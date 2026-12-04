#!/usr/bin/env python3
"""Lemma T (dual curve of the cube directions) -- statement, proof, exact checks (stdlib, integers mod p).
Setting: S in PG(2,p), p prime, line l, A = S minus l, |A| = p + 3f with f >= 1, 3f <= p-2. Affine coordinates with
l: z = 0, vertical direction V in l; non-vertical lines y = mx + c; n_m(c) = |A cap {y = mx + c}|.
A direction R_m = (1,m,0) not in S is a CUBE direction if every line through R_m other than l meets A in 1 or 4
points; then (sum = p + 3f) exactly f of them are 4-lines: the F-lines of R_m.
Definition. pi_k(Y) = (1/3) sum_{(a,b) in A} (b - aY)^k (k = 1..f), e_j(Y) from pi_1..pi_j by Newton's identities
(j! invertible, j <= f < p), H(X,Y) = X^f - e1(Y) X^(f-1) + ... + (-1)^f e_f(Y).
 (T1) deg e_j <= j (e_j is isobaric of weight j in the pi_k, deg pi_k <= k), so H has total degree <= f and is monic
      in X. At a cube direction m: P_k(m) = sum_c n_m(c) c^k = sum_c (n_m(c) - 1) c^k (sum_c c^k = 0 for 1 <= k <= p-2)
      = 3 sum_{F-lines} d^k, so pi_k(m) are the power sums of the f intercepts d of the F-lines and
      H(X,m) = prod (X - d).
 (T2) For an affine point Q = (x0,y0), eta_Q(Y) = H(y0 - x0 Y, Y) has degree <= f. Homogenised it is a binary form of
      degree f on the p+1 directions of l (value at V: the Y^f coefficient, = the same construction for the pencil of
      V with intercepts c = -a); eta_Q(D) = 0 iff the line QD is an "H-root line" of D (its intercept is a root of
      H(X,D)); at a cube direction the H-root lines are exactly the F-lines. So: every affine point lies on <= f
      H-root lines (in particular on <= f F-lines) or on an H-root line in every direction (eta_Q = 0, i.e. the
      linear form X + x0 Y - y0 divides H: Q is a CENTER). H has at most f linear factors, so at most f centers.
Corollary (6-24, t4 = 36, l a 2-secant: |A| = 22, f = 3; triple points = outside points of type (10,1,0,3), whose
only 2-secant is l, are exactly the cube directions on l; take V in S cap l). Let n = #triple points on l.
 Each F-line meets l in a point outside S, so its 4 points are in A; the 3n F-lines are distinct; sum_{Q in A} #F(Q)
 = 12 n. A center Q has #F(Q) <= n and is on an F-line through every triple point: if Q is not in S, v4(Q) >= n, so
 n <= 3 (F4: v4 <= 3 off S). For n >= 4 the centers are d <= 3 points of A and 12 n <= 3 (22 - d) + n d, i.e.
 n <= 6 (d = 0, 1: n <= 5; d >= 2: H splits into three center pencils, d = 3, n <= 6). Hence:
   **every 2-secant carries at most 6 triple points** (n = 6 forces 3 centers in S whose 6 four-secants all pass
   through the 6 triple points of l). Also, for n >= 5, rho_4 (rho.py, a polynomial of degree <= 4 in the direction,
   vanishing at every triple point) vanishes at all 14 directions of l (rho4f.py, test_rho4poly.py).
usage: lemmaT.py setfile p        (all lines l with |A| - p = 3f, 1 <= 3f <= p-2)
       lemmaT.py --random p f trials seed   (planted cube directions)"""
import sys, itertools, random

def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            i = pow(x, p-2, p); return tuple(y*i % p for y in v)
def allpts(p): return sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
def dot(u, v, p): return sum(a*b for a, b in zip(u, v)) % p

def frame(l, p, V=None):
    """3x3 matrix rows (fx, fy, fz) of linear forms with fz = l, invertible; fx(V) = 0 (V on l = vertical direction)."""
    for fx in allpts(p):
        if V is not None and dot(fx, V, p): continue
        for fy in allpts(p):
            M = [fx, fy, l]
            d = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
                 + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % p
            if d: return M

def polyval(c, x, p):  # c[j] = coefficient of Y^j
    return sum(cj*pow(x, j, p) for j, cj in enumerate(c)) % p

def interp_deg(vals, p):
    """degree of the unique poly of degree <= p-1 with values vals[m], m in GF(p) (Lagrange, exact)."""
    coef = [0]*p
    for m0, v in enumerate(vals):
        if not v: continue
        # basis poly L_{m0}(Y) = 1 - (Y - m0)^(p-1)
        # (Y - m0)^(p-1) = sum_j C(p-1,j) Y^j (-m0)^(p-1-j)
        from math import comb
        b = [(-comb(p-1, j)*pow(-m0, p-1-j, p)) % p for j in range(p)]; b[0] = (b[0] + 1) % p
        coef = [(c + v*x) % p for c, x in zip(coef, b)]
    d = max((j for j in range(p) if coef[j]), default=-1)
    return d, coef

def newton_e(pis, f, p):
    """pis[k] = k-th power sum (k=1..f) -> elementary e_1..e_f (mod p)."""
    e = [1]
    for j in range(1, f+1):
        s = sum((-1)**(i-1) * e[j-i] * pis[i] for i in range(1, j+1)) % p
        e.append(s * pow(j, p-2, p) % p)
    return e

def check_line(S, l, p, verbose=False):
    A3 = [P for P in S if dot(l, P, p)]
    e = len(A3) - p
    if not (e > 0 and e % 3 == 0 and e <= p-2): return None
    f = e // 3
    onl = [P for P in S if dot(l, P, p) == 0]
    M = frame(l, p, onl[0] if onl else None)   # vertical direction = a point of S on l when there is one
    def aff(P):
        x, y, z = (dot(r, P, p) for r in M); iz = pow(z, p-2, p); return (x*iz % p, y*iz % p)
    A = [aff(P) for P in A3]
    assert len(set(A)) == len(A)
    i3 = pow(3, p-2, p)
    # e_j(Y) as polynomials: compute values at all m, interpolate, check degree <= j
    Evals = {}
    for m in range(p):
        pis = [None] + [sum(pow((b - m*a) % p, k, p) for a, b in A) * i3 % p for k in range(1, f+1)]
        Evals[m] = newton_e(pis, f, p)
    ecoef = [None]
    for j in range(1, f+1):
        d, c = interp_deg([Evals[m][j] for m in range(p)], p)
        assert d <= j, ('T1 degree', j, d); ecoef.append(c)
    Hm = lambda X, m: sum((-1)**j * Evals[m][j] * pow(X, f-j, p) for j in range(f+1)) % p
    # directions: slope m <-> projective point M^-1 (1, m, 0); S-membership via counts on affine lines
    cube = {}
    lineset = lambda m, c: [(a, b) for a, b in A if (b - m*a - c) % p == 0]
    # which directions are in S: R in S iff its projective point is in S
    Minv_dir = {}
    for P in allpts(p):
        if dot(l, P, p) == 0:
            x, y, _ = (dot(r, P, p) for r in M)
            key = ('v',) if x == 0 else ('m', y*pow(x, p-2, p) % p)
            Minv_dir[key] = P
    Sset = set(S)
    for m in range(p):
        if Minv_dir[('m', m)] in Sset: continue
        sizes = {c: len(lineset(m, c)) for c in range(p)}
        if all(v in (1, 4) for v in sizes.values()):
            ds = [c for c in range(p) if sizes[c] == 4]; assert len(ds) == f
            cube[m] = ds
            for X in range(p):  # (T1) H(X,m) = prod (X - d)
                pr = 1
                for d in ds: pr = pr*(X - d) % p
                assert Hm(X, m) == pr, ('T1 value', m)
    # (T2)
    ncent = 0; maxF = 0; inc = 0
    for x0 in range(p):
        for y0 in range(p):
            vals = [Hm((y0 - x0*Y) % p, Y) for Y in range(p)]
            d, _ = interp_deg(vals, p); assert d <= f, ('T2 degree', d)
            nF = sum(1 for m, ds in cube.items() if (y0 - m*x0) % p in ds)
            if (x0, y0) in A: inc += nF
            if d == -1:
                ncent += 1; assert nF == len(cube), 'center not on all'
            else:
                assert nF <= f, ('T2 bound', nF); maxF = max(maxF, nF)
    assert ncent <= f
    assert inc == 4*f*len(cube)
    return f, len(cube), ncent, maxF

def main():
    if sys.argv[1] == '--random':
        p, f, trials, seed = map(int, sys.argv[2:6]); rnd = random.Random(seed); tot = 0; ncube = 0
        P = allpts(p)
        for t in range(trials):
            # plant one or two cube directions on l: z = 0 (l = (0,0,1)), affine A built line by line
            l = (0, 0, 1)
            m0 = rnd.randrange(p); fours = rnd.sample(range(p), f)
            A = set()
            for c in range(p):
                xs = rnd.sample(range(p), 4 if c in fours else 1)
                for a in xs: A.add((a, (m0*a + c) % p))
            S = [norm((a, b, 1), p) for a, b in A] + [norm((0, 1, 0), p)]  # vertical direction in S
            r = check_line(S, norm(l, p), p)
            assert r is not None and r[1] >= 1; tot += 1; ncube += r[1]
        print(f'random p={p} f={f}: {tot} planted sets, {ncube} cube directions, T1 and T2 hold')
        return
    path, p = sys.argv[1], int(sys.argv[2])
    S = [norm(map(int, ln.split()), p) for ln in open(path) if ln.strip() and not ln.startswith('#')]
    stats = {}
    for l in allpts(p):
        r = check_line(S, l, p)
        if r is None: continue
        w = sum(1 for P in S if dot(l, P, p) == 0)
        key = (w, r[0]); st = stats.setdefault(key, [0, 0, 0, 0])
        st[0] += 1; st[1] = max(st[1], r[1]); st[2] += r[2]; st[3] = max(st[3], r[3])
    for (w, f), (nl, mx, nc, mf) in sorted(stats.items()):
        print(f'{path}: w={w} f={f}: {nl} lines checked, max cube directions per line {mx}, centers {nc}, max F-lines on a non-center {mf} (<= f)')

if __name__ == '__main__':
    main()
