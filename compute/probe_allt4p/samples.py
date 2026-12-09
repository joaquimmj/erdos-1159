#!/usr/bin/env python3
"""Cost probe of the pruned split (not evidence): 3 random items per (open case, kept P0 type) of mkcasep.py, seed 2026.
usage: python3 compute/probe_allt4p/samples.py > compute/probe_allt4p/samples.txt   (line: k s idx type M T B2 B3 t Z R)"""
import os, random, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
CASES = [(6, 25), (7, 25), (7, 26), (7, 27), (8, 27), (7, 28), (8, 28), (8, 29), (8, 30), (9, 30), (8, 31), (9, 31), (9, 32),
         (10, 32), (10, 33), (11, 34)]
rnd = random.Random(2026)
for k, s in CASES:
    rows = [l.split('\t') for l in subprocess.run([sys.executable, os.path.join(D, '..', 'allt4p', 'mkcasep.py'), str(k), str(s)],
                                                  capture_output=True, text=True, check=True).stdout.split('\n') if l]
    for ty in sorted({r[1] for r in rows}):
        for r in rnd.sample([r for r in rows if r[1] == ty], 3): print(k, s, *r)
