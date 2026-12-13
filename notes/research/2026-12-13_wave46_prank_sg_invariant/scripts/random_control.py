"""Control: uniformly random point sets of the witness sizes (not blocking, loads unbounded) at
p = 13, 23, 41.  Same statistics as run_witnesses.py for k = 3."""
import sys, os, random, json
sys.dont_write_bytecode = True
from pg2 import GF, all_points
from prank import rich_rows, rank_mod, rank_Q, free_points
random.seed(46)
for p, s, reps in [(13, 29, 30), (23, 57, 30), (41, 99, 20)]:
    F = GF(p); pts = all_points(F); bad = 0; frees = []
    for _ in range(reps):
        P = random.sample(pts, s); rows = rich_rows(F, P, 3)
        rq = rank_Q(rows, s); fr = free_points(rows, s); frees.append(fr)
        bad += (rq != s - fr) or (rank_mod(rows, s, p) != rq)
    print(json.dumps(dict(p=p, s=s, reps=reps, sets_with_rank_ne_n_minus_free_or_p_defect=bad, free_points=frees)))
