#!/usr/bin/env python3
"""tables.py q OUT.in : write GF(q) tables with an empty set (input for ls.c)."""
import sys, geom
F = geom.Field(int(sys.argv[1])); geom.write_cinput(F, [], sys.argv[2])
