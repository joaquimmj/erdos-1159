"""Orbit (symmetry-invariant) SAT model for pencil-uniform (1..4)-sets at R = (0:1:0), q = 3^h.

Shape B0(k): R not in S, every column x = c holds exactly 2 affine points, |S n l_inf| = k, every line load in [1,4].
U2 = B0(2) (all q+1 lines through R of load 2).
Symmetry u of order 3 fixing R (WLOG after conjugation in the flag stabiliser, see memo §3):
  transl : (x, y) -> (x + 1, y)        (elation, axis l_inf, centre (1:0:0))
  regunip: (x, y) -> (x + 1, y + x)    (regular unipotent fixing R; forces k = 3)
  frob   : (x, y) -> (x^3, y^3)        (field automorphism; order h; fixes R and the F_3-subplane)
S is a union of <u>-orbits.  Symmetry breaking: (0,0), (0,1) in S (column 0 = {0,1}), valid for both maps
(y -> b y + d commutes with u).

usage: orbit_sat.py h map k [maxsols] [--cnf out.cnf]
prints SAT/UNSAT, writes solutions (W45 encoding x*q+y, q*q+m) as jsonl to stdout lines prefixed 'SOL '.
"""
import sys, os, json, argparse
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool, CNF
from pysat.solvers import Solver

ap = argparse.ArgumentParser()
ap.add_argument("h", type=int); ap.add_argument("map"); ap.add_argument("k", type=int)
ap.add_argument("maxsols", type=int, nargs="?", default=1)
ap.add_argument("--cnf"); ap.add_argument("--nobreak", action="store_true")
args = ap.parse_args()
F = GF(3, args.h); q = F.q
A, Mu = F.add, F.mul


def umap(x, y):
    if args.map == "transl":
        return int(A[x, 1]), y
    if args.map == "frob":
        return int(F.frob[x]), int(F.frob[y])
    return int(A[x, 1]), int(A[y, x])


def slope_map(m):
    if args.map == "frob":
        return int(F.frob[m])
    return m if args.map == "transl" else int(A[m, 1])


pool = IDPool()
orb = {}
for x in range(q):
    for y in range(q):
        if (x, y) in orb:
            continue
        o = [(x, y)]
        while True:
            n = umap(*o[-1])
            if n == o[0]:
                break
            o.append(n)
        v = pool.id(("o", x, y))
        for pt in o:
            orb[pt] = v
sorb = {}
for m in range(q):
    if m in sorb:
        continue
    o = [m]
    while slope_map(o[-1]) != m:
        o.append(slope_map(o[-1]))
    v = pool.id(("s", m))
    for t in o:
        sorb[t] = v
cnf = CNF()


def card(lits, lo, hi):
    lits = list(lits)
    if hi is not None and hi < len(lits):
        cnf.extend(CardEnc.atmost(lits, bound=hi, vpool=pool, encoding=EncType.seqcounter).clauses)
    if lo is not None and lo > 0:
        cnf.extend(CardEnc.atleast(lits, bound=lo, vpool=pool, encoding=EncType.seqcounter).clauses)


def weighted(pts_vars):
    # a line may contain several points of the same orbit (only for invariant lines); expand with multiplicity
    return pts_vars

done = set()
# columns: exactly 2 affine points (each orbit var meets a column in <= 1 point, since u moves x)
for x in range(q):
    card([orb[(x, y)] for y in range(q)], 2, 2)
# l_inf: exactly k slope points; slope orbit vars with multiplicity
card([sorb[m] for m in range(q)], args.k, args.k)
# non-vertical lines y = m x + t
nlines = 0
for m in range(q):
    for t in range(q):
        lits = [orb[(x, int(A[Mu[m, x], t]))] for x in range(q)] + [sorb[m]]
        key = tuple(sorted(lits))
        if key in done:
            continue
        done.add(key)
        nlines += 1
        card(lits, 1, 4)
if not args.nobreak:
    cnf.append([orb[(0, 0)]]); cnf.append([orb[(0, 1)]])
nvar = pool.top
sys.stderr.write(f"q={q} map={args.map} k={args.k}: orbit vars {len(set(orb.values()))}, slope vars {len(set(sorb.values()))}, "
                 f"distinct line constraints {nlines}, clauses {len(cnf.clauses)}\n")
if args.cnf:
    cnf.to_file(args.cnf)
prim = sorted(set(orb.values()) | set(sorb.values()))
nsol = 0
with Solver(name="cadical195", bootstrap_with=cnf.clauses) as s:
    while nsol < args.maxsols and s.solve():
        model = set(l for l in s.get_model() if l > 0)
        pts = [x * q + y for (x, y), v in orb.items() if v in model] + [q * q + m for m, v in sorb.items() if v in model]
        print("SOL " + json.dumps({"pts": sorted(pts), "k": args.k}), flush=True)
        nsol += 1
        s.add_clause([-v if v in model else v for v in prim])
    print(f"RESULT q={q} map={args.map} k={args.k} nsol={nsol} complete={nsol < args.maxsols}", flush=True)
