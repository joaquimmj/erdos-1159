#!/usr/bin/env python3
"""Experiment: force the points of a nonsingular cubic y^2 z = x^3 + a x z^2 + b z^3 (or a subset) into S, solve the rest."""
import sys, os, subprocess, tempfile, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lns
p = 13; pts = lns.pts; idx = lns.idx
def curve(a, b):
    return [i for i, (x, y, z) in enumerate(pts) if (y*y*z - x**3 - a*x*z*z - b*z**3) % p == 0]
TO = int(sys.argv[1]); frac = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
seen = set()
for a in range(p):
    for b in range(p):
        if (4*a**3 + 27*b*b) % p == 0: continue
        E = curve(a, b); n = len(E)
        if n in seen: continue
        seen.add(n)
        E2 = set(random.sample(E, int(frac * n)))
        st, M = lns.solve(E2, set(range(len(pts))) - E2, TO, '/tmp/claude-0/s/946365155113/scratchpad')
        print(a, b, n, len(E2), st, flush=True)
