"""q = 7, U2 at O, tier d = 2, two centres O and A = (0,0).  Units (1,0), (1,1) in S are WLOG: the group
(x, y) -> (a x, b x + c y) fixes O, A, every vertical's pencil membership and the U2 profile; it is transitive
on affine points with x != 0, and after fixing (1,0) the maps y -> c y are transitive on (1, y), y != 0.
Every vertical carries 2 affine points of S (U2, O not in S)."""
import json
import sys
from plane import Plane
from mc_cp import solve_cp
to = float(sys.argv[1]) if len(sys.argv) > 1 else 240
P = Plane(7)
O, A = P.idx[(0, 1, 0)], P.idx[(0, 0, 1)]
u = [P.idx[(1, 0, 1)], P.idx[(1, 1, 1)]]
r = solve_cp(7, [O, A], "U2", 2, units_in=u, timeout=to, P=P)
r["units"] = u
print(json.dumps(r), flush=True)
