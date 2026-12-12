"""Min-conflicts local search on the coset-union family (same variables as sat_coset.py).

cost = sum_l max(0, 1 - load) + max(0, load - K); move = flip the variable whose flip lowers cost
most among variables touching a random violated line (noise 10%, tabu 10 steps).
Usage: python3 ls_coset.py q m K mode seconds [seed]
"""
import sys
import json
import random
import time
import collections
from sat_coset import build


def run(q, m, K, mode, secs, seed=1):
    t0 = time.time()
    F, pl, pen, kind, var_of, groups, vinfo, dsz = build(q, m, mode, seed)
    rng = random.Random(seed)
    nl = len(pl.line_pts)
    lines_of = [collections.Counter() for _ in groups]
    for li, L in enumerate(pl.line_pts):
        for i in L:
            v = var_of.get(int(i))
            if v is not None:
                lines_of[v][li] += 1
    lines_of = [list(c.items()) for c in lines_of]
    nv = len(groups)
    # start: random with density giving mean load ~ 2
    dens = min(1.0, 2.0 * nl / sum(len(g) for g in groups) / (q + 1) * 1.0)
    x = [rng.random() < dens for _ in range(nv)]
    load = [0] * nl
    for v in range(nv):
        if x[v]:
            for li, c in lines_of[v]:
                load[li] += c

    def pen_(l):
        return (1 - l) if l < 1 else (l - K if l > K else 0)

    cost = sum(pen_(l) for l in load)
    viol = set(li for li in range(nl) if pen_(load[li]))
    # line -> vars
    vars_of = [[] for _ in range(nl)]
    for v in range(nv):
        for li, c in lines_of[v]:
            vars_of[li].append(v)
    tabu = [0] * nv
    step = 0
    best = cost
    while cost and time.time() - t0 < secs:
        step += 1
        li = rng.choice(tuple(viol)) if len(viol) < 50 or step % 7 == 0 else next(iter(viol))
        cand = vars_of[li]
        if rng.random() < 0.1:
            v = rng.choice(cand)
        else:
            bd, v = None, None
            for u in cand:
                if tabu[u] > step:
                    continue
                s = -1 if x[u] else 1
                d = 0
                for lj, c in lines_of[u]:
                    d += pen_(load[lj] + s * c) - pen_(load[lj])
                if bd is None or d < bd or (d == bd and rng.random() < 0.5):
                    bd, v = d, u
            if v is None:
                v = rng.choice(cand)
        s = -1 if x[v] else 1
        x[v] = not x[v]
        tabu[v] = step + 10
        for lj, c in lines_of[v]:
            old = pen_(load[lj])
            load[lj] += s * c
            new = pen_(load[lj])
            cost += new - old
            if new and not old:
                viol.add(lj)
            elif old and not new:
                viol.discard(lj)
        best = min(best, cost)
    res = {"q": q, "m": m, "K": K, "mode": mode, "seed": seed, "nvars": nv, "solver": "ls",
           "status": "FEASIBLE" if cost == 0 else "NOT_FOUND", "best_cost": best,
           "steps": step, "time": round(time.time() - t0, 1)}
    if cost == 0:
        S = set()
        for v in range(nv):
            if x[v]:
                S.update(groups[v])
        loads = collections.Counter(sum(1 for i in L if int(i) in S) for L in pl.line_pts)
        assert min(loads) >= 1 and max(loads) <= K
        res["size"] = len(S)
        res["loads"] = dict(sorted(loads.items()))
        res["active_members"] = len(set(int(pen.t[i]) for i in S if pen.t[i] >= 0))
    return res


if __name__ == "__main__":
    a = sys.argv[1:]
    print(json.dumps(run(int(a[0]), int(a[1]), int(a[2]), a[3], float(a[4]),
                         int(a[5]) if len(a) > 5 else 1)), flush=True)
