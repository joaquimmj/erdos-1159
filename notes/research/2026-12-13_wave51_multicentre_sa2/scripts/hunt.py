"""SAT hunt with the wave-48 CP-SAT encoding (mc_cp.solve_cp) for R(q, centres, U2, d).
usage: hunt.py q kind d timeout seed ; kind k2 / k3 (units as in cubes.py)."""
import sys, json
from plane import Plane
from mc_cp import solve_cp
q, kind, d, to, seed = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
P = Plane(q)
O, A, B = P.idx[(0, 1, 0)], P.idx[(0, 0, 1)], P.idx[(1, 0, 0)]
if kind == "k2":
    C, u = [O, A], [P.idx[(1, 0, 1)], P.idx[(1, 1, 1)]]
else:
    C, u = [O, A, B], [P.idx[(1, 1, 1)]]
r = solve_cp(q, C, "U2", d, units_in=u, timeout=to, P=P, seed=seed)
r["units"] = u
print(json.dumps(r), flush=True)
