"""Single-centre (k = 1) tier-d witnesses for U2 at q, with scheme-A units, several seeds (CP-SAT)."""
import json
import sys
from plane import Plane
from mc_cp import solve_cp
q, d, seeds, to = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
P = Plane(q)
O = P.idx[(0, 1, 0)]
u = [P.idx[(0, 0, 1)], P.idx[(0, 1, 1)], P.idx[(1, 0, 1)]]
for sd in range(seeds):
    r = solve_cp(q, [O], "U2", d, units_in=u, timeout=to, P=P, seed=sd)
    r["seed"] = sd
    print(json.dumps(r), flush=True)
