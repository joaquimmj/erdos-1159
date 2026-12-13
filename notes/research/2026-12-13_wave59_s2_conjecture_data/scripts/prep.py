#!/usr/bin/env python3
"""prep.py SETFILE OUT.in : write the C-program input for a witness file (any repo format)."""
import sys, geom
q, C, S = geom.load_set(sys.argv[1])
F = geom.Field(q)
geom.write_cinput(F, S, sys.argv[2])
L = geom.loads(F, S)
print(q, len(S), int(L.min()), int(L.max()))
