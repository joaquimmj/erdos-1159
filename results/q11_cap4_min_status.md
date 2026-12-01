# PG(2,11), cap 4: is there a cap-4 blocking set with fewer than 21 points?

Known: 19 ≤ min ≤ 21 (Klein's 21-set). A cap-4 set of size ≤ 20 contains a minimal one of size 18..20, so the
cases (5,18), (4,19), (5,19), (6,19), (4,20), (5,20), (6,20) of `gen_cube.py 11 --list` cover it.
A case counts as decided only with drat-trim `s VERIFIED` (UNSAT) or a model accepted by `src/verify.py` (SAT).

- (6,19): UNSAT, drat-trim s VERIFIED (local, unsplit, 2,544 s; and again split by `--l1`, 5/5 subcases VERIFIED). See REVIEW.md.
- The other six: split with `--l1` (ENCODING.md §8), t ∈ {2, 3, 5, 7, 10}, run
  [46629480199](https://github.com/joaquimmj/erdos-1159/actions/runs/46629480199) (CaDiCaL, `--drop pt,t4`,
  16,200 s solver cap, 3,600 s drat-trim cap). Later runs use 10,800 s + 9,000 s.

| subcase (k-s-t) | solver verdict | solve time | drat-trim | sha256 cnf / proof | run |
|---|---|---|---|---|---|
| 5-18-10 | UNSAT | 3,079 s | **TIMEOUT at 3,590 s, not verified**; rerun [46650195938](https://github.com/joaquimmj/erdos-1159/actions/runs/46650195938) | c5fab846… / 4e295993… | 46629480199 |
| 5-18-5 | UNSAT | 3,515 s | **s VERIFIED** (5,143 s) | 1001cae6eb85253f7809cb888445b390b323e3e649fa2c64b45ca4d8da56b78f / 188d0af181655ac462b936258a6a5cf07c12399aff18cf0c72838263a66ee7e1 | [46659766484](https://github.com/joaquimmj/erdos-1159/actions/runs/46659766484) |
| 5-18-7 | UNSAT | 2,354 s | **s VERIFIED** (3,513 s) | 2a90180a5248bcb53eb534e14c83c9fcd4d7ef30ecec0a242eb2705d7ab23fd7 / f921ce87a329f257af01b58e1832bd0d18e8f4d223b1b37c5cf1867d4cf9d9ee | [46659766484](https://github.com/joaquimmj/erdos-1159/actions/runs/46659766484) |
| 5-18-3 | UNSAT | 3,796 s | **TIMEOUT at 3,590 s, not verified**; rerun [46663725684](https://github.com/joaquimmj/erdos-1159/actions/runs/46663725684) | 203b10cb… / cc3b3d27… | 46629480199 |
| 5-18-2 | UNSAT | 3,008 s | **s VERIFIED** (3,925 s) | 26f765c2d1b520ce0962f3079bbfea3c39a9dece14badcb9ee93715659b2ec8a / baf1e079ccc4c8a37336734cfb1e95d86a712c46b54fa1da4b0410a663ca23e6 | [46679985799](https://github.com/joaquimmj/erdos-1159/actions/runs/46679985799) |
| 4-19-2 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 4-20-3 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-19-3 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 6-20-5 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-19-2 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 4-19-3 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 6-20-10 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-19-7 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-20-3 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 6-20-3 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-19-10 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-20-7 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 4-20-2 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-20-2 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-20-10 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 6-20-7 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-20-5 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
