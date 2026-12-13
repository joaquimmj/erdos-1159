"""Write the (1..C)-set problem of PG(2,q) in OPB with a header RoundingSat's proof logger accepts.

usage: python3 mkinst.py q C sb out_base
  sb = 0 (no symmetry breaking), 1 (x_P0 = 1), 3 (x = 1 on a fixed triangle P0,P1,P2),
       4 (x = 1 on a fixed frame P0..P3; valid when |S| > 3C-3, see memo)
Writes two files:
  out_base.base.opb : axioms only = 2 rows per line (s_L >= 1, -s_L >= -C) followed by the sb units.
                      This is the formula that VeriPB checks.
  out_base.solver.opb : the same rows, then the aggregated rows (k >= q+1, -k >= -Cq, stars
                      -q x_P - k >= -C(q+1)).  These extra rows are re-derived in the proof preamble
                      (wrap_proof.py), so the certificate is relative to the base formula only.
Validity of sb (meta-argument, see memo): a (1..C)-set with C <= q contains 3 non-collinear points and
PGL(3,q) is transitive on ordered non-collinear triples."""
import sys
from plane import plane

def rows(q, C, sb):
    F, pts, idx, norm, lines = plane(q)
    N = len(pts)
    base = []
    for L in lines:
        base.append(" ".join(f"+1 x{P+1}" for P in L) + " >= 1 ;")
        base.append(" ".join(f"-1 x{P+1}" for P in L) + f" >= {-C} ;")
    tri = []
    if sb >= 1:
        tri = [0]
        if sb >= 3:
            p1 = 1
            l01 = next(L for L in lines if 0 in L and p1 in L)
            p2 = next(P for P in range(N) if P not in l01)
            tri = [0, p1, p2]
        if sb == 4:   # frame: a 4th point on none of the three sides
            sides = [L for L in lines if sum(P in L for P in tri) == 2]
            assert len(sides) == 3
            tri.append(next(P for P in range(N) if all(P not in L for L in sides)))
        for P in tri:
            base.append(f"+1 x{P+1} >= 1 ;")
    agg = []
    allv = " ".join(f"+1 x{P+1}" for P in range(N))
    agg.append(f"{allv} >= {q+1} ;")
    agg.append(" ".join(f"-1 x{P+1}" for P in range(N)) + f" >= {-C*q} ;")
    for P in range(N):
        agg.append(f"-{q} x{P+1} " + " ".join(f"-1 x{R+1}" for R in range(N) if R != P).replace("-1 x", "-1 x") + f" >= {-C*(q+1)} ;")
    # fix: star row coefficient of x_P is -(q+1)+1 = -q, others -1 ; written explicitly above
    return N, lines, base, agg, tri

def write(fn, N, cons):
    with open(fn, "w") as f:
        f.write(f"* #variable= {N} #constraint= {len(cons)} #equal= 0 intsize= 8\n")
        f.write("\n".join(cons) + "\n")

if __name__ == "__main__":
    q, C, sb, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    N, lines, base, agg, tri = rows(q, C, sb)
    write(out + ".base.opb", N, base)
    write(out + ".solver.opb", N, base + agg)
    print(f"q={q} C={C} N={N} base rows {len(base)} agg rows {len(agg)} triangle {tri}")
