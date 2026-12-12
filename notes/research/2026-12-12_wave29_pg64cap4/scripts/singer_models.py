"""Cap-4 blocking sets of PG(2,64) invariant under subgroups of the Singer normaliser
N = Z_4161 x| <2> (order 4161*18), i.e. groups <x -> x+m, x -> mu*x + a>, mu = 2^t.

For every subgroup K (translation part mZ, multiplier 2^t, t | 18, lift a mod gcd(mu-1, m))
build the orbit model:  variables x_O (point orbits),  for every line-orbit rep j:
     1 <= sum_O |O cap (D+j)| x_O <= 4,      111 <= sum_O |O| x_O <= 150 (moment window).
Solve with CP-SAT (1 worker).  Output one JSON line per model.
usage: singer_models.py MAXORB TIMELIMIT OUTFILE
"""
import json, math, sys, time, hashlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from singer64 import D, N
from ortools.sat.python import cp_model

SMIN, SMAX, CAP = 111, 150, 4


def orbits(gens):
    par = list(range(N))

    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for (mu, a) in gens:
        for x in range(N):
            y = (mu * x + a) % N
            rx, ry = f(x), f(y)
            if rx != ry:
                par[rx] = ry
    lab = {}
    orb = [0] * N
    for x in range(N):
        r = f(x)
        if r not in lab:
            lab[r] = len(lab)
        orb[x] = lab[r]
    return orb, len(lab)


def solve(orb, k, tl):
    size = [0] * k
    for x in range(N):
        size[orb[x]] += 1
    # line orbits use the same maps on j (D+j -> D + mu*j + a), so the orbit labels coincide
    seen = set(); rows = []
    for j in range(N):
        if orb[j] in seen:
            continue
        seen.add(orb[j])
        row = {}
        for d in D:
            o = orb[(d + j) % N]
            row[o] = row.get(o, 0) + 1
        rows.append(row)
    # quick infeasibility: an orbit occurring >4 times on some line is forced to 0
    m = cp_model.CpModel()
    x = [m.NewBoolVar("x%d" % i) for i in range(k)]
    for row in rows:
        e = sum(c * x[o] for o, c in row.items())
        m.Add(e >= 1); m.Add(e <= CAP)
    tot = sum(size[i] * x[i] for i in range(k))
    m.Add(tot >= SMIN); m.Add(tot <= SMAX)
    s = cp_model.CpSolver()
    s.parameters.num_workers = 1
    s.parameters.max_time_in_seconds = tl
    st = s.Solve(m)
    name = s.StatusName(st)
    sol = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [i for i in range(k) if s.Value(x[i])]
    return name, sol, len(rows), s.WallTime()


def main():
    global MAXORB, TL, OUT
    MAXORB = int(sys.argv[1]); TL = float(sys.argv[2]); OUT = sys.argv[3]
    models = []
    for m_ in [d for d in range(1, N + 1) if N % d == 0]:
        for t in (1, 2, 3, 6, 9, 18):
            mu = pow(2, t, N)
            g = math.gcd(mu - 1, m_) if mu != 1 else 1
            for a in range(g):
                models.append((m_, t, a))
    seenpart = set()
    with open(OUT, "w") as fo:
        for (m_, t, a) in models:
            mu = pow(2, t, N)
            gens = [(1, m_)] + ([(mu, a)] if mu != 1 else [])
            orb, k = orbits(gens)
            h = hashlib.sha1(bytes(str(orb), "ascii")).hexdigest()
            rec = {"m": m_, "t": t, "mu": mu, "a": a, "orbits": k}
            if h in seenpart:
                rec["status"] = "DUPLICATE_PARTITION"
            elif k > MAXORB:
                rec["status"] = "SKIPPED_TOO_MANY_ORBITS"
            else:
                seenpart.add(h)
                st, sol, nl, wt = solve(orb, k, TL)
                rec.update({"status": st, "line_orbits": nl, "time": round(wt, 2)})
                if sol is not None:
                    S = sorted(x for x in range(N) if orb[x] in set(sol))
                    rec["S"] = S
            fo.write(json.dumps(rec) + "\n"); fo.flush()
            print({k_: v for k_, v in rec.items() if k_ != "S"}, flush=True)


if __name__ == "__main__":
    main()
