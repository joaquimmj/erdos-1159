"""Adversarial SAT searches (exact, small planes).
 (a) deficit Theorem A, finite form (3) at t = 2:  loads in 1..C, t1 tangents, e = isqrt(2 t1) < p - max(C,2)
     ==>  4 s >= 10 p - 5 e.   Search for a violating set (expected UNSAT).
 (b) square_cost Result 1 at the exact centre (class C, D = 3q+1): is min(t2,t3) < 3q/4 possible at small q?
     (the claim is asymptotic, (3/4 - o(1)) p, so a small-q example is data, not a refutation).
Usage: python3 -B sat_extra.py a > ../out/sat_extra_a.txt ; python3 -B sat_extra.py b > ../out/sat_extra_b.txt"""
import sys, itertools, time
W63 = '/home/user/erdos-1159/notes/research/2026-12-14_wave63_review_conic/scripts'
sys.path.insert(0, W63)
from plane import PG
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def base(G, C, pool):
    cls = []
    for l in range(G.N):
        lits = [int(i) + 1 for i in G.Lpts[l]]
        cls.append(lits)
        if C < G.q + 1:
            cls += CardEnc.atmost(lits, C, vpool=pool, encoding=EncType.seqcounter).clauses
    return cls

def solve(cls, budget=3000000):
    with Solver(name='cd15', bootstrap_with=cls) as sol:
        sol.conf_budget(budget)
        r = sol.solve_limited()
        return r, (sol.get_model() if r else None)

def thmA(p, C, t1max, smax):
    G = PG(p); N = G.N; pool = IDPool(start_from=N + 1)
    cls = base(G, C, pool)
    u = [pool.id(('u', l)) for l in range(N)]
    for l in range(N):                         # u_l or load >= 2
        pts = [int(i) + 1 for i in G.Lpts[l]]
        for i in pts:
            cls.append([u[l]] + [j for j in pts if j != i])
    if t1max == 0:
        cls += [[-x] for x in u]
    else:
        cls += CardEnc.atmost(u, t1max, vpool=pool, encoding=EncType.seqcounter).clauses
    cls += CardEnc.atmost(list(range(1, N + 1)), smax, vpool=pool, encoding=EncType.seqcounter).clauses
    t0 = time.time(); r, m = solve(cls)
    print(f"(a) p={p} C={C} t1<={t1max} s<={smax}: {'SAT (VIOLATION)' if r else ('UNSAT' if r is False else 'UNKNOWN')}  [{time.time()-t0:.1f}s]", flush=True)
    if r:
        print("    set:", [v - 1 for v in m[:N] if v > 0])

def centre(q, s, which, bound, budget=1500000):
    """(1..4)-set of size s with #lines of load `which` <= bound."""
    G = PG(q); N = G.N; pool = IDPool(start_from=N + 1)
    cls = base(G, 4, pool)
    d = [pool.id(('d', l)) for l in range(N)]
    for l in range(N):
        pts = [int(i) + 1 for i in G.Lpts[l]]
        for T in itertools.combinations(pts, which):
            cls.append([d[l]] + [-x for x in T] + [x for x in pts if x not in T])
    cls += CardEnc.atmost(d, bound, vpool=pool, encoding=EncType.seqcounter).clauses
    cls += CardEnc.equals(list(range(1, N + 1)), s, vpool=pool, encoding=EncType.seqcounter).clauses
    t0 = time.time(); r, m = solve(cls, budget)
    print(f"(b) q={q} s={s}: exists set with t{which} <= {bound}?  {'SAT' if r else ('UNSAT' if r is False else 'UNKNOWN')}  [{time.time()-t0:.1f}s]", flush=True)
    return r

mode = sys.argv[1] if len(sys.argv) > 1 else 'a'
if mode == 'a':
    print("(a) deficit Theorem A (3), t = 2   [p=7, C=4, t1<=4, s<=14 is excluded by the incidence moments alone; not run]")
    thmA(5, 4, 0, 12); thmA(5, 3, 1, 11)
    print("    controls without the cap hypothesis (C = p+1: full lines permitted): p=5, t1=0, s<=12; s<=11")
    thmA(5, 6, 0, 12); thmA(5, 6, 0, 11)
    thmA(7, 6, 0, 17); thmA(7, 5, 1, 16)
    sys.exit()
print("(b) exact centre, class C: smallest possible t2 and t3")
for (q, s) in [(4, 11), (5, 12)]:          # q = 7, s = 17: see sat_centre7.py
    for which in (2, 3):
        unknown = []
        for bound in range(0, 3 * q):
            r = centre(q, s, which, bound)
            if r is None:
                unknown.append(bound)
            if r:
                print(f"    => min t{which} at q={q}, s={s} is " + (f"{bound}" if not unknown else f"in [{unknown[0]}, {bound}] (UNKNOWN at {unknown})")
                      + f"   (3q/4 = {3*q/4}, q/2 = {q/2})", flush=True)
                break
