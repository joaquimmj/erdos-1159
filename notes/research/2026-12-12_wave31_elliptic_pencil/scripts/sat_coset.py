"""Coset-union family on a pencil of cubics, solved with CP-SAT (1 worker).

For every smooth member E_t choose a cyclic subgroup H_t of order d_t (largest divisor <= m found);
the variables are the cosets of H_t (base points removed from cosets and given their own variable).
Points on singular members: mode 'free' (one variable per point) or 'off' (forced out of S).
Constraint per line l: 1 <= sum_v |l cap v| x_v <= K.

Usage: python3 sat_coset.py q m K mode timelimit [seed] [--write out.txt]
Prints one JSON line: status, |S|, number of active members, load histogram, per-member sizes.
"""
import sys
import json
import random
import time
import collections
from ortools.sat.python import cp_model
from pencil import Field, Plane, Pencil, Group, hesse_pair, random_cubic


def build(q, m, mode, seed):
    F = Field(q)
    pl = Plane(F)
    rng = random.Random(seed)
    if F.p != 3:
        Fc, Gc = hesse_pair(F)
        pen = Pencil(pl, Fc, Gc)
        kind = "hesse"
    else:
        while True:
            Fc, Gc = random_cubic(F, rng), random_cubic(F, rng)
            pen = Pencil(pl, Fc, Gc)
            if sum(pen.smooth.values()) >= q - 3:
                break
        kind = "random"
    base = set(int(b) for b in pen.base)
    var_of = {}
    groups = []  # list of point lists per variable
    vinfo = []   # (t, kind)
    dsz = {}
    for tt in range(q + 1):
        pts = [int(i) for i in pen.members[tt]]
        if pen.smooth[tt]:
            G = Group(pl, pen.member_cubic(tt), pts + sorted(base))
            d, h = G.cyclic_subgroup(m, rng)
            dsz[tt] = d
            for cs in G.cosets(h):
                cs2 = [x for x in cs if x not in base]
                if cs2:
                    for x in cs2:
                        var_of[x] = len(groups)
                    groups.append(cs2)
                    vinfo.append((tt, "coset"))
        elif mode == "free":
            for x in pts:
                var_of[x] = len(groups)
                groups.append([x])
                vinfo.append((tt, "singpt"))
    for b in sorted(base):
        var_of[b] = len(groups)
        groups.append([b])
        vinfo.append((-1, "base"))
    return F, pl, pen, kind, var_of, groups, vinfo, dsz


def solve(q, m, K, mode, tl, seed=1, write=None):
    t0 = time.time()
    F, pl, pen, kind, var_of, groups, vinfo, dsz = build(q, m, mode, seed)
    model = cp_model.CpModel()
    x = [model.NewBoolVar("x%d" % i) for i in range(len(groups))]
    trivially_unsat = False
    for L in pl.line_pts:
        cnt = collections.Counter(var_of[int(i)] for i in L if int(i) in var_of)
        if not cnt:
            trivially_unsat = True
            break
        model.AddLinearConstraint(sum(c * x[v] for v, c in cnt.items()), 1, K)
    res = {"q": q, "pencil": kind, "m": m, "K": K, "mode": mode, "seed": seed,
           "nvars": len(groups), "dhist": dict(collections.Counter(dsz.values()))}
    if trivially_unsat:
        res["status"] = "TRIVIAL_UNSAT"
        return res
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.max_time_in_seconds = tl
    solver.parameters.random_seed = seed
    st = solver.Solve(model)
    res["status"] = solver.StatusName(st)
    res["time"] = round(time.time() - t0, 1)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = set()
        for i, g in enumerate(groups):
            if solver.Value(x[i]):
                S.update(g)
        loads = collections.Counter()
        for L in pl.line_pts:
            loads[sum(1 for i in L if int(i) in S)] += 1
        assert min(loads) >= 1 and max(loads) <= K
        per_t = collections.Counter(int(pen.t[i]) for i in S)
        res["size"] = len(S)
        res["loads"] = dict(sorted(loads.items()))
        res["active_members"] = len([t for t in per_t if t >= 0])
        res["points_on_singular_or_base"] = sum(c for t, c in per_t.items() if t == -1 or not pen.smooth[t])
        res["max_per_member"] = max(c for t, c in per_t.items() if t >= 0)
        if write:
            with open(write, "w") as f:
                for i in sorted(S):
                    f.write("%d %d %d\n" % pl.pts[i])
    return res


if __name__ == "__main__":
    a = sys.argv[1:]
    w = None
    if "--write" in a:
        k = a.index("--write")
        w = a[k + 1]
        a = a[:k] + a[k + 2:]
    q, m, K, mode, tl = int(a[0]), int(a[1]), int(a[2]), a[3], float(a[4])
    seed = int(a[5]) if len(a) > 5 else 1
    print(json.dumps(solve(q, m, K, mode, tl, seed, w)), flush=True)
