"""c(PH(2,R)) for the two level-2 rings with residue field F_p:  R = Z/p^2 and R = F_p[eps].
Builds the projective Hjelmslev plane, checks its parameters, and decides by CP-SAT
(1 worker) whether a set T meeting every line in 1..C points exists.
Also checks Lemma 1 (no section of a PG-set over a (1..C)-set can be (1..C) in PH for C < q)
indirectly: it reports, for the found T, the fibre sizes |T n N_s|.
usage: python3 ph.py p C timelimit"""
import sys, itertools, time
from ortools.sat.python import cp_model


def ring(p, kind):
    m = p * p
    if kind == "Z":
        mul = lambda a, b: (a * b) % m
        add = lambda a, b: (a + b) % m
    else:  # a + b eps encoded as a + p*b
        def mul(x, y):
            a, b = x % p, x // p
            c, d = y % p, y // p
            return (a * c) % p + p * ((a * d + b * c) % p)
        def add(x, y):
            return (x % p + y % p) % p + p * ((x // p + y // p) % p)
    unit = lambda x: x % p != 0
    return m, add, mul, unit


def points(p, kind):
    m, add, mul, unit = ring(p, kind)
    nonunits = [x for x in range(m) if not unit(x)]
    pts = []
    for x0 in range(m):
        for x1 in range(m):
            pts.append((x0, x1, 1))
    for x0 in range(m):
        for x2 in nonunits:
            pts.append((x0, 1, x2))
    for x1 in nonunits:
        for x2 in nonunits:
            pts.append((1, x1, x2))
    return pts


def build(p, kind):
    m, add, mul, unit = ring(p, kind)
    P = points(p, kind)
    inc = []
    for L in P:
        on = [i for i, X in enumerate(P) if add(add(mul(L[0], X[0]), mul(L[1], X[1])), mul(L[2], X[2])) == 0]
        inc.append(on)
    return P, inc


if __name__ == "__main__":
    p, C, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    for kind in ("Z", "eps"):
        t = time.time()
        P, inc = build(p, kind)
        sizes = set(len(x) for x in inc)
        deg = [0] * len(P)
        for x in inc:
            for i in x:
                deg[i] += 1
        assert sizes == {p * (p + 1)} and set(deg) == {p * (p + 1)}, (sizes, set(deg))
        md = cp_model.CpModel()
        v = [md.NewBoolVar("x%d" % i) for i in range(len(P))]
        for x in inc:
            s = sum(v[i] for i in x)
            md.Add(s >= 1)
            md.Add(s <= C)
        md.Minimize(sum(v))
        sol = cp_model.CpSolver()
        sol.parameters.num_workers = 1
        sol.parameters.max_time_in_seconds = tl
        st = sol.Solve(md)
        res = sol.StatusName(st)
        extra = ""
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            T = [i for i in range(len(P)) if sol.Value(v[i])]
            # fibres over PG(2,p)
            red = {}
            for i in T:
                X = tuple(c % p for c in P[i])
                # normalise in F_p
                j = max(k for k in range(3) if X[k])
                inv = pow(X[j], -1, p)
                X = tuple(c * inv % p for c in X)
                red[X] = red.get(X, 0) + 1
            loads = [sum(1 for i in x if sol.Value(v[i])) for x in inc]
            extra = "|T|=%d (bound %.0f) |pi(T)|=%d fibre sizes %s loads %s" % (
                len(T), sol.BestObjectiveBound(), len(red), sorted(set(red.values())), sorted(set(loads)))
        print("PH(2,%s) p=%d: %d points; C=%d: %s %s  t=%.1fs" % (
            "Z/p^2" if kind == "Z" else "F_p[eps]", p, len(P), C, res, extra, time.time() - t), flush=True)
