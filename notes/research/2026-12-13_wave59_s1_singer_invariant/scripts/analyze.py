"""Summarise minC_*.jsonl: per instance and per prime (minimum over the indices m computed)."""
import json, sys
from collections import defaultdict
rows = [json.loads(l) for f in sys.argv[1:] for l in open(f)]
byq = defaultdict(list)
for r in rows: byq[r["q"]].append(r)
print("q  m  d  d/q  maxL  BD  status  best  lower  k")
for q in sorted(byq):
    for r in sorted(byq[q], key=lambda r: r["m"]):
        lo = r["bound"] if r["status"] != "OPTIMAL" else r["C"]
        print(q, r["m"], r["d"], "%.2f" % (r["d"] / q), r["maxL"], r["bd"], r["status"][:4], r["C"], lo, r["k"])
print()
print("per q: min over computed m (exact if the minimising instance is OPTIMAL and every other instance has lower >= it)")
for q in sorted(byq):
    rs = byq[q]
    best = min(r["C"] for r in rs if r["C"] is not None)
    lows = min((r["C"] if r["status"] == "OPTIMAL" else r["bound"]) for r in rs)
    arg = [r["m"] for r in rs if r["C"] == best]
    print(q, "ms", [r["m"] for r in sorted(rs, key=lambda r: r["m"])], "best", best, "at m", arg,
          "exact" if lows >= best else f"lower {lows}")
