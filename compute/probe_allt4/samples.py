#!/usr/bin/env python3
"""Cost probe for the all-t4 pencil split (ENCODING.md §20 generalised to several P0 types) on every open case of q=13.
For case (k, s) the types of P0 (v4 = k) are the (v1, v2, v3) with v1 + v2 + v3 + k = 14, v2 + 2 v3 = s - 1 - 3k, v1 >= 1
(minimality: P0 is on a tangent). Pencil reps per type: pencilreps826.py (k-2) (v1-1) v2 v3. An item is (type, rep, t, Z),
t in {2,3,4} (R4), Z a 3-subset of {1..12} (§9). This script prints the sample list: 3 items per (case, type), chosen
deterministically. Not evidence: solve only (kissat -n), no proof.
usage: python3 compute/probe_allt4/samples.py > samples.txt   (lines: k s v1,v2,v3 M T B2 B3 t Z)"""
import itertools, subprocess, sys, os, hashlib
D = os.path.dirname(os.path.abspath(__file__))
CASES = [(6,25),(7,25),(7,26),(7,27),(8,27),(7,28),(8,28),(8,29),(8,30),(9,30),(8,31),(9,31),(9,32),(10,32),(10,33),(11,34)]
Zs = list(itertools.combinations(range(1, 13), 3))
for k, s in CASES:
    for v3 in range(15):
        for v2 in range(15):
            v1 = 14 - k - v2 - v3
            if v2 + 2 * v3 != s - 1 - 3 * k or v1 < 1: continue
            reps = subprocess.run([sys.executable, os.path.join(D, 'pencilreps826.py'), str(k - 2), str(v1 - 1), str(v2), str(v3)],
                                  capture_output=True, text=True, check=True).stdout.split('\n')
            reps = [r for r in reps if r.strip()]
            for j in range(3):
                h = int(hashlib.sha256(f'{k}-{s}-{v1},{v2},{v3}-{j}'.encode()).hexdigest(), 16)
                rep = reps[h % len(reps)]; t = (2, 3, 4)[(h >> 20) % 3]; Z = Zs[(h >> 40) % 220]
                print(k, s, f'{v1},{v2},{v3}', rep, t, ','.join(map(str, Z)))
