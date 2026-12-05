#!/usr/bin/env python3
"""The chunk split (depth-0 branches by index mod chunks) is a partition: for random AG(2,5) instances of
test_tomo14.brute, the union over chunks of the SOL lines equals the unsplit output, with no repeats; both binaries."""
import random, subprocess, os, sys
import test_tomo14 as T
D = os.path.dirname(os.path.abspath(__file__)); ok = bad = 0
inputs = []
T.run = lambda inp: (inputs.append(inp), (set(), 'x\nx'))[1]
T.brute(trials=12)
for b in ('tomo14', 'tomo14b'):
    for inp in inputs:
        sol = lambda *a: [l for l in subprocess.run([f'{D}/../{b}', '1000000', *a], input=inp, capture_output=True, text=True).stdout.splitlines() if l.startswith('SOL')]
        full = sol(); parts = [x for c in range(3) for x in sol(str(c), '3')]
        r = sorted(full) == sorted(parts) and len(set(parts)) == len(parts); ok += r; bad += not r
print('chunks', ok, bad); sys.exit(1 if bad else 0)
