"""OPB: (1..4)-set of size s in PG(2,q) in the branch k >= 1 of Lemma 2, i.e. EVERY Q notin S has e_Q >= r+3,
equivalently at most q+1-nmin tangents through Q, nmin = (T+r+3)/3.  z_L >= [L tangent]: sum_{P in L} x_P + z_L >= 2.
For each Q: sum_{L ni Q} z_L <= q+1-nmin + (q+1) x_Q.  One point forced into S (point transitivity)."""
import sys, plane
q, s, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
C = 4; P = plane.PG2(q); N = P.N
X = lambda i: f"x{i+1}"; Z = lambda j: f"x{N+j+1}"
T = s - q - 1; r = (-T) % 3; nmin = (T + r + 3)//3
cons = []
for j, L in enumerate(P.lines):
    cons.append(" ".join(f"+1 {X(i)}" for i in L) + " >= 1 ;")
    cons.append(" ".join(f"-1 {X(i)}" for i in L) + f" >= {-C} ;")
    cons.append(" ".join(f"+1 {X(i)}" for i in L) + f" +1 {Z(j)} >= 2 ;")
cons.append(" ".join(f"+1 {X(i)}" for i in range(N)) + f" >= {s} ;")
cons.append(" ".join(f"-1 {X(i)}" for i in range(N)) + f" >= {-s} ;")
for Q in range(N):
    cons.append(" ".join(f"-1 {Z(j)}" for j in P.ptlines[Q]) + f" +{q+1} {X(Q)} >= {-(q+1-nmin)} ;")
cons.append(f"+1 {X(0)} >= 1 ;")
print(f"q={q} s={s} u={s-2*q} T={T} r={r} nmin={nmin}", file=sys.stderr)
with open(out, "w") as f:
    f.write(f"* #variable= {2*N} #constraint= {len(cons)}\n"); f.write("\n".join(cons) + "\n")
