"""Batch 1: controls and the d = 2 / d = 3 ladders that need symmetry units (see memo section 3)."""
import json
import sys
from plane import Plane
from mc_cp import solve_cp
from run_k import centres_for

jobs = sys.argv[1].split(",")
for job in jobs:
    q, d, conf, k, to = job.split(":")
    q, d, k, to = int(q), int(d), int(k), float(to)
    P = Plane(q)
    O = P.idx[(0, 1, 0)]
    if conf == "k1":
        C = [O]
        # scheme A units (W38/W43/W45): valid for the stabiliser of O; every tier is invariant under it
        u = [P.idx[(0, 0, 1)], P.idx[(0, 1, 1)], P.idx[(1, 0, 1)]]
    else:
        C = centres_for(P, conf, k)
        # torus unit: for the triangle O, A = (0,0), B = (1:0:0) the diagonal group is regular on points off
        # the sides; U2 puts <= 8 (q=7) points of S on the sides and s = 2q+2, so WLOG (1,1) in S.
        u = [P.idx[(1, 1, 1)]] if conf in ("arc",) and k == 3 else []
    r = solve_cp(q, C, "U2", d, units_in=u, timeout=to, P=P)
    r["conf"] = conf
    r["units"] = u
    print(json.dumps(r), flush=True)
