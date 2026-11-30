#!/usr/bin/env python3
"""Turn a SAT solver model (v-lines) into a point list for verify.py.
usage: python3 src/extract_model.py p solver.log > model.txt"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_cnf import plane

p = int(sys.argv[1])
pts, _, _ = plane(p)
true = set()
for line in open(sys.argv[2]):
    if line.startswith("v "):
        true.update(int(t) for t in line.split()[1:] if int(t) > 0)
print(f"# PG(2,{p}) model from SAT solver")
for j, P in enumerate(pts):
    if j + 1 in true:
        print(*P)
