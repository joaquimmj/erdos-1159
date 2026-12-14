"""Aggregate out/witnesses_*.json: how often is the l-rank deficient, l = p versus other l?"""
import json, sys, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
for mode in sys.argv[1:]:
    res = [json.loads(l) for l in open(os.path.join(HERE, "..", "out", f"witnesses_{mode}.txt"))]
    for key in ("k3", "top"):
        cnt = collections.Counter(); tot = 0; atp = 0; trivial = 0; nonfull = []
        for r in res:
            kk = key if key == "k3" else f"k{r['C']}"
            if kk not in r or (key == "top" and r["C"] == 3):
                continue
            d = r[kk]; tot += 1
            trivial += d["rankQ"] == min(r["n"] - d["free"], d["lines"])
            if d["rankQ"] != r["n"] - d["free"]:
                nonfull.append((r["name"], r["n"], d["free"], d["lines"], d["rankQ"]))
            for l, v in d["defect"].items():
                cnt[int(l)] += 1
            atp += str(r["p"]) in d["defect"]
        print(f"[{mode} {key}] sets={tot}  rankQ = min(n-free, #lines): {trivial}/{tot}  "
              f"p-defect>0: {atp}  sets with l-defect>0 by l: {dict(sorted(cnt.items()))}")
        for x in nonfull[:8]:
            print("   rankQ < n-free:", x)
