"""Characteristic side: l-ranks of the k-rich incidence matrices of YES-type sets in PG(2,p^r):
q = 9 Baer subplane, Hermitian unital, CP-SAT (1..4)-sets of PG(2,9); q = 27 two-graph (and its SG-free
27-point core {(x, x^3)}); q = 16 Baer subplane PG(2,4) (a (1..5)-set, c(PG(2,4^s)) <= 5)."""
import sys, os, json, glob
sys.dont_write_bytecode = True
import pg2
from pg2 import GF, line_loads, norm, all_points
import constructions as K
from prank import rich_rows, rank_mod, rank_Q, free_points
HERE = os.path.dirname(os.path.abspath(__file__))
pg2.IRRED[(2, 4)] = [1, 1, 0, 0]          # x^4 = x + 1
ELLS = (2, 3, 5, 7, 11, 13)


def rep(name, F, P):
    n = len(P); ll = line_loads(F, P); C = int(ll.max())
    o = dict(name=name, q=F.q, n=n, loads=f"{ll.min()}..{C}")
    for k in sorted({3, C}):
        rows = rich_rows(F, P, k); rq = rank_Q(rows, n)
        o[f"k{k}"] = dict(lines=len(rows), free=free_points(rows, n), rankQ=rq,
                          defect={l: rq - rank_mod(rows, n, l) for l in ELLS if rq - rank_mod(rows, n, l)})
    print(json.dumps(o), flush=True)


F9, F27 = GF(3, 2), GF(3, 3)
rep("q9 Baer", F9, K.baer9(F9)); rep("q9 unital", F9, K.unital9(F9)); rep("q9 gamma=AG(2,3) (not blocking)", F9, K.gamma(F9))
for f in sorted(glob.glob(os.path.join(HERE, "..", "out", "sets_q9_C4_*.json"))):
    for i, P in enumerate(json.load(open(f))):
        rep(f"q9 CP-SAT {os.path.basename(f)}#{i}", F9, [tuple(v) for v in P])
rep("q27 two-graph + ideal pt", F27, K.twograph(F27))
rep("q27 core {(x,x^3)} (not blocking)", F27, K.gamma(F27))
F16 = GF(2, 4)
sub = [a for a in range(16) if F16.pw(a, 4) == a]
rep("q16 Baer PG(2,4)", F16, sorted({norm(F16, v) for v in all_points(F16) if all(x in sub for x in v)}))
