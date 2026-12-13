"""Cube-and-conquer over the pencil profile at the second centre A (RoundingSat, OPB of opb2.model).
usage: cubes.py q kind d timeout [proof] [redundant0]
kind k2: centres O, A = (0,0), units (1,0), (1,1); k3: triangle O, A, B = (1:0:0), unit (1,1)."""
import sys
import json
from plane import Plane
from opb2 import solve, profiles_at

q, kind, d, to = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
proof = "proof" in sys.argv[5:]
red = "redundant0" not in sys.argv[5:]
only = [a for a in sys.argv[5:] if a.startswith("only=")]
P = Plane(q)
O, A, B = P.idx[(0, 1, 0)], P.idx[(0, 0, 1)], P.idx[(1, 0, 0)]
if kind == "k2":
    C, u = [O, A], [P.idx[(1, 0, 1)], P.idx[(1, 1, 1)]]
else:
    C, u = [O, A, B], [P.idx[(1, 1, 1)]]
prs = profiles_at(q)
sel = range(len(prs)) if not only else [int(t) for t in only[0][5:].split(",")]
for i in sel:
    r, fn = solve(q, C, d, u, cube=(A, prs[i]), redundant=red, timeout=to, name=f"q{q}{kind}d{d}c{i}",
                  proof=proof, P=P)
    r["cube_id"] = i
    r.pop("S", None) if not r["status"].startswith("SAT") else None
    print(json.dumps(r), flush=True)
