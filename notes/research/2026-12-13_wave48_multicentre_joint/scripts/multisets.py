"""Lemma E check: for the U2 (or U3) profile at a single centre O, every point P != O has exactly q far lines and
sum of their loads = 2q + q*x_P.  List the multisets of q loads in [0, q+1] with that sum (all >= 1 when x_P = 1)
that contain a load outside [1,4] but satisfy every tier-d per-point inequality ('admissible bad multisets')."""
from itertools import combinations_with_replacement as cwr
from mc import POLYS
for q in (5, 7, 8, 9, 11, 13):
    for d in (1, 2, 3):
        row = []
        for xP, tot in ((0, 2 * q), (1, 3 * q)):
            bad = [ms for ms in cwr(range(0, q + 2), q) if sum(ms) == tot and (not xP or min(ms) >= 1)
                   and not all(1 <= v <= 4 for v in ms) and all(sum(fn(v) for v in ms) >= 0 for fn in POLYS[d])]
            row.append(len(bad))
        print(f"q={q} d={d} admissible bad multisets: x_P=0: {row[0]}, x_P=1: {row[1]}", flush=True)
