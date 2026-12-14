"""Satisfiability of sub-families of groups (relaxations) and of the 'necessary' groups.
usage: python3 families.py q shape mode
  mode = fam : test fixed relaxations (drop all LB / drop all UB / drop pencil EL / drop pencil EU ...)
  mode = nec : list the groups g such that (all \\ {g}) is SAT (they lie in every MUS)"""
import sys
import json
import time
from inst import build
from mus import GroupSolver, necessary

q, shape, mode = int(sys.argv[1]), sys.argv[2], sys.argv[3]
P, G = build(q, shape, sb=True)
gs = GroupSolver(P.N, G)
lab = [g[0] for g in G]
allidx = list(range(len(G)))


def kind(l):
    return l.split(":")[0]


if mode == "fam":
    fams = {
        "all": lambda l: True,
        "noLB": lambda l: kind(l) != "LB",
        "noUB": lambda l: kind(l) != "UB",
        "noEL": lambda l: kind(l) != "EL",
        "noEU": lambda l: kind(l) != "EU",
        "noLB_noEL": lambda l: kind(l) not in ("LB", "EL"),
    }
    for name, f in fams.items():
        idx = [i for i in allidx if f(lab[i])]
        t = time.time()
        ok, core = gs.solve(idx)
        out = {"q": q, "shape": shape, "family": name, "groups": len(idx), "sat": ok,
               "sec": round(time.time() - t, 2)}
        if ok:
            out["model"] = gs.model(P.N)
        print(json.dumps(out), flush=True)
else:
    # mode nec: for every group g test all \\ {g}; for SAT cases re-check the model independently
    # (plain line loads) and record the load of g's line (the single violated constraint).
    only = sys.argv[4].split(",") if len(sys.argv) > 4 else None
    t = time.time()
    nec, wit = [], {}
    for i in allidx:
        if only and lab[i] not in only:
            continue
        ok, _ = gs.solve([j for j in allidx if j != i])
        if ok:
            S = set(v - 1 for v in gs.model(P.N))
            viol = [G[j][0] for j in allidx
                    if (G[j][2] == ">=" and sum(p in S for p in G[j][1]) < G[j][3])
                    or (G[j][2] == "<=" and sum(p in S for p in G[j][1]) > G[j][3])]
            assert viol and set(viol) <= {lab[i]}, viol
            nec.append(lab[i])
            wit[lab[i]] = {"S": sorted(S), "load": sum(p in S for p in G[i][1])}
    print(json.dumps({"q": q, "shape": shape, "necessary": nec, "n": len(nec), "of": len(G),
                      "sec": round(time.time() - t, 1), "witnesses": wit}), flush=True)
