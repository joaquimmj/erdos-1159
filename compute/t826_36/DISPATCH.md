# compute/t826_36: case 8-26, t4 = 36 of PG(2,13) (prepared, NOT run to completion)
Same method, binaries and tests as ../t827_39 (see its DISPATCH.md for the lemma, normalisation and tests).
Reduction: t = (110, 1, 36, 36) (unique), so there is exactly one 2-secant l. k = 8: P0 with v4(P0) = 8 has
v2 + 2 v3 = 25 - 24 = 1, i.e. type (5,1,0,8), so P0 lies on l. (E3) on l: sum v2 = t2 + 13 = 14 with v2 >= 1 on all
14 points, so every point of l has v2 = 1; the type multisets are the 5 of in_826.py (equal to linems.py NOCAP=1
FIXV=5108 output). Frame: l = L_inf, P0 -> vertical (columns: 5 tangents and 8 four-secants, A-sizes {0^5, 3^8}), the other S-point
(types (1,1,12,0) .. (4,1,3,6)) -> slope 0, the 12 outside points (types (8,1,4,1) -> A-sizes {1^8, 3^4, 4} and
(9,1,1,3) -> {1^9, 3, 4^3}) -> slopes 1..12. |A| = 24.
Probe: tomo14, 10 vertical orbits, about 4 min per orbit (same scale as t827_39: ~1 core-hour per implementation).
Run: `bash run.sh 0 1` (WORKERS=2) or dispatch with chunks = 2..4; criterion: 20 items, all rc=0 sols=0.
