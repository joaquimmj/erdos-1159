#!/usr/bin/env python3
"""summarise.py — tables from out/results.jsonl -> out/summary.md"""
import json, collections, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = [json.loads(l) for l in open("out/results.jsonl")]
by = collections.defaultdict(dict)
for d in R: by[d["set"]][d["test"]] = d
def short(s): return os.path.basename(s).replace(".txt", "")
out = []
def ctrl_of(d):
    for s, t in by.items():
        x = next(iter(t.values()))
        if x["cat"] == "ctrl_unif" and x["q"] == d["q"] and x["n"] == d["n"]: return t
    return {}
# ---- sigma
out.append("## sigma: approximate automorphisms (all of PGL(3,q))\n")
out.append("| set | cat | q | n | cap | |Stab_PGL| | max ov(g!=1, non-aut) found / n | list complete above | ctrl max ov/n | eta lower bound, |H|>=3 |")
out.append("|---|---|---|---|---|---|---|---|---|---|")
rows = []
for s, t in by.items():
    if "sigma" not in t: continue
    d = t["sigma"]
    if d["cat"] == "ctrl_unif": continue
    h = d["hist"].split()[1:]
    nonaut = [int(x.split(":")[0]) for x in h if int(x.split(":")[0]) < d["n"]]
    mx = max(nonaut) if nonaut else 0
    c = ctrl_of(d).get("sigma")
    cm = None
    if c:
        hc = [int(x.split(":")[0]) for x in c["hist"].split()[1:]]
        cm = max(hc) / c["n"] if hc else 0
    stab = d["n_auto_nonid"] + 1
    cert = d["certified_gt"] / d["n"]
    # if Stab trivial: every g != 1 has ov <= max(found non-aut, certified level)
    bound_frac = max(mx / d["n"], cert) if stab == 1 else None
    eta = (1 - 1 / 3) * (1 - bound_frac) if bound_frac is not None else None
    rows.append((d["q"], d["cat"], d["n"], "| %s | %s | %d | %d | %d | %d | %.3f | %.3f | %s | %s |" % (
        short(s), d["cat"], d["q"], d["n"], d["maxload"], stab, mx / d["n"], cert,
        "%.3f" % cm if cm is not None else "-", "%.3f" % eta if eta is not None else "0 (symmetric)")))
for r in sorted(rows): out.append(r[3])
# ---- pencil
out.append("\n## pencil periodicity defect (necessary condition for torus almost-invariance, period P <= 2C)\n")
out.append("| set | cat | q | n | cap | P* (argmin) | D*/n | mean dist/n at P* | ctrl D*/n | eta >= C/(C+1)^2 D*/n |")
out.append("|---|---|---|---|---|---|---|---|---|---|")
rows = []
for s, t in by.items():
    if "pencil" not in t: continue
    d = t["pencil"]
    if d["cat"] == "ctrl_unif": continue
    rr = [r for r in d["rows"] if r["P"] < d["q"] - 1]
    if not rr: continue
    m = min(rr, key=lambda r: (r["Dfrac"], r["P"]))
    c = ctrl_of(d).get("pencil")
    cm = min(r["Dfrac"] for r in c["rows"] if r["P"] <= d["Pmax"] and r["P"] < d["q"] - 1) if c else None
    C = d["maxload"]
    rows.append((d["q"], d["cat"], "| %s | %s | %d | %d | %d | %d | %.3f | %.3f | %s | %.4f |" % (
        short(s), d["cat"], d["q"], d["n"], C, m["P"], m["Dfrac"], m["meanfrac"], "%.3f" % cm if cm is not None else "-",
        C / (C + 1) ** 2 * m["Dfrac"])))
for r in sorted(rows): out.append(r[2])
# ---- conic
out.append("\n## richest nondegenerate conic (exhaustive over all conics)\n")
out.append("| set | cat | q | n | cap | best conic | ctrl best | n(q+1)/N |")
out.append("|---|---|---|---|---|---|---|---|")
rows = []
for s, t in by.items():
    if "conic" not in t: continue
    d = t["conic"]
    if d["cat"] == "ctrl_unif": continue
    c = ctrl_of(d).get("conic")
    q = d["q"]; Np = q * q + q + 1
    rows.append((q, d["cat"], "| %s | %s | %d | %d | %d | %d | %s | %.1f |" % (short(s), d["cat"], q, d["n"], d["maxload"],
        d["best_nondeg"], c["best_nondeg"] if c else "-", d["n"] * (q + 1) / Np)))
for r in sorted(rows): out.append(r[2])
# ---- subplane
out.append("\n## richest subfield subplane (q = 9, 16, 25, 27)\n")
out.append("| set | cat | q | n | q0 | best |pi ∩ S| (of q0^2+q0+1) | ctrl best |")
out.append("|---|---|---|---|---|---|---|")
rows = []
for s, t in by.items():
    if "subplane" not in t: continue
    d = t["subplane"]
    if d["cat"] == "ctrl_unif": continue
    c = ctrl_of(d).get("subplane")
    for i, r in enumerate(d["rows"]):
        rows.append((d["q"], "| %s | %s | %d | %d | %d | %d | %s |" % (short(s), d["cat"], d["q"], d["n"], r["q0"], r["best"],
            c["rows"][i]["best"] if c else "-")))
for r in sorted(rows): out.append(r[1])
open("out/summary.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
