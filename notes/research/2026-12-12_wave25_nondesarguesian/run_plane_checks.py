#!/usr/bin/env python3
"""Regenerate plane_checks.txt: exact axioms (N <= 7000) or spread check, Desargues failures,
sampled translation lines/points (planes with N <= 5000 only)."""
import planes

FULL = ["PG9", "HALL9", "DHALL9", "HUGHES9", "PG16", "HALL16", "DHALL16", "SF16", "SFB16",
        "PG25", "HALL25", "DHALL25", "PG27", "GTF27", "PG32", "KNUTH32", "PG64", "GTF64"]
LIGHT = ["PG81", "GTF81", "PG243", "GTF243"]

for name in FULL:
    lines = planes.build(name)
    N = len(lines)
    el = None if N <= 400 else list(range(0, N, max(1, N // 40))) + [N - 1]
    print(planes.plane_check(name, lines, el_lines=el), flush=True)
for name in LIGHT:
    F, comps = planes.spread_of(name)
    lines = planes.build(name)
    t, f = planes.light_desargues(F, comps, 300)
    print(dict(name=name, order=F.q, N=len(lines), spread_check=planes.spread_check(F, comps),
               line_sizes_ok=all(len(L) == F.q + 1 for L in lines) and len(lines) == F.q ** 2 + F.q + 1,
               affine_desargues_tested=t, affine_desargues_fail=f), flush=True)
