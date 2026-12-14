"""Aggregate data/sweep.txt: per (q, C, mode): solved/seeds, min and median best #violated lines, sizes.
usage: python3 scripts/table.py data/sweep.txt"""
import sys
from collections import defaultdict

NAMES = {0: "CUBIC", 1: "FREE3", 2: "UNRES", 3: "RANDF", 4: "CUB27b"}
D = defaultdict(list)
for row in open(sys.argv[1]):
    t = row.split()
    if len(t) < 12:
        continue
    q, m, C, seed, solved, cost, nv, sz = map(int, t[:8])
    D[(q, C)].append((m, solved, nv, sz, float(t[8])))
print("| q | C | " + " | ".join(NAMES[m] for m in range(5)) + " |")
print("|---|---|" + "---|" * 5)
for (q, C) in sorted(D, key=lambda k: (k[1], k[0]) if k[0] not in (9, 27) else (k[1] + 100, k[0])):
    cells = []
    for m in range(5):
        r = [x for x in D[(q, C)] if x[0] == m]
        if not r:
            cells.append("-")
            continue
        ns = sum(x[1] for x in r)
        nvs = sorted(x[2] for x in r)
        szs = [x[3] for x in r if x[1]] or [x[3] for x in r]
        cells.append(f"{ns}/{len(r)} v={nvs[0]}/{nvs[len(nvs)//2]} s={min(szs)}-{max(szs)}")
    print(f"| {q} | {C} | " + " | ".join(cells) + " |")
