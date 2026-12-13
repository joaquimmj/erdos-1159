"""Admissible bad far-load multisets at tier 2 for m far lines with load sum T (cf. wave 48 Lemma E)."""
import sys
from itertools import combinations_with_replacement as cwr
from mc import POLYS
def bad(q, m, T, d=2, allpos=False):
    return [ms for ms in cwr(range(0, q + 2), m) if sum(ms) == T and (not allpos or min(ms) >= 1)
            and not all(1 <= v <= 4 for v in ms) and all(sum(fn(v) for v in ms) >= 0 for fn in POLYS[d])]
if __name__ == "__main__":
    q = int(sys.argv[1]); s = 2 * q + 2
    # k = 2 (centres O, A): P off line OA has m = q-1 far lines; exact loads 2 (PO) and l (PA)
    for xP in (0, 1):
        for l in range(1, 5):
            T = s + q * xP - 2 - l
            B = bad(q, q - 1, T, 2, allpos=bool(xP))
            print(f"q={q} m={q-1} x_P={xP} l_PA={l} T={T}: {len(B)} bad", B[:6])
