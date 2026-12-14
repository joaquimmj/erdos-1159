#!/usr/bin/env python3
"""verify.py FILES... : independent load check (numpy dot products over the field tables)."""
import sys, geom
for f in sys.argv[1:]:
    q, C, S = geom.load_set(f); F = geom.Field(q); L = geom.loads(F, S)
    print(f.split('/')[-1], "q", q, "|S|", len(S), "loads", int(L.min()), "..", int(L.max()))
