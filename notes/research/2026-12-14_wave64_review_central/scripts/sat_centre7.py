"""square_cost Result 1 / triple_defects at the exact centre of PG(2,7): s = 17 = 2p+3, D = 22 = 3p+1, class C, p = 1 mod 3.
How small can t2 (resp. t3) be over (1..4)-sets of size 17?  Asymptotic claims of the external notes: >= p/2 - O(sqrt p)
(triple_defects) and >= (3/4 - o(1)) p (square_cost); 3p/4 = 5.25, p/2 = 3.5 at p = 7.
Usage: python3 -B sat_centre7.py which bound budget   (which = 2 or 3)   -> prints SAT/UNSAT/UNKNOWN and a witness"""
import sys, itertools, time
import numpy as np
import sat_extra_lib as L
from sat_extra_lib import PG, IDPool, CardEnc, EncType, Solver
which, bound, budget = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
q, s = 7, 17
G = PG(q); N = G.N; pool = IDPool(start_from=N + 1)
cls = L.base(G, 4, pool)
d = [pool.id(('d', l)) for l in range(N)]
for l in range(N):
    pts = [int(i) + 1 for i in G.Lpts[l]]
    for T in itertools.combinations(pts, which):
        cls.append([d[l]] + [-x for x in T] + [x for x in pts if x not in T])
cls += CardEnc.atmost(d, bound, vpool=pool, encoding=EncType.seqcounter).clauses
cls += CardEnc.equals(list(range(1, N + 1)), s, vpool=pool, encoding=EncType.seqcounter).clauses
# symmetry breaking (PGL(3,7) is transitive on ordered quadrangles... we only fix one point of S and one non-point): sound
cls.append([G.idx[(0, 0, 1)] + 1])
t0 = time.time()
with Solver(name='cd15', bootstrap_with=cls) as sol:
    sol.conf_budget(budget); r = sol.solve_limited()
    print(f"q=7 s=17 t{which} <= {bound}: {'SAT' if r else ('UNSAT' if r is False else 'UNKNOWN')} [{time.time()-t0:.0f}s]")
    if r:
        S = [v - 1 for v in sol.get_model()[:N] if v > 0]
        inS = np.zeros(N, bool); inS[S] = True; load = G.I[:, inS].sum(axis=1)
        print("  witness (point indices of plane.PG):", S, " loads histogram:", np.bincount(load).tolist())
