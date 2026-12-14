"""usage: python3 run_mus.py q shape seeds [sbmode]
sbmode: hard (SB units always kept, default) | soft (SB units are groups like the others) | none
Writes one JSON line per seed to stdout: the MUS as a list of group labels."""
import sys
import json
import time
from inst import build
from mus import GroupSolver, shrink

q, shape, seeds = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
mode = sys.argv[4] if len(sys.argv) > 4 else "hard"
P, G = build(q, shape, sb=(mode != "none"))
gs = GroupSolver(P.N, G)
idx = list(range(len(G)))
keep = [i for i, g in enumerate(G) if g[0].startswith("SB") or g[0] == "O"] if mode == "hard" else []
for seed in range(seeds):
    t = time.time()
    m = shrink(gs, idx, seed=seed, keep=keep)
    print(json.dumps({"q": q, "shape": shape, "mode": mode, "seed": seed, "size": len(m),
                      "labels": [G[i][0] for i in m], "sec": round(time.time() - t, 1)}), flush=True)
