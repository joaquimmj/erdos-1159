# compute/n4g: Theorem T4 generalised to |S cap l| = 2, 3, 4 (s = 24, 25, 26), q = 13

`h4g.c` = `compute/n4h/h4.c` (same frame, same search) with a generalised leaf test: S = A + (NL points of S on l),
NL = 2, 3, 4; a non-triple slope with an empty line must carry a point of S on l, one with a 4-line must not.
`ext5g.py`: the extension step of T5 (`compute/n5h/ext5.py`) with |S cap l| = 3, 4.

Run (2026-12-05, local, gcc -O2): `./h4g m3 m3` for m3 = 2..11 (all 55 triple-slope sets), output `h4g_out.txt`.
Totals 135,715 H-candidates and 8,169 leaves, the same as `results/counting/lemmaT/n4/h4_A.txt` + `h4_B.txt` (s = 24);
EXTENDABLE NL=2: 0, NL=3: 0, NL=4: 0 in every slice. h4g.c sha256 523adf959f472f60.

Consequence, if the leaf test and the frame are right: at most 3 cube directions on a 3-secant at s = 25 (cube type
(10,0,1,3)) and on a 4-secant at s = 26 (cube type (10,0,0,4)), i.e. TMAX = 3 as at s = 24.
Status: **not yet reviewed** (reviewer agents running; programs, not human referees).
