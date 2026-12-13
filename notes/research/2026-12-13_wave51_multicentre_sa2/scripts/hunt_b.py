"""Cube 0 of k = 2 (both O and A carry U2), wave-48 CP-SAT encoding with other_prof = U2.
usage: hunt_b.py q timeout seed"""
import sys, json
from plane import Plane
from mc_cp import solve_cp
q, to, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
P = Plane(q)
O, A = P.idx[(0, 1, 0)], P.idx[(0, 0, 1)]
u = [P.idx[(1, 0, 1)], P.idx[(1, 1, 1)]]
r = solve_cp(q, [O, A], "U2", 2, other_prof="U2", units_in=u, timeout=to, P=P, seed=seed)
r["units"] = u
print(json.dumps(r), flush=True)
