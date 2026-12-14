"""CNF for the B0 / Ble2 shapes (W34-c1), cap C, with fixed columns (symmetry breaking / cubes).
usage: gencnf.py q C B0|Ble2 out.cnf [x:y1,y2 ...]
  x:y1,y2  fixes column x to exactly {y1, y2} (point (x, y1), (x, y2) in S, every other (x, y) not in S).
Variables: point (x, y) -> 1 + x*q + y; slope point (m) -> 1 + q*q + m.
Constraints:
  every non-vertical line y = m x + b (q affine points + slope point (m)): 1 <= load <= C;
  B0  : every column exactly 2 points; ell_inf (the q slope points) load in [1, C];
  Ble2: every column >= 2 points; ell_inf load in [2, C]; |S| <= 2q + 4  (equivalent to eps <= 2,
        since the q + 1 lines through R partition S: eps = |S| - 2q - 2).
Cardinality: pysat CardEnc, sequential counter for at-most, plain clauses for at-least-1, and
"x_i -> OR_{j != i} x_j" clauses for at-least-2.  Independent of the W34 / W43 encodings."""
import sys
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
sys.path.insert(0, __import__("os").path.dirname(__file__))
from gf import GF


def build(q, C, shape, fixed):
    F = GF(q)
    pv = lambda x, y: 1 + x * q + y
    sv = lambda m: 1 + q * q + m
    pool = IDPool(start_from=q * q + q + 1)
    cnf = CNF()

    def atmost(lits, k):
        if k >= len(lits):
            return
        e = CardEnc.atmost(lits=lits, bound=k, vpool=pool, encoding=EncType.seqcounter)
        cnf.extend(e.clauses)

    def atleast1(lits):
        cnf.append(list(lits))

    def atleast2(lits):
        cnf.append(list(lits))
        for i, l in enumerate(lits):
            cnf.append([-l] + [m for j, m in enumerate(lits) if j != i])

    for m in range(q):
        for b in range(q):
            lits = [pv(x, F.add[F.mul[m][x]][b]) for x in range(q)] + [sv(m)]
            atleast1(lits)
            atmost(lits, C)
    for x in range(q):
        col = [pv(x, y) for y in range(q)]
        atleast2(col)
        if shape == "B0":
            atmost(col, 2)
    linf = [sv(m) for m in range(q)]
    if shape == "B0":
        atleast1(linf)
    else:
        atleast2(linf)
    atmost(linf, C)
    if shape == "Ble2":
        atmost([pv(x, y) for x in range(q) for y in range(q)] + linf, 2 * q + 4)
    for x, ys in fixed:
        for y in range(q):
            cnf.append([pv(x, y)] if y in ys else [-pv(x, y)])
    return cnf


def parse_fixed(args):
    out = []
    for a in args:
        x, ys = a.split(":")
        out.append((int(x), [int(t) for t in ys.split(",")]))
    return out


if __name__ == "__main__":
    q, C, shape, fn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    cnf = build(q, C, shape, parse_fixed(sys.argv[5:]))
    cnf.to_file(fn)
    print(fn, cnf.nv, len(cnf.clauses))
