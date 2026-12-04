#!/usr/bin/env python3
"""Positive controls: real cap-4 sets of PG(2,7) and PG(2,11) put into the D-frame
(XY a 2-secant at infinity, X slope 0, Y slope 1, D in XY \\ S vertical, column vector normalised by
x -> alpha x + gamma as in DISPATCH step 4).  Column sizes and per-slope size vectors are read off S in the
ORIGINAL coordinates (S-sizes of lines through D / X / Y / Q_m, minus 1 through X and Y); then the CNF of enc.py
must be satisfied by the transformed A (unit clauses) and must be SAT on its own with a model whose sizes match."""
import os, itertools, random, sys
from pysat.solvers import Solver
from enc import build, sizes_of
from tomv_io import tomv

def load(path, p):
    S = []
    for l in open(path):
        l = l.split("#")[0].split()
        if l: S.append(norm([int(t) for t in l], p))
    return S

def norm(v, p):
    v = [x % p for x in v]
    i = next(x for x in v if x); inv = pow(i, -1, p)
    return tuple(x * inv % p for x in v)

def cross(u, v, p): return norm([u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]], p)
def dot(u, v, p): return sum(a * b for a, b in zip(u, v)) % p

def inv3(N, p):
    import itertools
    det = (N[0][0]*(N[1][1]*N[2][2]-N[1][2]*N[2][1]) - N[0][1]*(N[1][0]*N[2][2]-N[1][2]*N[2][0])
           + N[0][2]*(N[1][0]*N[2][1]-N[1][1]*N[2][0])) % p
    assert det
    di = pow(det, -1, p)
    C = [[(N[(j+1)%3][(i+1)%3]*N[(j+2)%3][(i+2)%3] - N[(j+1)%3][(i+2)%3]*N[(j+2)%3][(i+1)%3]) * di % p
          for j in range(3)] for i in range(3)]
    return C

def mul(M, v, p): return [sum(M[i][j] * v[j] for j in range(3)) % p for i in range(3)]

def run(path, p, rng, nframes, secsize=2):
    # secsize 3: generalised frame for sets with no 2-secant (Klein); the third S-point of XY is a direction in S
    S = load(path, p); Sset = set(S)
    pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
    lsize = lambda L: sum(1 for P in S if dot(L, P, p) == 0)
    assert all(1 <= lsize(L) <= 4 for L in pts)
    sec2 = [(X, Y) for X, Y in itertools.permutations(S, 2) if lsize(cross(X, Y, p)) == secsize]
    frames = [(X, Y, D) for X, Y in sec2 for D in pts if D not in Sset and dot(cross(X, Y, p), D, p) == 0]
    ok = 0
    for X, Y, D in rng.sample(frames, min(nframes, len(frames))):
        XY = cross(X, Y, p)
        a, b = next((a, b) for a in range(1, p) for b in range(1, p)
                    if norm([a*X[i] + b*D[i] for i in range(3)], p) == Y)
        W = next(P for P in pts if dot(XY, P, p))
        N = [[a*X[i], b*D[i], W[i]] for i in range(3)]          # columns aX, bD, W
        M = inv3(N, p)
        assert norm(mul(M, X, p), p) == (1, 0, 0) and norm(mul(M, Y, p), p) == (1, 1, 0) \
            and norm(mul(M, D, p), p) == (0, 1, 0)
        Ninv_dir = lambda m: norm(mul(N, [1, m, 0], p), p)          # original point of slope-m direction
        def vec_through(Q, minus):                                   # S-size vector of lines through Q except XY
            vec = [0] * (p + 1)
            for L in pts:
                if dot(L, Q, p) == 0 and L != XY: vec[lsize(L) - minus] += 1
            return vec
        colvec = vec_through(D, 0)
        A = []
        for P in S:
            if dot(XY, P, p) == 0: continue
            x, y, z = mul(M, P, p); assert z
            zi = pow(z, -1, p); A.append((x * zi % p, y * zi % p))
        col0, _ = sizes_of(A, p)
        assert sorted(col0) == [k for k in range(p + 1) for _ in range(colvec[k])]
        # normalisation of step 4: (a,b) -> (al a + ga, al b + de), F-vector to its lex-min image
        best = min((tuple(col0[(x - ga) * pow(al, -1, p) % p] for x in range(p)), al, ga)
                   for al in range(1, p) for ga in range(p))
        col, al, ga = best; de = rng.randrange(p)
        A = [((al * x + ga) % p, (al * y + de) % p) for x, y in A]
        assert sizes_of(A, p)[0] == list(col)
        spec = [[tuple(vec_through(X, 1))], [tuple(vec_through(Y, 1))]] + \
               [[tuple(vec_through(Ninv_dir(m), int(Ninv_dir(m) in Sset)))] for m in range(2, p)]
        off = [int(norm(mul(N, [1, m, 0], p), p) in Sset) for m in range(p)]
        lines_aff = [L for L in pts if L != XY and dot(L, D, p) != 0]            # non-vertical affine lines
        T = sum(1 for L in lines_aff if lsize(L) == 4)
        K = max(sum(1 for L in pts if dot(L, P, p) == 0 and L != XY and lsize(L) == 4) for P in S if dot(XY, P, p))
        tan = all(any(dot(L, P, p) == 0 and lsize(L) == 1 for L in pts) for P in S)
        s, V = build(p, list(col), spec, (off, K, T, tan) if TYPES else None)
        with Solver(name="cadical195", bootstrap_with=s.cl) as so:
            r1 = so.solve(assumptions=[V[k] for k in A])
            r2 = so.solve()
            Mo = set(l for l in so.get_model() if l > 0)
        B = [k for k in V if V[k] in Mo]
        c2, sp2 = sizes_of(B, p)
        good = r1 and r2 and c2 == list(col) and all(sp2[m] in spec[m] for m in range(p))
        # tomv: X/Y slopes exact, every other slope gets the union list (as REG in the 6-27 input)
        U = sorted({v[0] for v in spec[2:]})
        specU = spec[:2] + [U] * (p - 2)
        nrm = int(len(A) % p != 0)
        ts, done = tomv(p, list(col), specU, nrm)
        tr = lambda B, d: frozenset((a, (b + d) % p) for a, b in B)
        found = any(tr(A, d) in ts for d in range(p))
        allok = all(sizes_of(list(B), p)[0] == list(col) and all(sizes_of(list(B), p)[1][m] in specU[m] for m in range(p)) for B in ts)
        good = good and found and allok
        print(f"    tomv norm={nrm}: {len(ts)} sols, real A found={found}, all sols valid={allok}; {done.split('nodes')[0]}")
        ok += good
        print(f"  {path.split('/')[-1]} frame X={X} Y={Y} D={D} col={col} types={TYPES and (K, T, tan)}: A-in-CNF={r1} free={r2} model-ok={good}")
    return ok, min(nframes, len(frames))

TYPES = len(sys.argv) > 1
rng = random.Random(7)
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../")
tot = good = 0
for f, p, n in [("test_sets/q7_cap4_k5_s16.txt", 7, 4), ("test_sets/q7_cap4_k5_s17.txt", 7, 4),
                ("test_sets/q7_cap4_k6_s19.txt", 7, 4), ("test_sets/q7_cap4_k6_s20.txt", 7, 4),
                ("q11_cap4.txt", 11, 6)]:
    g, t = run(R + f, p, rng, n, 3 if p == 11 else 2); good += g; tot += t
print(f"positive controls: {good}/{tot}")
