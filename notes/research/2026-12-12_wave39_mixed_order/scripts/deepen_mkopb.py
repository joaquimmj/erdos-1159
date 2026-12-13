"""OPB for the q = 13 (any q), C = 4 problem restricted to |S| = s, in two modes:
  base : W39-cuttingplanes 'aggsb' rows (lines 1..C, k >= q+1, k <= Cq, star rows, one point forced into S)
         + cardinality |S| = s
  pen  : base, but the forced point is replaced by the pencil symmetry breaking of deepen.md section 3:
         Q0 notin S; a line l0 through Q0 is a 4-secant containing two fixed points P0, P1 of S;
         at least q+1-nmax tangents through Q0 (nmax = (T+r+3)/3), encoded with indicators y_L:
         sum_{P in L} x_P + 3 y_L <= 4 (y_L = 1 => L tangent).
Validity of 'pen' at central sizes rests on Lemma 1(a) (some Q notin S has e_Q <= r+3) and on the transitivity of
PGL(3,q) on triples (Q0, l0 through Q0, ordered pair of points of l0 minus Q0)."""
import sys, plane
q, C, s, mode, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
P = plane.PG2(q); N = P.N
X = lambda i: f"x{i+1}"
cons = []
for L in P.lines:
    cons.append(" ".join(f"+1 {X(i)}" for i in L) + " >= 1 ;")
    cons.append(" ".join(f"-1 {X(i)}" for i in L) + f" >= {-C} ;")
allv = " ".join(f"+1 {X(i)}" for i in range(N))
cons.append(f"{allv} >= {q+1} ;"); cons.append(" ".join(f"-1 {X(i)}" for i in range(N)) + f" >= {-C*q} ;")
for i in range(N):
    cons.append(f"-{q} {X(i)} " + " ".join(f"-1 {X(j)}" for j in range(N)) + f" >= {-C*(q+1)} ;")
cons.append(f"{allv} >= {s} ;"); cons.append(" ".join(f"-1 {X(i)}" for i in range(N)) + f" >= {-s} ;")
nv = N
if mode == 'base':
    cons.append(f"+1 {X(0)} >= 1 ;")
elif mode == 'pen':
    T = s - q - 1; r = (-T) % 3; nmax = (T + r + 3)//3
    Q0 = 0; pencil = list(P.ptlines[Q0]); l0 = pencil[0]
    pts_l0 = [i for i in P.lines[l0] if i != Q0]; P0, P1 = pts_l0[0], pts_l0[1]
    cons.append(f"-1 {X(Q0)} >= 0 ;"); cons.append(f"+1 {X(P0)} >= 1 ;"); cons.append(f"+1 {X(P1)} >= 1 ;")
    cons.append(" ".join(f"+1 {X(i)}" for i in P.lines[l0]) + " >= 4 ;")
    ys = []
    for L in pencil[1:]:
        y = f"x{nv+1}"; nv += 1; ys.append(y)
        cons.append(" ".join(f"-1 {X(i)}" for i in P.lines[L]) + f" -3 {y} >= -4 ;")
    cons.append(" ".join(f"+1 {y}" for y in ys) + f" >= {q + 1 - nmax} ;")
    print(f"q={q} s={s} T={T} r={r} nmax={nmax} tangents through Q0 >= {q+1-nmax}", file=sys.stderr)
with open(out, "w") as f:
    f.write(f"* #variable= {nv} #constraint= {len(cons)}\n"); f.write("\n".join(cons) + "\n")
