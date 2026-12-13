"""Turn a RoundingSat proof for X.solver.opb into a VeriPB proof for X.base.opb.
The aggregated rows of the solver instance are re-derived from the base rows by explicit
cutting-planes steps (sums + one division each for the two k-rows; plain sums for the stars).
usage: python3 wrap_proof.py q C nbase in.pbp out.pbp      (streams; works for GB-size proofs)"""
import sys
from plane import plane
q, C, nbase, fin, fout = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
F, pts, idx, norm, lines = plane(q)
N = len(pts)
low = [2 * i + 1 for i in range(len(lines))]
up = [2 * i + 2 for i in range(len(lines))]
def chain(ids):
    s = f"{ids[0]}"
    for i in ids[1:]:
        s += f" {i} +"
    return s
pre = [f"p {chain(low)} {q+1} d", f"p {chain(up)} {q+1} d"]
for P in range(N):
    pre.append("p " + chain([up[i] for i, L in enumerate(lines) if P in L]))
with open(fin) as f, open(fout, "w") as g:
    for line in f:
        if line.startswith("f "):
            nsolver = int(line.split()[1])
            assert nsolver == nbase + len(pre), (nsolver, nbase, len(pre))
            g.write(f"f {nbase}\n")
            g.write("\n".join(pre) + "\n")
        else:
            g.write(line)
