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
| 5-18-5 | UNSAT | 3,770 s | **TIMEOUT at 3,590 s, not verified**; rerun [46659766484](https://github.com/joaquimmj/erdos-1159/actions/runs/46659766484) | 1001cae6… / 188d0af1… | 46629480199 |
| 5-18-7 | UNSAT | 2,965 s | **TIMEOUT at 3,590 s, not verified**; rerun [46659766484](https://github.com/joaquimmj/erdos-1159/actions/runs/46659766484) | 2a90180a… / f921ce87… | 46629480199 |
| 5-18-3 | UNSAT | 3,796 s | **TIMEOUT at 3,590 s, not verified**; rerun [46663725684](https://github.com/joaquimmj/erdos-1159/actions/runs/46663725684) | 203b10cb… / cc3b3d27… | 46629480199 |
| 5-18-2 | UNSAT | 3,093 s | **TIMEOUT at 3,590 s, not verified**; rerun [46679985799](https://github.com/joaquimmj/erdos-1159/actions/runs/46679985799) | 26f765c2… / baf1e079… | 46629480199 |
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
