"""Variant B: every centre carries a prescribed central profile. (i) all three triangle centres U2;
(ii) O = U2, the other two centres any profile with pencil variance V < 2. Tier d = 1, q = 7 (and q = 9 control
for (ii)), CP-SAT, one worker."""
import json
import sys
from plane import Plane
from mc import profiles
from mc_cp import solve_cp
from run_k import centres_for
to = float(sys.argv[1])
for q in (7, 9):
    P = Plane(q)
    C = centres_for(P, "arc", 3)
    low = [(s, a) for s, a, _, V in profiles(q, 2)]
    for tag, other in (("allU2", [(0, (0, q + 1, 0, 0))]), ("V<2", low)):
        r = solve_cp(q, C, "U2", 1, other_prof=other, timeout=to, P=P)
        r["variant"] = tag
        r.pop("S", None)
        print(json.dumps(r), flush=True)
