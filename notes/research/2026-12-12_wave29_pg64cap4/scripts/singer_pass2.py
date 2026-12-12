"""Pass 2 on the Singer-normaliser models left UNKNOWN in pass 1: same model plus the two
moment identities as redundant constraints (sum_L y_L = 65 s, sum_L y_L(y_L-1) = s(s-1)),
with s one-hot over the window 111..150.  usage: singer_pass2.py IN.jsonl OUT.jsonl TL_SMALL TL_BIG"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from singer64 import D, N
from singer_models import orbits
from ortools.sat.python import cp_model

IN, OUT, TLS, TLB = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])


def solve(orb, k, tl):
    size = [0] * k
    for x in range(N):
        size[orb[x]] += 1
    seen = set(); rows = []
    for j in range(N):
        if orb[j] in seen:
            continue
        seen.add(orb[j])
        row = {}
        for d in D:
            o = orb[(d + j) % N]
            row[o] = row.get(o, 0) + 1
        rows.append((size[orb[j]], row))
    m = cp_model.CpModel()
    x = [m.NewBoolVar("x%d" % i) for i in range(k)]
    sv = list(range(111, 151))
    z = {s: m.NewBoolVar("z%d" % s) for s in sv}
    m.AddExactlyOne(z.values())
    tot = sum(size[i] * x[i] for i in range(k))
    m.Add(tot == sum(s * z[s] for s in sv))
    m1 = []; m2 = []
    for (w, row) in rows:
        b = [m.NewBoolVar("") for v in range(4)]
        m.AddExactlyOne(b)
        e = sum(c * x[o] for o, c in row.items())
        m.Add(e == sum((v + 1) * b[v] for v in range(4)))
        m1.append(sum(w * (v + 1) * b[v] for v in range(4)))
        m2.append(sum(w * (v + 1) * v * b[v] for v in range(4)))
    m.Add(sum(m1) == sum(65 * s * z[s] for s in sv))
    m.Add(sum(m2) == sum(s * (s - 1) * z[s] for s in sv))
    sol = cp_model.CpSolver()
    sol.parameters.num_workers = 1
    sol.parameters.max_time_in_seconds = tl
    st = sol.Solve(m)
    S = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        keep = {i for i in range(k) if sol.Value(x[i])}
        S = [p for p in range(N) if orb[p] in keep]
    return sol.StatusName(st), S, sol.WallTime()


with open(OUT, "w") as fo:
    for l in open(IN):
        r = json.loads(l)
        if r["status"] != "UNKNOWN":
            continue
        mu = r["mu"]
        gens = [(1, r["m"])] + ([(mu, r["a"])] if mu != 1 else [])
        orb, k = orbits(gens)
        tl = TLS if k <= 300 else TLB
        st, S, wt = solve(orb, k, tl)
        out = {"m": r["m"], "t": r["t"], "mu": mu, "a": r["a"], "orbits": k, "status": st, "time": round(wt, 1)}
        if S: out["S"] = S
        fo.write(json.dumps(out) + "\n"); fo.flush()
        print({a: b for a, b in out.items() if a != "S"}, flush=True)
