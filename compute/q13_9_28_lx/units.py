#!/usr/bin/env python3
"""usage: units.py m Z1 Z2 Z3 -> the 13 unit clauses that gen2.py --lx m:Z1,Z2,Z3 adds (p = 13), one per line.
Leaf CNF = base CNF (gen2 without --lx) + these units: the same clause set as gen2 --lx (test_units.py)."""
import sys
from gen_cube import plane
p = 13; pts, idx, lines = plane(p)
m, Zm = int(sys.argv[1]), set(map(int, sys.argv[2:5]))
assert len(Zm) == 3 and 0 not in Zm
for z in range(p):
    v = idx[(1, m, z)] + 1
    print(f"{v if z in Zm else -v} 0")
