"""(1..C)-sets of PG(2,q) by CP-SAT with random objectives (1 worker).  Used for q = 9, 27 (char 3)
and small primes as a same-size control.  usage: python3 gen_sets.py q C nsets tl seed [sizes, comma separated: |S| fixed, cycled]"""
import sys, os, json, random
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from pg2 import GF, all_points, dot, norm, line_loads
q, C, nsets, tl, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
p = {9: 3, 27: 3, 8: 2, 16: 2, 25: 5}.get(q, q); r = {9: 2, 27: 3, 8: 3, 16: 4, 25: 2}.get(q, 1)
F = GF(p, r); pts = all_points(F)
if r == 1:
    import numpy as np
    A = np.array(pts); inc = ((A @ A.T) % p == 0)
    lines = [list(np.nonzero(inc[i])[0]) for i in range(len(pts))]
else:
    lines = [[j for j, v in enumerate(pts) if dot(F, l, v) == 0] for l in pts]
sizes = [int(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
random.seed(seed); out = []
for t in range(nsets):
    m = cp_model.CpModel(); x = [m.NewBoolVar("") for _ in pts]
    for L in lines:
        s = sum(x[j] for j in L); m.Add(s >= 1); m.Add(s <= C)
    if sizes:
        m.Add(sum(x) == sizes[t % len(sizes)])
    m.Minimize(sum(random.randint(1, 6) * v for v in x))
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = tl
    sv.parameters.random_seed = seed * 100 + t
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        P = [pts[j] for j in range(len(pts)) if sv.Value(x[j])]
        ll = line_loads(F, P); assert ll.min() >= 1 and ll.max() <= C
        out.append(P); print(q, C, len(P), sv.StatusName(st), flush=True)
    else:
        print(q, C, "none", sv.StatusName(st), flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", f"sets_q{q}_C{C}_s{seed}.json"), "w"))
