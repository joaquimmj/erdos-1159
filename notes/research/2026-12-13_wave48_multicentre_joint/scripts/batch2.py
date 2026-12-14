"""Batch 2: RoundingSat on the unary PB encoding (mc.build(unary=True)) for the q = 7, tier d = 2 ladder.
k = 2: centres O, A = (0,0), units (1,0), (1,1) (see k2d2.py); k = 3: triangle O, A, B = (1:0:0), unit (1,1)
(see batch1.py).  usage: batch2.py timeout [proof]"""
import json
import sys
from plane import Plane
from solve import solve
to = float(sys.argv[1])
proof = len(sys.argv) > 2
P = Plane(7)
O, A, B = P.idx[(0, 1, 0)], P.idx[(0, 0, 1)], P.idx[(1, 0, 0)]
for name, C, u in (("k2d2", [O, A], [P.idx[(1, 0, 1)], P.idx[(1, 1, 1)]]),
                   ("k3d2", [O, A, B], [P.idx[(1, 1, 1)]])):
    r = solve(7, C, "U2", 2, units_in=u, timeout=to, P=P, unary=True, name=name, proof=proof)
    r["units"] = u
    print(json.dumps(r), flush=True)
