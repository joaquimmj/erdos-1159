"""Write the (1..C)-set problem of PG(2,q) as OPB.
modes: plain | agg (adds aggregated orbit-sum constraints: k>=q+1, k<=Cq, star rows q x_P + k <= C(q+1))
       | aggsb (agg + symmetry breaking x_0 = 1, valid since PGL(3,q) is point transitive)"""
import sys
from plane import plane
q, C, mode, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
F, pts, idx, norm, lines = plane(q)
N = len(pts)
cons = []
for L in lines:
    t = " ".join(f"+1 x{P+1}" for P in L)
    cons.append(f"{t} >= 1 ;")
    cons.append(" ".join(f"-1 x{P+1}" for P in L) + f" >= {-C} ;")
if mode.startswith("agg"):
    allv = " ".join(f"+1 x{P+1}" for P in range(N))
    cons.append(f"{allv} >= {q+1} ;")
    cons.append(" ".join(f"-1 x{P+1}" for P in range(N)) + f" >= {-C*q} ;")
    for P in range(N):
        cons.append(f"-{q} x{P+1} " + " ".join(f"-1 x{R+1}" for R in range(N)) + f" >= {-C*(q+1)} ;")
if mode == "aggsb":
    cons.append("+1 x1 >= 1 ;")
with open(out, "w") as f:
    f.write(f"* #variable= {N} #constraint= {len(cons)}\n")
    f.write("\n".join(cons) + "\n")
