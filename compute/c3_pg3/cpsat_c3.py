"""CP-SAT search for S in PG(n,p) meeting every line in 1..C points.
Usage: python3 cpsat_c3.py n p C seconds [workers]  -> prints SAT witness / UNSAT / UNKNOWN."""
import sys, itertools
from ortools.sat.python import cp_model

def points(n, p):
    pts = []
    for v in itertools.product(range(p), repeat=n + 1):
        if any(v):
            f = next(x for x in v if x)
            inv = pow(f, p - 2, p)
            w = tuple(x * inv % p for x in v)
            if w == v:
                pts.append(v)
    return pts

def lines(n, p, pts):
    idx = {v: i for i, v in enumerate(pts)}
    seen, L = set(), []
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            ln = set()
            for s, t in [(1, 0)] + [(x, 1) for x in range(p)]:
                v = tuple((s * x + t * y) % p for x, y in zip(a, b))
                f = next(x for x in v if x); inv = pow(f, p - 2, p)
                ln.add(idx[tuple(x * inv % p for x in v)])
            k = frozenset(ln)
            if k not in seen:
                seen.add(k); L.append(sorted(k))
    return L

def main():
    n, p, C, sec = map(int, sys.argv[1:5]); W = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    pts = points(n, p); L = lines(n, p, pts)
    m = cp_model.CpModel(); x = [m.NewBoolVar(f"x{i}") for i in range(len(pts))]
    for ln in L:
        s = sum(x[i] for i in ln); m.Add(s >= 1); m.Add(s <= C)
    m.Add(x[0] == 1)  # transitivity of PGL on points (set nonempty)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = sec; sv.parameters.num_workers = W
    r = sv.Solve(m)
    print(f"PG({n},{p}) C={C} points={len(pts)} lines={len(L)} status={sv.StatusName(r)} time={sv.WallTime():.0f}s")
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [pts[i] for i in range(len(pts)) if sv.Value(x[i])]
        loads = [sum(sv.Value(x[i]) for i in ln) for ln in L]
        print(f"size={len(S)} loads min={min(loads)} max={max(loads)}")
        print("WITNESS " + ";".join(",".join(map(str, v)) for v in S))

main()
