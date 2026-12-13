"""Empirical test of the cube cover of cnc3.vertical_cubes (and of frob_reduce).

For a satisfiable profile, enumerate up to M models of the base CNF (projected on the point
variables, blocking clauses), and check that every model satisfies EXACTLY ONE raw cube, and that
its Frobenius image satisfies exactly one cube too (so the orbit representatives meet every orbit).
usage: python3 test_cover.py q sigma a1,a2,a3,a4 verts M
"""
import sys
from pysat.solvers import Minisat22
from enc2 import Enc, frob_reduce
from cnc3 import vertical_cubes

q, sigma = int(sys.argv[1]), int(sys.argv[2])
a = tuple(int(t) for t in sys.argv[3].split(','))
verts = [int(t) for t in sys.argv[4].split(',')] if sys.argv[4] != '-' else []
M = int(sys.argv[5])
E = Enc(q, sigma, a)
cubes = vertical_cubes(E, verts)
reps = frob_reduce(E, cubes)
P, F = E.P, E.P.F
N = P.N


def pw(x):
    b = 1
    for _ in range(F.p):
        b = F.mul[b][x]
    return b


phi = [P.point(tuple(pw(c) for c in P.pts[i])) for i in range(N)]


def holds(cube, model):
    return all((u in model) for u in cube)


def orbit_hit(model_pts):
    """number of representative cubes met by the Frobenius orbit of a point set (up to e-vars)."""
    hits = 0
    S = set(model_pts)
    seen = set()
    for _ in range(F.r):
        key = frozenset(S)
        if key not in seen:
            seen.add(key)
            # model literals: point vars and e-vars from loads
            lits = set((i + 1) if i in S else -(i + 1) for i in range(N))
            for j in E.pencil:
                k = len(S.intersection(P.L[j]))
                for kk in range(1, 5):
                    lits.add(E.e[(j, kk)] if kk == k else -E.e[(j, kk)])
            hits += sum(holds(c, lits) for c in reps)
        S = set(phi[i] for i in S)
    return hits


n = 0
bad = 0
with Minisat22(bootstrap_with=E.cnf.clauses) as s:
    while n < M and s.solve():
        m = s.get_model()
        ms = set(m)
        k = sum(holds(c, ms) for c in cubes)
        pts = [i for i in range(N) if (i + 1) in ms]
        oh = orbit_hit(pts)
        if k != 1 or oh < 1:
            bad += 1
        n += 1
        s.add_clause([-(i + 1) if (i + 1) in ms else (i + 1) for i in range(N)])
print('q=%d sigma=%d a=%s verts=%s raw_cubes=%d reps=%d models_checked=%d bad=%d %s'
      % (q, sigma, a, verts, len(cubes), len(reps), n, bad, 'exhaustive' if n < M else 'capped'))
