"""Builds the result table (markdown) from out/*.jsonl."""
import json, os
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out")
rows = []
for f in ("char3", "sq", "primes", "controls"):
    p = os.path.join(d, f + ".jsonl")
    if os.path.exists(p):
        rows += [json.loads(l) for l in open(p)]
v1x = {}
for f in ("v1extra_controls", "v1extra_primes"):
    p = os.path.join(d, f + ".jsonl")
    if os.path.exists(p):
        for l in open(p):
            r = json.loads(l)
            v1x[(r["q"], r["family"], r["name"])] = r["V1_D"]
print("| q | family | set | C | \\|S\\| | D_hom | D_hom/q | gen. | D_sep | D_cnt | V1 | V2 | V3 | 1-mod-p |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    fr = "%s..%s" % (r.get("frames_hom_min"), r.get("frames_hom_max")) if "frames_hom_min" in r else "-"
    v3 = r.get("V3_D_hom_F3", "-")
    v3 = "none" if v3 is None else v3
    v1 = r.get("V1_D", v1x.get((r["q"], r["family"], r["name"]), "-"))
    print("| %d | %s | %s | %d | %d | %s | %.2f | %s | %s | %d | %s | %s | %s | %s |" % (
        r["q"], r["family"], r["name"], r["C"], r["size"], r["D_hom"], r["D_hom"] / r["q"], fr, r["D_sep"],
        r["D_count"], v1, r["V2_D_hom"], v3, "yes" if r["all_loads_1_mod_p"] else "no"))
