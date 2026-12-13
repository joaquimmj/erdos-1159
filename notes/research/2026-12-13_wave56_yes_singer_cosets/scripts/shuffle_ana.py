#!/usr/bin/env python3
"""Singer vs shuffled L: per instance and cap C, compare #good T (containing 0) for the Singer L (seed 0) with the
20 shuffles. Reports, per C, the totals over instances, the number of instances where Singer > every shuffle /
Singer < shuffle median, and a rank statistic (mid-rank of Singer among the 21 values, mean over informative cells;
null mean 0.5).  usage: python3 shuffle_ana.py data/shuffle.jsonl"""
import sys, json
from statistics import median, mean
rows = [json.loads(l) for l in open(sys.argv[1])]
print(f"{len(rows)} instances")
print("C | cells | Singer total | shuffle mean total | Singer>all | Singer<median | mean mid-rank (null 0.5) | blocking-only")
for C in list(range(6, 13)) + [20]:
    S = Sh = 0.0; gt = lt = 0; ranks = []; cells = 0
    for r in rows:
        s = r['cum']['0'][C - 1]; sh = [r['cum'][str(i)][C - 1] for i in range(1, 21)]
        if s == 0 and max(sh) == 0: continue
        cells += 1; S += s; Sh += mean(sh)
        gt += s > max(sh); lt += s < median(sh)
        below = sum(x < s for x in sh); eq = sum(x == s for x in sh)
        ranks.append((below + 0.5 * eq) / 20)
    print(f"{C} | {cells} | {S:.0f} | {Sh:.1f} | {gt} | {lt} | {mean(ranks) if ranks else float('nan'):.3f} |"
          f" {'(C=20 ~ blocking only)' if C == 20 else ''}")
