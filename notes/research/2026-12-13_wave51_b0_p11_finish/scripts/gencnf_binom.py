"""Independent second encoding of B0 (p prime, cap C), no auxiliary variables, no pysat.
usage: gencnf_binom.py p C out.cnf [x:y1,y2 ...]
Variables (different numbering from gencnf.py): affine point (x, y) -> 1 + y*p + x (row-major in y);
slope point (m) -> 1 + p*p + m.  Lines are generated in the form {(x, y): y = m x + b} directly from
integer arithmetic mod p (no field tables).
  at-most-k over a set V: one clause (not v1 or ... or not v_{k+1}) for every (k+1)-subset (binomial);
  at-least-1: one clause; at-least-2: OR(V) and, for every v in V, (not v) or OR(V - v).
Constraints: every non-vertical line (p affine points + its slope point): 1 <= load <= C;
every column x = c: exactly 2 points; ell_inf (the p slope points): 1 <= load <= C;
fixed columns as unit clauses."""
import itertools, sys


def build(p, C, fixed):
    pv = lambda x, y: 1 + y * p + x
    sv = lambda m: 1 + p * p + m
    cls = []

    def atmost(V, k):
        if k < len(V):
            for sub in itertools.combinations(V, k + 1):
                cls.append([-v for v in sub])

    def atleast2(V):
        cls.append(list(V))
        for v in V:
            cls.append([-v] + [w for w in V if w != v])

    for m in range(p):
        for b in range(p):
            V = [pv(x, (m * x + b) % p) for x in range(p)] + [sv(m)]
            cls.append(list(V))
            atmost(V, C)
    for x in range(p):
        V = [pv(x, y) for y in range(p)]
        atleast2(V)
        atmost(V, 2)
    L = [sv(m) for m in range(p)]
    cls.append(list(L))
    atmost(L, C)
    for x, ys in fixed:
        for y in range(p):
            cls.append([pv(x, y)] if y in ys else [-pv(x, y)])
    return p * p + p, cls


def text(p, C, fixed):
    nv, cls = build(p, C, fixed)
    return f"p cnf {nv} {len(cls)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cls)


def parse_fixed(args):
    return [(int(a.split(":")[0]), [int(t) for t in a.split(":")[1].split(",")]) for a in args]


if __name__ == "__main__":
    p, C, fn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    t = text(p, C, parse_fixed(sys.argv[4:]))
    open(fn, "w").write(t)
    print(fn, t.splitlines()[0])
