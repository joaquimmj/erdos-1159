#!/usr/bin/env python3
"""RMS over seeds of (M_j / M_1^j - 1), and the same times sqrt(p), from torus_moments.py output lines.
Usage: python3 scaling_summary.py ../out/moments_scaling.txt"""
import sys, re, math
from collections import defaultdict
acc = defaultdict(list)
for line in open(sys.argv[1]):
    m = re.match(r'p=(\d+) s=(\d+) t=(\d+) e=(\d+) kind=(\w+)', line)
    if not m:
        continue
    key = tuple(int(m.group(i)) for i in (1, 2, 3, 4)) + (m.group(5),)
    rat = dict((int(a), float(b)) for a, b in re.findall(r'(\d+):([0-9.]+)', line.split('M_j/mu^j:')[1]))
    acc[key].append(rat)
print('p     s t e  kind  n   RMS(M_j/mu^j-1) for j=2..6          sqrt(p)*RMS for j=2..6')
for key in sorted(acc, key=lambda k: (k[1], k[2], k[3], k[4], k[0])):
    rs = acc[key]
    rms = [math.sqrt(sum((r[j] - 1) ** 2 for r in rs) / len(rs)) for j in range(2, 7)]
    print('%-5d %d %d %-2d %-5s %d  %s   %s' % (key[0], key[1], key[2], key[3], key[4], len(rs),
          ' '.join('%.4f' % x for x in rms), ' '.join('%.2f' % (x * math.sqrt(key[0])) for x in rms)))
