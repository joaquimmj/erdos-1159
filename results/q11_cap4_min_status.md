# PG(2,11), cap 4: is there a cap-4 blocking set with fewer than 21 points?

**Overall (2026-12-04): the minimum is 21 (Klein's set is optimal).** The last case, (5,20) (t4 ∈ {21,22,23}), is
excluded by exact Farkas certificates that use two polynomial-method lemmas, Lemma P and Lemma Δ
(`results/counting/polynomial/`: written proofs in NOTE.md §2–3, certificates `certs_o_p11.json`, exact checker
`verify_o.py 11`). This rests on (i) the proofs of Lemmas P and Δ (re-read twice independently, a deeper review is
running), (ii) the exact certificates, (iii) the DRAT-verified UNSAT of (6,19) and (6,20) below, (iv) the case split
(ENCODING.md §11). The SAT campaign for (5,20) below continues as an independent check that does not use the lemmas.

Counting exclusions (`results/counting/`, exact Farkas certificates checked by `verify_certs.py 11`, line-pair
double-counting equations derived in `results/counting/NOTE.md` §2): no minimal cap-4 set of PG(2,11) falls in
(5,17), (5,18), (4,19), (5,19) or (4,20). Re-checked independently (separate exact checker, and Klein's 21-set
satisfies every equation and is not excluded). So (4,19) and (4,20) need no SAT run; the (4,19) runs below are kept as
an independent second check. With (6,19) and (6,20) DRAT-closed, only (5,20) remains.

Known: 19 ≤ min ≤ 21 (Klein's 21-set; lower bound as recorded in pw's README, see PRIOR_ART.md). By Blokhuis (1994), a
cap-4 set of size ≤ 20 contains a minimal one of size 18..20, so the cases (5,18), (4,19), (5,19), (6,19), (4,20),
(5,20), (6,20) of `gen_cube.py 11 --list` cover it (ENCODING.md §11).
A case counts as decided only with drat-trim `s VERIFIED` (UNSAT) or a model accepted by `src/verify.py` (SAT).

- (6,19): UNSAT, drat-trim s VERIFIED (local, unsplit, 2,544 s; and again split by `--l1`, 5/5 subcases VERIFIED; and a third time by the `--p0` split, all 5 × 126 subsets VERIFIED). See REVIEW.md.
- (5,18): UNSAT, all 5 `--l1` subcases (t = 2, 3, 5, 7, 10) drat-trim s VERIFIED (table below).
- (5,19): UNSAT, all 5 `--l1` subcases decided by the `--p0` split, every subset drat-trim s VERIFIED (tables below).
- (6,20): UNSAT, all 5 `--l1` subcases decided by the `--p0` split, every subset drat-trim s VERIFIED (tables below).
- The other six: split with `--l1` (ENCODING.md §8), t ∈ {2, 3, 5, 7, 10}, run
  [46629480199](https://github.com/joaquimmj/erdos-1159/actions/runs/46629480199) (CaDiCaL, `--drop pt,t4`,
  16,200 s solver cap, 3,600 s drat-trim cap). Later runs use 10,800 s + 9,000 s.

| subcase (k-s-t) | solver verdict | solve time | drat-trim | sha256 cnf / proof | run |
|---|---|---|---|---|---|
| 5-18-10 | UNSAT | 3,838 s | **s VERIFIED** (6,423 s) | c5fab8465a996ef3a0995d65a468a4c4ced81fb54499f068b479f7a5c51f4085 / 4e295993147d318a011c53d9bd24b9e853aa650276e5397043b3cff8e7a61772 | [46650195938](https://github.com/joaquimmj/erdos-1159/actions/runs/46650195938) |
| 5-18-5 | UNSAT | 3,515 s | **s VERIFIED** (5,143 s) | 1001cae6eb85253f7809cb888445b390b323e3e649fa2c64b45ca4d8da56b78f / 188d0af181655ac462b936258a6a5cf07c12399aff18cf0c72838263a66ee7e1 | [46659766484](https://github.com/joaquimmj/erdos-1159/actions/runs/46659766484) |
| 5-18-7 | UNSAT | 2,354 s | **s VERIFIED** (3,513 s) | 2a90180a5248bcb53eb534e14c83c9fcd4d7ef30ecec0a242eb2705d7ab23fd7 / f921ce87a329f257af01b58e1832bd0d18e8f4d223b1b37c5cf1867d4cf9d9ee | [46659766484](https://github.com/joaquimmj/erdos-1159/actions/runs/46659766484) |
| 5-18-3 | UNSAT | 3,685 s | **s VERIFIED** (5,219 s) | 203b10cb788f183dbf45abdaef8e035c35186ada641d78f175ba5d47a1506282 / cc3b3d278c0c9b8b6a3c0952e2c3730fb2f5386906f40d98fd143eaa640d9aa5 | [46663725684](https://github.com/joaquimmj/erdos-1159/actions/runs/46663725684) |
| 5-18-2 | UNSAT | 3,008 s | **s VERIFIED** (3,925 s) | 26f765c2d1b520ce0962f3079bbfea3c39a9dece14badcb9ee93715659b2ec8a / baf1e079ccc4c8a37336734cfb1e95d86a712c46b54fa1da4b0410a663ca23e6 | [46679985799](https://github.com/joaquimmj/erdos-1159/actions/runs/46679985799) |
| 4-19-2 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 4-20-3 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-19-3 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199; decided by `--p0`, see below |
| 6-20-5 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199; decided by `--p0`, see below |
| 5-19-2 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199; decided by `--p0`, see below |
| 4-19-3 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 6-20-10 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199; decided by `--p0`, see below |
| 5-19-7 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199; decided by `--p0`, see below |
| 5-20-3 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 6-20-3 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199; decided by `--p0`, see below |
| 5-19-10 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199; decided by `--p0`, see below |
| 5-20-7 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 4-20-2 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-20-2 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-20-10 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 6-20-7 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199; decided by `--p0`, see below |
| 5-20-5 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 4-19-5 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 4-19-10 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 6-20-2 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199; decided by `--p0`, see below |
| 4-20-5 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 5-19-5 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199; decided by `--p0`, see below |
| 4-20-10 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 4-19-7 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |
| 4-20-7 | no verdict (solver timeout) | 16,200 s | — | — | 46629480199 |

## Second split `--p0` (ENCODING.md §10), workflow `p0batch.yml`
Each k-s-t subcase is split into C(9, k−2) subsets M; per-subset results (verdict, drat-trim line, sha256 of
CNF and proof) in `results/q11_p0/<k-s-t>.tsv`. A k-s-t subcase is decided when every subset is s VERIFIED.

| subcase | subsets | verified UNSAT | run |
|---|---|---|---|
| 6-19-2 | 126 | 126 (pipeline test; 6-19-2 was already verified unsplit) | [46785028037](https://github.com/joaquimmj/erdos-1159/actions/runs/46785028037) |
| 6-19-3 | 126 | **126, subcase decided UNSAT** (solve 100 s, check 63 s in total; max 7 s per subset) | [47003267248](https://github.com/joaquimmj/erdos-1159/actions/runs/47003267248) |
| 6-19-5 | 126 | **126, subcase decided UNSAT** (solve 133 s, check 102 s in total; max 5 s per subset) | [47003278984](https://github.com/joaquimmj/erdos-1159/actions/runs/47003278984) |
| 6-19-7 | 126 | **126, subcase decided UNSAT** (solve 187 s, check 145 s in total; max 28 s per subset) | [47003290672](https://github.com/joaquimmj/erdos-1159/actions/runs/47003290672) |
| 6-19-10 | 126 | **126, subcase decided UNSAT** (solve 110 s, check 86 s in total; max 3 s per subset) | [47003302728](https://github.com/joaquimmj/erdos-1159/actions/runs/47003302728) |
| 5-19-3 | 84 | **84, subcase decided UNSAT** (solve 30,966 s, check 33,331 s in total; max 519 s per subset) | [46785044048](https://github.com/joaquimmj/erdos-1159/actions/runs/46785044048) |
| 5-19-2 | 84 | **84, subcase decided UNSAT** (solve 25,824 s, check 28,264 s in total; max 474 s per subset) | [46814092580](https://github.com/joaquimmj/erdos-1159/actions/runs/46814092580) |
| 5-19-5 | 84 | **84, subcase decided UNSAT** (solve 27,232 s, check 29,296 s in total; max 509 s per subset) | [46814103316](https://github.com/joaquimmj/erdos-1159/actions/runs/46814103316) |
| 5-19-7 | 84 | **84, subcase decided UNSAT** (solve 27,225 s, check 29,084 s in total; max 537 s per subset) | [46814113638](https://github.com/joaquimmj/erdos-1159/actions/runs/46814113638) |
| 5-19-10 | 84 | **84, subcase decided UNSAT** (solve 25,582 s, check 27,259 s in total; max 451 s per subset) | [46814123970](https://github.com/joaquimmj/erdos-1159/actions/runs/46814123970) |
| 5-20-2 | 84 | 2 (76 no verdict at 3,600 s per subset; 6 not reached before the 355 min job limit). Not decided: (5,20) needs a finer split (`--l2`). 5-20-3/5/7/10 runs cancelled. | [46814187932](https://github.com/joaquimmj/erdos-1159/actions/runs/46814187932) |
| 6-20-2 | 126 | **126, subcase decided UNSAT** (solve 4,904 s, check 4,980 s in total; max 74 s per subset) | [46814238247](https://github.com/joaquimmj/erdos-1159/actions/runs/46814238247) |
| 6-20-3 | 126 | **126, subcase decided UNSAT** (solve 5,317 s, check 5,170 s in total; max 155 s per subset) | [46814248408](https://github.com/joaquimmj/erdos-1159/actions/runs/46814248408) |
| 6-20-5 | 126 | **126, subcase decided UNSAT** (solve 4,656 s, check 4,546 s in total; max 83 s per subset) | [46814258565](https://github.com/joaquimmj/erdos-1159/actions/runs/46814258565) |
| 6-20-7 | 126 | **126, subcase decided UNSAT** (solve 4,371 s, check 4,371 s in total; max 138 s per subset) | [46814268736](https://github.com/joaquimmj/erdos-1159/actions/runs/46814268736) |
| 6-20-10 | 126 | **126, subcase decided UNSAT** (solve 5,438 s, check 5,445 s in total; max 111 s per subset) | [46814278387](https://github.com/joaquimmj/erdos-1159/actions/runs/46814278387) |

## k = 4: `--p0` + `--l2` (items M/Z, 36 × 120 = 4,320 per subcase; ENCODING.md §9, §10)
| subcase | items | verified UNSAT | run |
|---|---|---|---|
| 4-19-2 | 4,320 | **4,320, subcase decided UNSAT** (3,390 in the first run, the remaining 930 in [47077550660](https://github.com/joaquimmj/erdos-1159/actions/runs/47077550660)) | [46979359950](https://github.com/joaquimmj/erdos-1159/actions/runs/46979359950) |
| 4-19-3 | 4,320 | 3,484 so far, none failed (836 not reached before the 355 min job limit; rerun [47090367031](https://github.com/joaquimmj/erdos-1159/actions/runs/47090367031)) | [46979375610](https://github.com/joaquimmj/erdos-1159/actions/runs/46979375610) |
| 4-19-5 | 4,320 | 3,403 so far, none failed (917 not reached before the 355 min job limit; rerun [47146001349](https://github.com/joaquimmj/erdos-1159/actions/runs/47146001349)) | [46979391147](https://github.com/joaquimmj/erdos-1159/actions/runs/46979391147) |
| 4-19-7 | 4,320 | 4,260 so far, none failed (60 in 4 jobs cancelled to free runners for (5,20)) | [47077565464](https://github.com/joaquimmj/erdos-1159/actions/runs/47077565464) |

## (5,20) with `--p0` + `--l2` (items M/Z, 84 × 120 = 10,080 per subcase)
- Calibration, 40 sampled items of 5-20-2 ([46990799833](https://github.com/joaquimmj/erdos-1159/actions/runs/46990799833)):
  40/40 drat-trim s VERIFIED; solve median 45 s, mean 129 s, max 1,603 s; check mean 105 s
  (`results/q11_p0/calibration/5-20-2-l2sample.tsv`). A sample decides nothing by itself.
- Full 5-20-2: run [47098873470](https://github.com/joaquimmj/erdos-1159/actions/runs/47098873470) (32 jobs, 3,600 s solve and check caps).
  Run ended with 9,918 items (27 jobs done, 6 cancelled at the job limit); the other 162 items were rerun in
  [47378035660](https://github.com/joaquimmj/erdos-1159/actions/runs/47378035660). **Subcase t=2 complete: all 10,080
  items UNSATISFIABLE with drat-trim s VERIFIED, none SAT** (`results/q11_p0/5-20-2-l2.tsv`). This part of (5,20) is
  thus excluded without Lemmas P and Δ.
  Subcase t=3 with `--l2` ([47307857563](https://github.com/joaquimmj/erdos-1159/actions/runs/47307857563)), cancelled on
  2026-12-04 once (5,20) was excluded by the polynomial-method certificates (runners were needed for q=13): 4,587 items; resumed with `skip`
  in [47423473685](https://github.com/joaquimmj/erdos-1159/actions/runs/47423473685) (cancelled at 01:18 UTC on 2026-12-05
  to free runners for q = 13): now 8,692 of 10,080 items drat-trim s VERIFIED, none failed, no SAT
  (`results/q11_p0/5-20-3-l2.partial.tsv`).

## (4,20) with `--p0` + `--l2` (items M/Z, 36 × 120 = 4,320 per subcase)
- Calibration, 40 sampled items of 4-20-2 ([46990830903](https://github.com/joaquimmj/erdos-1159/actions/runs/46990830903)):
  40/40 drat-trim s VERIFIED; solve mean 849 s, max 1,589 s; check mean 929 s
  (`results/q11_p0/calibration/4-20-2-l2sample.tsv`). A sample decides nothing by itself.
- Estimated cost of all of (4,20) this way: about 10,000 CPU-hours (21,600 items). Not started.
