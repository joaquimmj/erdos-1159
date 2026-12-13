"""Constraint groups for the pencil-uniform shapes U2, U3, B0 of a (1..C)-set in PG(2,q).

O = (0:1:0).  Pencil lines: the verticals x = c and l_inf.
Shapes (C = 4 by default):
  U3 : O in S, every pencil line has load exactly 3            (W38)
  U2 : O not in S, every pencil line has load exactly 2         (W43)
  B0 : O not in S, every vertical has load exactly 2, l_inf free (W34-c1)
Every other line: 1 <= load <= C.

A *group* is one pseudo-Boolean row  sum_{P in pts} x_P  (>= | <=)  k  with a label:
  LB:j   line j, load >= 1             UB:j   line j, load <= C
  EL:j   pencil line j, load >= k      EU:j   pencil line j, load <= k
  O      the unit x_O = sigma (written as >= 1 or <= 0)
  SB:i   symmetry-breaking units (0,0),(0,1),(1,0) in S  (scheme A of W38 / W43)
"""
import itertools
from plane import Plane


def build(q, shape, C=4, sb=False, P=None):
    P = P or Plane(q)
    F = P.F
    O = P.point((0, 1, 0))
    linf = P.line_of((0, 0, 1))
    pencil = set(P.through[O])
    sigma = 1 if shape == "U3" else 0
    k = {"U3": 3, "U2": 2, "B0": 2}[shape]
    groups = []          # (label, pts, sense, rhs) ; sense '>=' or '<='
    for j, on in enumerate(P.L):
        if j in pencil and not (shape == "B0" and j == linf):
            groups.append((f"EL:{j}", on, ">=", k))
            groups.append((f"EU:{j}", on, "<=", k))
        else:
            groups.append((f"LB:{j}", on, ">=", 1))
            groups.append((f"UB:{j}", on, "<=", C))
    groups.append(("O", [O], ">=" if sigma else "<=", sigma))
    if sb:
        for i, v in enumerate([(0, 0, 1), (0, 1, 1), (1, 0, 1)]):
            groups.append((f"SB:{i}", [P.point(v)], ">=", 1))
    return P, groups


def clauses_of(group, nextvar):
    """CNF clauses (lists of DIMACS literals, vars = point+1) of one group.
    Binomial encoding when small, sequential counter otherwise.  Returns (clauses, nextvar)."""
    lab, pts, sense, rhs = group
    lits = [p + 1 for p in pts]
    n = len(lits)
    if sense == ">=":
        if rhs <= 0:
            return [], nextvar
        if rhs > n:
            return [[]], nextvar
        # at least rhs true: every (n-rhs+1)-subset contains a true literal
        m = n - rhs + 1
        if _binom(n, m) <= 4000:
            return [list(c) for c in itertools.combinations(lits, m)], nextvar
        return _seq_atmost([-l for l in lits], n - rhs, nextvar)
    else:
        if rhs >= n:
            return [], nextvar
        if rhs < 0:
            return [[]], nextvar
        if _binom(n, rhs + 1) <= 4000:
            return [[-l for l in c] for c in itertools.combinations(lits, rhs + 1)], nextvar
        return _seq_atmost(lits, rhs, nextvar)


def _binom(n, k):
    from math import comb
    return comb(n, k)


def _seq_atmost(lits, k, top):
    """Sinz sequential counter: at most k of lits.  Aux vars top+1..."""
    n = len(lits)
    cls = []
    if k == 0:
        return [[-l] for l in lits], top
    s = [[0] * (k + 1) for _ in range(n)]
    for i in range(n):
        for j in range(1, k + 1):
            top += 1
            s[i][j] = top
    cls.append([-lits[0], s[0][1]])
    for j in range(2, k + 1):
        cls.append([-s[0][j]])
    for i in range(1, n):
        cls.append([-lits[i], s[i][1]])
        cls.append([-s[i - 1][1], s[i][1]])
        for j in range(2, k + 1):
            cls.append([-lits[i], -s[i - 1][j - 1], s[i][j]])
            cls.append([-s[i - 1][j], s[i][j]])
        cls.append([-lits[i], -s[i - 1][k]])
    return cls, top


def to_opb(N, groups, fn):
    rows = []
    for lab, pts, sense, rhs in groups:
        if sense == ">=":
            rows.append(" ".join(f"+1 x{p+1}" for p in pts) + f" >= {rhs} ;")
        else:
            rows.append(" ".join(f"-1 x{p+1}" for p in pts) + f" >= {-rhs} ;")
    with open(fn, "w") as f:
        f.write(f"* #variable= {N} #constraint= {len(rows)} #equal= 0 intsize= 8\n")
        f.write("\n".join(rows) + "\n")


def to_cnf(N, groups, fn):
    top = N
    cls = []
    for g in groups:
        c, top = clauses_of(g, top)
        cls += c
    with open(fn, "w") as f:
        f.write(f"p cnf {top} {len(cls)}\n")
        for c in cls:
            f.write(" ".join(map(str, c)) + " 0\n")
    return top, len(cls)


if __name__ == "__main__":
    import sys
    q, shape, sb, out = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
    P, G = build(q, shape, sb=bool(sb))
    to_opb(P.N, G, out + ".opb")
    print(to_cnf(P.N, G, out + ".cnf"))
