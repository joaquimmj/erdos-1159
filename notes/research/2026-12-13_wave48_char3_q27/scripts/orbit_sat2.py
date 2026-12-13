"""Strengthened elation-orbit model for U2 at q = 3^h (translation u: (x,y) -> (x+1,y)), with cubes.

Derived constraints (memo Lemma E, solid): slope 0 in I; every horizontal line holds at most one orbit
(=> the 2-sets Y_r are pairwise disjoint).  For U2, I = {0, m1}; cubes over m1 up to the normalizer
{x -> +-x + c, y -> b y + d, Frobenius}: with column 0 = {0,1} fixed, x -> -x and Frobenius still act,
m1 -> -m1, m1 -> m1^3.  One cube per orbit of <-1, Frob> on F_q^*.
usage: orbit_sat2.py h [conflict_budget_per_cube] [--only CUBE] [--sub N] [--solver NAME] [--cnfdir DIR]
"""
import sys, os, json, argparse, time, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool, CNF
from pysat.solvers import Solver

ap = argparse.ArgumentParser()
ap.add_argument("h", type=int); ap.add_argument("tl", type=float, nargs="?", default=300)
ap.add_argument("--cnfdir"); ap.add_argument("--only", type=int, default=None)
ap.add_argument("--sub", type=int, default=0, help="number of second-coset subcubes to try (0 = no split)")
ap.add_argument("--solver", default="cadical195")
args = ap.parse_args()
F = GF(3, args.h); q = F.q; A, Mu = F.add, F.mul
pool = IDPool(); cnf = CNF()
reps = [x for x in range(q) if x % 3 == 0]          # digit_0 = 0: coset representatives of F_3 = <1>
cos = {x: x - x % 3 for x in range(q)}              # representative of x + F_3
o = lambda r, y: pool.id(("o", r, y))
s = lambda m: pool.id(("s", m))
for r in reps:
    pass
_ = [o(r, y) for r in reps for y in range(q)]; _ = [s(m) for m in range(q)]


def card(lits, lo, hi):
    if hi is not None and hi < len(lits):
        cnf.extend(CardEnc.atmost(lits, bound=hi, vpool=pool, encoding=EncType.seqcounter).clauses)
    if lo:
        cnf.extend(CardEnc.atleast(lits, bound=lo, vpool=pool, encoding=EncType.seqcounter).clauses)


for r in reps:
    card([o(r, y) for y in range(q)], 2, 2)
card([s(m) for m in range(q)], 2, 2)
cnf.append([s(0)])
for y in range(q):                                   # horizontal lines: <= 1 orbit (pairwise AMO)
    lits = [o(r, y) for r in reps]
    for i in range(len(lits)):
        for j in range(i + 1, len(lits)):
            cnf.append([-lits[i], -lits[j]])
done = set()
for m in range(1, q):
    for t in range(q):
        lits = [o(cos[x], int(A[Mu[m, x], t])) for x in range(q)] + [s(m)]
        key = tuple(sorted(lits))
        if key in done:
            continue
        done.add(key)
        card(lits, 1, 4)
cnf.append([o(0, 0)]); cnf.append([o(0, 1)])
# cubes on m1
seen = set(); cubes = []
for m in range(1, q):
    if m in seen:
        continue
    orb = set(); frontier = [m]
    while frontier:
        z = frontier.pop()
        if z in orb:
            continue
        orb.add(z); frontier += [int(F.neg[z]), int(F.frob[z])]
    seen |= orb; cubes.append((m, sorted(orb)))
sys.stderr.write(f"q={q}: vars {pool.top}, clauses {len(cnf.clauses)}, cubes {len(cubes)}\n")
for ci, (m1, orb) in enumerate(cubes):
    if args.only is not None and ci != args.only:
        continue
    assum = [s(m1)]
    if args.cnfdir:
        c2 = CNF(from_clauses=cnf.clauses + [[s(m1)]])
        c2.to_file(os.path.join(args.cnfdir, f"u2_q{q}_transl_m1_{m1}.cnf"))
    subs = [[]]
    if args.sub:
        import itertools as _it
        subs = [[o(3, a), o(3, b)] for a, b in _it.combinations(range(2, q), 2)][:args.sub]
    for sc in subs:
        t0 = time.process_time()
        with Solver(name=args.solver, bootstrap_with=cnf.clauses) as S:
            # args.tl is a conflict budget (threading-based interrupts did not fire: the solver holds the GIL)
            S.conf_budget(int(args.tl))
            res = S.solve_limited(assumptions=assum + sc)
            sol = None
            if res:
                mod = set(l for l in S.get_model() if l > 0)
                sol = sorted([x * q + y for x in range(q) for y in range(q) if o(cos[x], y) in mod] +
                             [q * q + m for m in range(q) if s(m) in mod])
        print(json.dumps({"q": q, "cube": ci, "m1": m1, "sub": sc, "orbit": orb, "solver": args.solver,
                          "result": {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[res],
                          "cpu_s": round(time.process_time() - t0, 1), "sol": sol}), flush=True)
