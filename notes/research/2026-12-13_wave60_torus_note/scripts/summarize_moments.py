#!/usr/bin/env python3
"""Summary of out/moments_test.txt: per prime and j, max and median |M_j/mu^j - 1| over all runs,
and max over runs of sqrt(p)*|M_j/mu^j-1| / (t^j) (the Theorem-B scale without the index factor).
Usage: python3 summarize_moments.py < ../out/moments_test.txt"""
import sys, re, math, statistics
from collections import defaultdict
d = defaultdict(list); sc = defaultdict(list); p0 = defaultdict(list)
for line in sys.stdin:
    m = re.match(r'\s*(\d+)\s+\((\d+),(\d+)\)\s+(\d+)\s+(\w+)\s+([\d.]+)\s+([\d.]+) \|(.*)\| P0=([\d.]+) e\^-mu=([\d.]+)', line)
    if not m: continue
    p, s, t, e = map(int, m.group(1, 2, 3, 4)); mu = float(m.group(6))
    for j, rel in re.findall(r'(\d):([\d.]+)\[', m.group(8)):
        j = int(j); rel = float(rel)
        d[(p, j)].append(rel); sc[(p, j)].append(math.sqrt(p) * rel / t ** j)
    p0[p].append(abs(float(m.group(9)) - float(m.group(10))))
for (p, j) in sorted(d):
    v = d[(p, j)]
    print('p=%5d j=%d runs=%2d  max|M_j/mu^j-1|=%.4f  median=%.4f  max sqrt(p)*err/t^j=%.3f' % (p, j, len(v), max(v), statistics.median(v), max(sc[(p, j)])))
for p in sorted(p0):
    print('p=%5d  max |P0 - exp(-mu)| = %.4f' % (p, max(p0[p])))
