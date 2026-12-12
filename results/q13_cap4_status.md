# PG(2,13), cap 4: status of the 37 (k, s) cases

Encoding: `src/gen_cube.py 13 k s --drop pt,t4`. A case counts as decided only with drat-trim `s VERIFIED` (UNSAT)
or a model accepted by `src/verify.py` (SAT).

Pipeline checked on GitHub with p=7 (run 46511080875): (4,16), (4,13) SAT with verify.py OK; (2,12), (3,10) UNSAT
with drat-trim s VERIFIED.

**Round 1 (2026-11-30 → 2026-12-01), finished: all 37 cases ended with no verdict** (CaDiCaL, `--drop pt,t4`,
16,200 s solver cap each; no UNSAT proof, no model). c(PG(2,13)) remains undecided. Next step: finer exhaustive
splits. Runs:
- [46510821841](https://github.com/joaquimmj/erdos-1159/actions/runs/46510821841): 6-20, 6-21, 12-37
- [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896): the other 34 cases

| case (k-s) | verdict | solver | time | sha256 cnf / proof | drat-trim | run |
|---|---|---|---|---|---|---|
| 6-20, 6-21, 12-37 | not started (twice: runs 46470231590, 46509850399) | cadical | — | — | — | [46470231590](https://github.com/joaquimmj/erdos-1159/actions/runs/46470231590): GitHub refused to start jobs (billing / spending limit on a private repo) |
| 6-20 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46510821841](https://github.com/joaquimmj/erdos-1159/actions/runs/46510821841) |
| 6-21 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46510821841](https://github.com/joaquimmj/erdos-1159/actions/runs/46510821841) |
| 12-37 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46510821841](https://github.com/joaquimmj/erdos-1159/actions/runs/46510821841) |
| 6-24 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 7-24 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 8-27 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 7-22 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 7-25 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 7-27 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 6-26 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 8-31 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 11-36 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 9-32 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 8-28 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 8-29 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 8-26 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 9-30 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 10-32 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 10-31 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 6-25 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 8-25 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 9-28 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 7-29 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 9-33 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 11-35 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 10-33 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 7-23 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 9-29 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 8-30 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 6-22 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 7-26 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 6-27 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 7-28 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 11-34 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 6-23 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 9-31 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |
| 10-34 | no verdict (solver timeout) | cadical | 16,200 s | — | — | [46511731896](https://github.com/joaquimmj/erdos-1159/actions/runs/46511731896) |

## Later runs (2026-12-04)
Excluded by exact certificates (results/counting/, results/counting/polynomial/; conditional on Lemmas P and Δ where
stated there): s ≤ 23 and s ≥ 35, so 24 cases remain (24 ≤ s ≤ 34). Rows of round 1 for those other cases are history.

| case / item | experiment | run | result |
|---|---|---|---|
| 11-34, t4 = 82 (typed CNF, triangle frame, 462 items) | `compute/u_t1134_82`, chunks 0, 1 (48 items, kissat 2,400 s) | [47364864857](https://github.com/joaquimmj/erdos-1159/actions/runs/47364864857) | 0 verdicts in 48 items: route abandoned |
| 6-27, t4 = 39 (3,346 cubes) | `compute/e627t39` | [47400317213](https://github.com/joaquimmj/erdos-1159/actions/runs/47400317213) | **all 3,346 UNSAT, drat-trim s VERIFIED** (`results/q13_627/`); split proof in ENCODING §14-17 (reviewed) |
| 8-25, 8-26 (cube-and-conquer) | `compute/w_cnc8` | [47426266247](https://github.com/joaquimmj/erdos-1159/actions/runs/47426266247) (runs 47400332776, 47420395839 failed: march_cu build with gcc 15) | queued |
| 8-25 (6,600 (t,K,Z) items) | `compute/q13_8_25` | [47406096813](https://github.com/joaquimmj/erdos-1159/actions/runs/47406096813) | **all 6,600 UNSAT, drat-trim s VERIFIED** (`results/q13_825/`); reductions R4, R5, R8, R9 under review |
| 9-28, calibration (chunks 0, 1 of 80) | `compute/q13_9_28_lx` | [47406114028](https://github.com/joaquimmj/erdos-1159/actions/runs/47406114028) | 116 of 4,620 Z-items UNSAT-VERIFIED (all 220 leaves each), 1.2-1.8 h per chunk (`results/q13_928/`) |
| 9-28, chunks 2-79 | `compute/q13_9_28_lx` | [47441490578](https://github.com/joaquimmj/erdos-1159/actions/runs/47441490578) | queued |
| 6-27, t4 = 40 (exact search, D-frame) | `compute/e640d` | local (two programs) + [47432469250](https://github.com/joaquimmj/erdos-1159/actions/runs/47432469250) | **no set**: 112/112 items sols=0 locally and on Actions; third program agrees; reduction reviewed |
| 6-24, t4 = 36, calibration (49 of 1,416 items) | `compute/c624_t36` | [47395248964](https://github.com/joaquimmj/erdos-1159/actions/runs/47395248964) | 0 of 49 items decided in 3,600 s (`results/q13_624_t36_calibration.tsv`): this split is too weak |
| all 208 open (case, t4) items, level-2 catalogue | `compute/l2cat` | [47380100182](https://github.com/joaquimmj/erdos-1159/actions/runs/47380100182) | no t4 excluded: 54 with survivors, 129 timeouts, 25 not run (`results/counting/l2cat_q13/`) |

A case counts as closed only when every item of its split is UNSAT with drat-trim s VERIFIED and the split's
soundness argument is written in ENCODING.md (in preparation for the splits above).

### Exclusions by Lemma T (2026-12-05)
- 6-24, t4 = 35 and 7-24, t4 = 33: excluded by level-2 certificates with the bound "at most 4 triple points on a
  2-secant", which is proved by Lemma T (by hand) and the DRAT-checked tomography computations T5/T6
  (`results/counting/lemmaT/`, `compute/n6tomo`, `compute/n5h`). Open in these cases: 6-24 t4 = 36; 7-24 t4 = 35..40.

### State on 2026-12-05 (see paper/paper.pdf, section "State of the work")
- Closed: 6-24 (Lemma T, TMAX = 3), 6-27 (t4 = 39 DRAT, t4 = 40 exact search), 8-25 (two DRAT splits:
  `compute/q13_8_25` and cube-and-conquer run 47426266247, check_cnc CASE CLOSED).
- 7-24: t4 = 33 excluded; 35..40 open (l2T24 run 47465196321 queued with TMAX = 4: rerun with TMAX = 3;
  c724_t40 calibration run 47438316447).
- 9-28: 3,936 / 4,620 Z-items UNSAT-VERIFIED (run 47441490578 still had 12 jobs running); remaining list
  `compute/q13_9_28_lx/todo_remaining.txt`.
- 8-26: cube-and-conquer 0/30 items closed (partial, `results/q13_826_cnc/`).
- 8-27 t4 = 39: no set by two tomography programs (`compute/t827_39`), not reviewed.
- 10-31 prepared (`compute/q13_10_31_lx`), not dispatched.

### Update 2026-12-05 (afternoon)
- **9-28 closed**: 4,620 / 4,620 Z-items `UNSAT-VERIFIED leaves=220/220` (runs 47406114028, 47441490578; every chunk
  `0 open, 0 SAT leaves, 0 not started`); all logs print the expected gen_cube / gen2 hashes; acceptance check
  `compute/q13_9_28_lx/check_base.py`: every base CNF rebuilt, 0 mismatches (`results/q13_928/acceptance.txt`);
  split argument ENCODING.md §19.
- 7-24 (TMAX = 3, `compute/l2T24`, Actions run 47508316774; lines in `results/counting/l2T24/`): t4 = 35
  IMPOSSIBLE-VERIFIED (11,363/11,363, cert e8ff4d6237e9d62d, also locally) and t4 = 40 IMPOSSIBLE-VERIFIED (19/19, cert
  1da9f91ea020b0f2, also locally); t4 = 39 SURVIVORS (11 of 8,015); t4 = 36, 37, 38 MAXX (> 400,000 level-1 vectors).
  **Open in 7-24: t4 = 36..39.** (TMAX = 4 run 47465196321: survivors for 35 (3,021), 39 (5,360), 40 (18).)
  c724_t40 calibration 47438316447: 440/440 items UNSAT-VERIFIED (no longer needed for t4 = 40).
- **8-27 t4 = 39 excluded** (exact search, no DRAT, same standard as 6-27 t4 = 40): Actions run 47518061211, 20/20
  items (tomo14 and tomo14b, 10 vertical orbits each) `rc=0 leaves=0 sols=0`, input sha 1f10cf9680c89aa0
  (`results/q13_827/t39_run_47518061211.txt`); reduction and both programs re-checked by reviewer agents, 2 skeptic
  votes each not refuted (`notes/workflow_2026-12-05/`). A direct SAT check (`compute/t827_39/sat_t2zero`) gave no
  verdict in 7,000 s. Open in 8-27: t4 = 40..52.
- 10-31: calibration run 47508137619, chunks 0, 1: 20/20 Z-items UNSAT-VERIFIED, ~2.1 h per chunk of 10 Z-items
  (≈ 400 job-hours for all 198 chunks); chunks 2-21 dispatched (run 47522173324).
  Run 47522173324: 20/20 chunks back, all `10 Z-items UNSAT-VERIFIED (all 220 leaves), 0 open, 0 SAT leaves`,
  gen_cube df71d9b2c88e2ca0 in every log; chunk 11 too (20/20). Total 220/1,980 Z-items UNSAT-VERIFIED
  (`results/q13_1031/items_done.txt`). Run 47537921423 (chunks 22-41): 20/20 chunks, 200 Z-items UNSAT-VERIFIED, same
  gen_cube hash; total 420/1,980. Run 47560745779 (chunks 42-61): 20/20 chunks, 200 Z-items UNSAT-VERIFIED, same
  gen_cube hash; total 620/1,980. Run 47574224098 (chunks 62-81): 20/20 chunks,
  200 Z-items UNSAT-VERIFIED, same hash; total 820/1,980. Run 47589320556 (chunks 82-101): 20/20 chunks,
  200 Z-items UNSAT-VERIFIED, same hash; total 1,020/1,980. Run 47601292695 (chunks 102-121): 20/20 chunks,
  200 Z-items UNSAT-VERIFIED, same hash; total 1,220/1,980. Run 47613693738 (chunks 122-141): 20/20 chunks,
  200 Z-items UNSAT-VERIFIED, same hash; total 1,420/1,980. Run 47626723125 (chunks 142-161): 20/20 chunks,
  200 Z-items UNSAT-VERIFIED, same hash; total 1,620/1,980. Run 47655600049 (chunks 162-181): 20/20 chunks,
  200 Z-items UNSAT-VERIFIED, same hash; total 1,820/1,980. Remaining: chunks 182-197 (160 Z-items), run 48166230932
  dispatched 2026-12-08.
  Run 48166230932 (chunks 182-197): 17/17 jobs success, 16 chunk summaries `10 Z-items UNSAT-VERIFIED (all 220 leaves),
  0 open, 0 SAT leaves`, gen_cube hash df71d9b2c88e2ca0 in all 16; 160 new Z-items, no overlap. Total 1,980/1,980.
  **10-31 closed (2026-12-09)**: `check_base.py` (byte copy of compute/q13_9_28_lx/check_base.py; item.sh, items.py,
  gen2.py identical to 9-28's): 1,980 verified lines, missing 0, extra 0, all 1,980 base CNF hashes rebuilt, 0
  mismatches, ACCEPT (`results/q13_1031/acceptance.txt`). Split argument: ENCODING.md §19 (same as 9-28).
- 7-24 t4 = 36..39 with the root bound x_(10,1,0,3) <= 3 t2 (T4; `compute/c724_l2box`, reviewer: agent, diff of one
  deduction (B4) against compute/l2T24): locally 39: 120 level-1 vectors, the same 11 survivors; 38: 2,820 vectors,
  1 survivor, verified, which violates BB86 (S-points with v1 = 1, 2), so 38 is excluded given BB86; 37: 30,114
  vectors and 36: 13,800 vectors, 0 survivors each.
  **7-24 t4 = 36 excluded**: verify_l2bbT4.py CASE IMPOSSIBLE, 13,800/13,800 certificates verified exactly, locally
  (5,080 s) and on Actions run 47537866724 (6,777 s), same certificate sha eabdecca2f31636f.
  **7-24 t4 = 37 excluded** (local verifier only so far): CASE IMPOSSIBLE, 30,114/30,114 certificates, 12,612 s,
  certificate sha 1a0527d3534bcf6b. The Actions job for 37 (run 47537866724) regenerated the byte-identical certificate
  (same sha 1a0527d3534bcf6b, 30,114 certified, 0 survivors, 4,121 s) but its verifier hit VL = 14,000 s
  (KILLED-UNVERIFIED). So the certificate is reproduced on Actions and verified exactly once, locally. Retry on
  Actions with VL = 17,200 s (todo.txt = 7-24-37; tight against the 355-min job limit).
  7-24 t4 = 38: Actions reproduces the local result (cert 2e0924568cdcf968, 1 survivor) -> excluded given BB86.
  Files: `results/counting/c724_l2box/`. **Open in 7-24: t4 = 39 only.**
  Split for 39 (`compute/c724_t39`, 18,480 SAT items) reviewed by four reviewer agents (no blocker/major finding,
  NOTE.md §7); calibration dispatched (run 47541192060, 440 items).
- **7-24 t4 = 39 excluded** (DRAT): calibration run 47541192060 (440 items) + full run 47559221123 (16 chunks, 18,040
  items, every `summary chunk` line `0 not started, 0 models`): all 18,480 items `s UNSATISFIABLE` + drat-trim
  `s VERIFIED`, 18,480 distinct indices with the (rep, l1, Z) run.sh derives
  (`python3 compute/c724_t39/accept739.py results/q13_724_t39/items_done.txt` -> ACCEPTED). Per item on Actions: solve
  <= 28 s, check <= 21 s. Split argument: `compute/c724_t39/NOTE.md` (§1-§3, reviewed §7).
  **7-24 closed** (t4 = 33, 35, 36, 37, 38, 39, 40).
- 7-24 t4 = 37 confirmed on Actions: run 47567655728 (VL = 17,200 s), `IMPOSSIBLE-VERIFIED`, 30,114/30,114 certificates
  verified exactly, cert 1a0527d3534bcf6b (= local), gen 2,775 s + verify 10,393 s
  (`results/counting/c724_l2box/run_47567655728.txt`). Every 7-24 exclusion is now reproduced on Actions.
- **8-26 t4 = 36 excluded** (exact search, two programs, no DRAT): Actions run 47522162043, 20/20 items `rc=0 leaves=0
  sols=0`; reduction checked by hand; `results/q13_826/NOTE_t36.md`. Open in 8-26: t4 = 39..48 (48 closed below).
- Lemma T at s = 25 / 26 (workflow, not yet reviewed by hand): cube types (10,0,1,3) / (10,0,0,4); hand bound TMAX = 6,
  T5 transfers (TMAX = 4); no open s = 25, 26 item is excluded by these; 8-26 t4 = 36 would fall to TMAX = 3 (T4 at
  s = 26 not run). Plan: `notes/workflow_2026-12-05/lemmaT_s25_s26_PLAN.txt`.
- Lemma Δ priority (L03): Adriaensen–Szőnyi–Weiner arXiv:2411.19201 v3 source read: step (ii) and the cap-4
  inequalities not contained (related, not contained).
- Lemma T at s = 25, 26 (`compute/n4g`, `compute/l2box2526`, workflow lemmaT-s25-s26, reviewer agents): TMAX = 4
  transfers (T5, reviewed); TMAX = 3 by h4g (all 55 T sets, 0 extendable leaves for |S cap l| = 2, 3, 4; one program,
  no DRAT). Level 2 with the Lemma T filter and the root bounds x_(10,0,1,3) <= TMAX t3 (s = 25),
  4 x_(10,0,0,4) <= TMAX t4 (s = 26), TMAX = 3, lemma-free, verifier OK: **no item excluded**. Survivors: 6-25-35 348,
  6-25-36 2,000, 6-25-37 2,388, 7-25-35 2,694, 7-25-43 921 (155 violate BB86), 7-26-36 1, 7-26-37 366, 8-26-47
  11,317, 8-26-48 24; level 1 > 240 s for 7-25-36..42, 7-26-38..45, 8-26-39..46. The s = 24 output is byte-identical
  (regression on 7-24-39, 7-24-40). Conclusion: at s = 25, 26 the counting route does not close cases; SAT splits needed.
- **8-26 t4 = 48 excluded** (DRAT): split of 6,600 SAT items (`compute/c826_t48`, NOTE.md §1-§3: P0 of type (5,1,0,8),
  10 lex-min pencils x l1 in {2,3,4} (R4) x 220 Z; side constraints tier A0 only, no level-2 certificate, no Lemma T,
  no BB86; reviewed by two skeptic agents, not refuted). Actions run 47610916472: 24/24 chunks `275 unsat-verified,
  0 not started, 0 models`; all 6,600 items `s UNSATISFIABLE` + drat-trim `s VERIFIED` (solve <= 122 s, check <= 118 s);
  `python3 compute/c826_t48/accept826.py results/q13_826_t48/items_done.txt` -> ACCEPTED.
  **Open in 8-26: t4 = 39..47** (closed on 2026-12-07 by compute/c826_all, below).
- 7-26 t4 = 36: frame-D split `compute/c726_t36` (332,710 items, side constraints from tier 0 and the lemma-free
  level-2 certificate); calibration run 47623016251: 922/922 items UNSAT + VERIFIED (solve 38 s, check 59 s mean;
  `results/q13_726_t36/`). Full run (331,788 more items, ≈ 2,240 job-hours) not dispatched: awaits a decision.
- 8-26, all t4 at once (`compute/c826_all`): the c826_t48 split does not depend on t4 (P0 of type (5,1,0,8) follows
  from v4(P0) = 8 alone); same 6,600 items without --t4/--t3/--v4min (a clause-prefix relaxation of every t4
  sub-case, test826all.py). Locally 8/8 items UNSAT + VERIFIED, ≈ 60 s solve each. Three skeptic agents (programs):
  not refuted, minor fixes applied. Run 47643074726 (chunks = 24): 25/25 jobs, all 6,600 items `s UNSATISFIABLE` + drat-trim
  `s VERIFIED` (accept826all.py ACCEPTED), all 6,600 CNF hashes rebuilt and equal (rehash826all.py); solve mean 82 s,
  check mean 90 s (`results/q13_826_all/`).
- **8-26 closed** (2026-12-07, DRAT, every t4 at once: `compute/c826_all/NOTE.md` §1 and §4).
- 9-29 and 10-32 with the same split (P0 of type (4,1,0,9), 7 lex-min pencils, 4,620 items; resp. (3,1,0,10), 3
  pencils, 1,980 items), no t4 constraint, local measurements 2026-12-06 (1 core, nice 10, not evidence):
  9-29 items 0, 2417, 4000 `s UNSATISFIABLE` with kissat in 825-1,340 s (cadical 2,085 s on item 2417);
  drat-trim ran to completion in 1,417-3,170 s on proofs of 0.84-1.34 GB, but the verdict line was lost in the
  scratch script (CR not stripped; run.sh strips it). Projection for 9-29: ≈ 3,500 core-hours ≈ 900 job-hours
  (4 items per job) ≈ 2 days of the Actions queue. Not prepared, not dispatched: awaits a decision.
  10-32 items 0, 1500: no verdict within 1,800 s.

## 2026-12-09 (night): pruning, cost probe, runs started
- 10-31 closed (above). P0-type pruning and t4 plans (`compute/typeprune`, NOTE §2, §6; three verifier agents + one
  re-run: confirmed) merged; pruned item lists: 2,185,260 → 848,100 items over the 16 open cases (`compute/allt4p`).
- Cost probe (`compute/probe_allt4p/NOTE.md`): `--t4set` gives no speed-up; per-item times: s ≤ 26 cheap
  (6-25 ~85 s, 7-25 54-111 s, 7-26 152-276 s), 7-27 and 8-27/8-28 0.2-1.3 ks, all sampled items of k ≥ 8 with s ≥ 29
  (and 10-32, 10-33, 11-34) time out at 1,800 s.
- `compute/allt4q` (kept types, frame-class lex-leader `--clsvec`, `--drop pt` from `compute/harditems`; review: three
  agents, sound). Full runs dispatched: 9-29 (`compute/c929_q`, 4,620 items, run 48209388076, 120 chunks) and 6-25
  (`compute/c625_q`, 54,780 items, run 48209403040, 240 chunks).
- Lemma T at s = 25, 26 (agent study, scratch only): TMAX = 6 proved by hand at both sizes; with TMAX = 3 (not proved
  to the DRAT standard) every open item of 6-25, 7-25, 7-26 still has exactly confirmed level-2 survivors, so the
  counting route gives nothing there. Only TMAX = 2 (no 3-secant at s = 25 with 3 cube directions) would close 6-25
  and 7-25 t4 = 35, 36; not proved, possibly false. The paper sentence "the natural next step" (Lemma T at s = 25, 26)
  is superseded by this.
- Constructive search (sibling session, branch explore/constructive): no cap-4 blocking set found; best cost 4;
  ~50 random SAT items all UNSAT or timeout.
- Correction to the runs above: the 6-25 allt4q run 48209403040 and the first 9-29 run 48209388076 were cancelled
  (they would have queued ahead of T3); 9-29 re-dispatched as run 48210343286 (120 chunks, `compute/c929_q`).
- 9-29 base calibration (`compute/c929_all`, kept-type-free all-t4 split, run 48169146180, before allt4q): 17 items
  `s UNSATISFIABLE` + drat-trim `s VERIFIED`, mean 2,186 s solve + 3,010 s check per item; the other items of those
  chunks NOT-STARTED (budget). Not evidence for a closure; it calibrates allt4q.

## 2026-12-09 (morning): 6-25 closed by Lemma T with TMAX = 2
- **T3** (`compute/lemmaT25`, README §2, RESULTS.md §1): three triple points on a line l with |S \ l| = 22 are
  impossible for |S| ∈ {24, 25, 26}. 1,711 canonical frames (`canon3.txt`), Actions run 48210142728 (24 jobs, commit
  4106b37): all 1,711 `UNSATISFIABLE` + drat-trim `s VERIFIED` (solve mean 51 s, check mean 42 s); `accept_t3.py`:
  candidates 1711, verified 1711, missing 0, bad 0, cnf hash mismatches 0, **T3 ACCEPTED**
  (`compute/lemmaT25/out/t3_actions_48210142728.txt`, `out/t3_acceptance.txt`). With Lemma T (README §1, by hand):
  **TMAX = 2** on 2-secants (s = 24), 3-secants (s = 25) and 4-secants (s = 26).
- Level 2 with TMAX = 2 (`itemg.py`, lemma-free, exact verifier; `results/counting/lemmaT25/`): 6-25 t4 = 33..37 and
  7-25 t4 = 33..35 have no integer level-1 vector under the root bound x_(10,0,1,3) ≤ 2 t3; 7-25 t4 = 36: 2,848/2,848
  level-2 certificates verified exactly (cert b022406a471302bb, regenerated by a reviewer with the same hash).
- **6-25 closed** (every t4 of its window 33..37). **7-25: t4 = 33..36 excluded; open t4 = 37..43.**
- Review: three reviewer agents (mathematics, code, level 2), all sound; orbit completeness of canon3 re-checked by an
  independent brute force over 3,045,328 frames (`notes/workflow_2026-12-09/T3_review.md`). Cosmetic points (stale
  docstrings, a vacuous assert, the l2bbTg provenance guard) are listed in RESULTS.md §2, §4.
- Reproduction of all level-2 items with TMAX = 2 on Actions (6-25-33..37, 7-25-33..43, 7-26-36..45):
  `compute/lemmaT25/l2act`, run 48218734753 (queued behind 9-29). 7-25-37..43 and 7-26 are also being run locally by
  the lemmaT25 sibling session.
- The c625_q split (54,780 items) is no longer needed.
- Level 2 with TMAX = 2, further items (local; this session and the lemmaT25 sibling session, branch explore/lemmaT25):
  **7-26 t4 = 36 excluded** (1 integer level-1 vector, 1 level-2 certificate verified exactly, cert 825b03d006989999;
  `results/counting/lemmaT25/l2_T2_7-26-36.txt`), so the c726_t36 SAT split is no longer needed. Survivors: 7-25-43
  1 of 630 (cert 504b38f86422e99a; its S-points have v1 ≥ 2, so BB86 does not exclude it), 7-25-42 1,998, 7-26-37
  57; 7-25-37 level 1 too large. Open: 7-25 t4 = 37..43, 7-26 t4 = 37..45.

## 2026-12-09, 08:00 UTC
- 9-29 by the xcc route (branch `xccl-route`, compute/xcc/NOTE.md: xccl LRAT refutation of the direct CNF, checked by
  lrat-check-strict and lrat-trim): run 48253101405 (`compute/x929`, 40 chunks, all 4,620 items) dispatched. The kissat
  run 48210343286 (`compute/c929_q`) was cancelled after 21 of 120 jobs (420 items UNSAT + drat-trim s VERIFIED, kept as
  a cross-check; not a closure).
- D1 / R11d item filter (Lemma R8g, `compute/allt4q/dropd1.py`, branch `d1-drop`): two independent reviews sound;
  solver-time saving from D1 only (−6.1 % for 9-29 and 8-27, −15.8 % for 7-25 with Blokhuis–Brouwer 1986). Not yet used.
- l2act run 48218734753: jobs end "failure" only at the artifact upload (name with '/'); the ITEM lines are in the job logs.
- 09:05 UTC. l2act Actions run 48218734753 (TMAX = 2, lemma-free level 2): every certificate hash equals the local one
  for the 11 items with a local file (6-25-33..37, 7-25-33..36, 7-25-43, 7-26-36), so the 6-25 closure and the 7-25 /
  7-26 exclusions are reproduced on Actions; new: 7-26-38 SURVIVORS (11,745 of 31,578). The 12 jobs still running
  (7-25-37..41, 7-26-39..45) were cancelled to free runners. Lines: `results/counting/lemmaT25/actions_48218734753.txt`.
- x929 (xcc route, run 48253101405): 7 of 40 chunks back, 695 items UNSAT with lrat-check-strict `c VERIFIED` and
  lrat-trim `s VERIFIED`, 0 other verdicts; accept.py --subset on the first 231: CNF rebuilt, 0 mismatches. About 130 s
  search (checkers in parallel) per item. Calibration runs (8 D1-kept items each, 5.5 h cap) queued for 7-25, 7-26,
  8-27, 10-32, 10-33, 11-34 (runs 48258252694 .. 48258298862).
- Lemma T2 (TMAX = 1) probe: would close 7-25 t4 = 37..43 and 7-26 t4 = 36, 37, not 7-26 t4 ≥ 38; 0 of 8 T2 frames
  (of 26) decided in 900 CPU s by CaDiCaL or Kissat (≥ 1,500 core-h estimated): not pursued; 7-25 goes by the xcc route.

## 2026-12-09 (noon): 9-29 closed by the xcc route
- **9-29 closed.** Actions run 48253101405 (`compute/x929`, branch xccl-route merged into dev, 40/40 jobs success): all
  4,620 items of `compute/allt4q/mkcaseq.py 9 29` (items.sha 149700b205897b43) `UNSAT`, lrat-check-strict `c VERIFIED`
  and lrat-trim `s VERIFIED`, 0 other verdicts, 0 model lines. `python3 compute/xcc/accept.py 9 29 <logs>`:
  verified 4,620/4,620, missing 0, bad 0, every CNF rebuilt by dcnf.py with 0 sha mismatches, **ACCEPTED**
  (`results/q13_929/acceptance_xcc.txt`, logs `results/q13_929/xcc_48253101405/`). Split argument:
  `compute/allt4q/NOTE.md` (coverage) + `compute/xcc/NOTE.md` §2 (the direct CNF is a relaxation of each item), §3
  (checkers and guards). Mean per item on Actions: 130 s search, checks streamed in parallel.
- Calibration of the xcc route on the other 15 open cases (8 D1-kept items each, runs 48258252694..48268154382,
  `results/xcc_calibration/`): **120/120 items UNSAT, both checkers VERIFIED**. Mean time per item (s): 7-25 8, 7-26 22,
  8-27 38, 8-28 94, 7-27 95, 7-28 154, 8-29 333, 9-30 350, 8-30 680, 9-31 1,280, 8-31 1,333, 10-32 1,339, 9-32 1,872,
  10-33 2,482, 11-34 3,080. Estimated total for all 15 cases with D1: ≈ 48,000 runner-slot hours (≈ 600 h of wall time
  on 20 four-core runners).
- Closed cases: 6-24, 6-25, 6-27, 7-24, 8-25, 8-26, 9-28, 9-29, 10-31 (9 of 24). Open: the 15 cases above.

## 2026-12-09 (17:15 UTC): 7-25 closed by the xcc route; xccl 1.2; all 15 open cases running
- **7-25 closed.** Actions run 48297263855 (`compute/x725`, xccl 1.0, 16/16 jobs success): all 71,168 items kept by
  D1 (`compute/allt4q/dropd1.py 7 25`; 13,312 of 84,480 dropped, Lemma R8g with m = 2, using Blokhuis–Brouwer 1986)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts. `python3 compute/xcc/accept.py
  7 25 <logs> --drop d1`: verified 71,168/71,168, missing 0, bad 0, every CNF rebuilt by dcnf.py with 0 sha mismatches,
  plan verified, **ACCEPTED** (`results/q13_725/acceptance_xcc.txt`, logs `results/q13_725/xcc_48297263855/`). Split
  argument: `compute/allt4q/NOTE.md` (coverage and the D1 paragraph) + `compute/xcc/NOTE.md` §2, §3.
- xccl 1.2 (7c401a4, `compute/xcc/NOTE.md` §6): about 4.5x faster full checks, adversarially reviewed (GO). Runs not
  yet started were re-dispatched with it; all 15 open cases are now running or queued (runs 48297275457 for 8-27 with
  1.0; 48320935150..48321846345 with 1.2).
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 8-25, 8-26, 9-28, 9-29, 10-31 (10 of 24).

## 2026-12-09 (20:30 UTC): 8-27 and 11-34 closed by the xcc route
- **8-27 closed.** Actions run 48297275457 (`compute/x827`, xccl 1.0, 24/24 chunks success): all 24,180 items kept by
  D1 (1,560 of 25,740 dropped) `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts.
  `python3 compute/xcc/accept.py 8 27 <logs> --drop d1`: verified 24,180/24,180, missing 0, bad 0, every CNF rebuilt by
  dcnf.py with 0 sha mismatches, plan verified, **ACCEPTED** (`results/q13_827/acceptance_xcc.txt`, logs
  `results/q13_827/xcc_48297275457/`).
- **11-34 closed.** Actions run 48320935150 (`compute/x1134`, xccl 1.2, 100/100 chunks success): all 620 items kept by
  D1 (40 of 660 dropped) `UNSAT`, both checkers VERIFIED, 0 other verdicts. `accept.py 11 34 <logs> --drop d1`:
  verified 620/620, missing 0, bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_1134/acceptance_xcc.txt`, logs
  `results/q13_1134/xcc_48320935150/`).
- Split argument for both: `compute/allt4q/NOTE.md` (coverage and the D1 paragraph) + `compute/xcc/NOTE.md` §2, §3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 8-25, 8-26, 8-27, 9-28, 9-29, 10-31, 11-34 (12 of 24).

## 2026-12-09 (22:30 UTC): 10-32 closed by the xcc route; xccl 1.3 and D1o in use
- **10-32 closed.** Actions run 48320949313 (`compute/x1032`, xccl 1.2, 65/65 jobs success): all 1,860 items kept by
  D1 (120 of 1,980 dropped) `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts.
  `python3 compute/xcc/accept.py 10 32 <logs> --drop d1`: verified 1,860/1,860, missing 0, bad 0, 0 sha mismatches,
  **ACCEPTED** (`results/q13_1032/acceptance_xcc.txt`, logs `results/q13_1032/xcc_48320949313/`). Split argument as for 8-27.
- xccl 1.3 (f927c3c) and drop rule D1o (52523d6, `compute/allt4q/dropd1o.py`, pinned key table `d1o_keys.tsv`) adopted after
  adversarial review. The 11 remaining cases were re-dispatched at 21:53 UTC on the D1o+R11d-kept items with xccl 1.3
  (`compute/y<KS>`, runs 48414108194..48414248478; 472,700 items instead of 639,220 under D1); acceptance with
  `--drop d1or11d`.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 8-25, 8-26, 8-27, 9-28, 9-29, 10-31, 10-32, 11-34 (13 of 24).

## 2026-12-10: fixes after the adversarial audit (`notes/research/2026-12-10_q13_audit/report.md`)
- **Window kills archived (audit S1).** 6-24 t4 = 33, 7-24 t4 = 31, 32 and 10-33 t4 = 73: lemma-free level-2
  certificates (`compute/l2cat/l2bb.py` + `verify_l2bb.py`, LEMMAS unset), 1/1, 4/4, 439/439, 6/6, all `CASE IMPOSSIBLE`,
  `unconditional`; files and outputs in `results/counting/l2kills/`. Paper: Proposition prop:l2kills next to Theorem
  poly; the case-table caption and `compute/l2cat/items.py` cite it. 7-24 t4 = 31 no longer depends on Lemma Delta.
- **Lemma T in the paper (audit S1).** Subsection "Cube directions": Lemma T (T1, T2) with proof, the triple-point lemma
  (type (10,1,0,3) / (10,0,1,3), exactly one LI-secant, root bound B4), the corollary n <= 6, Proposition prop:tmax
  (T3: TMAX = 2 at |S| in {24,25,26}; T4-T6: TMAX = 3 at s = 24), and the three-line proof that 6-24 t4 = 36 is
  impossible (>= 60 triple points against 3 t2 = 45). The TMAX = 3 certificate of 6-24-36 (597/597) is now archived:
  `results/counting/lemmaT/certs/l2_6_36_T3.json.gz`, `out_6_36_T3.txt`.
- **xcc route statements (audit S2).** Paper: lex-leader lemma (= harditems Lemma 2.3) with proof; R8g as a map lemma
  (h(N) in N(F*) with Z' = sorted((Z - e)/(v - u)); uniqueness of the normalising map proved, and not needed);
  D1 and D1o as one corollary for any pinned key K_t (one key only, never a union of drop sets, never with --elz); R11d
  as a corollary of the lex-leader lemma (the empty-clause justification of dropd1.py §4 applies only to genh CNFs).
  "What is not machine-checked" now lists Lemmas P, Delta, BB86 and its three uses, Lemma T and its consequences, the
  WLOG frames of T3/T4 (enum3/enum4), R11d, D1/D1o and their implementation, the typeprune claim, the 6-27 t4 = 40
  search programs, and the CI-log trust base. Stale Q1 bullet rewritten.
- **lrat-check-strict heap overflow (audit S3)**: documented in `compute/xcc/NOTE.md` §3 with the argument why it cannot
  affect an accepted item (lrat-trim must also verify; honest lemmas have <= 169 literals and cannot reach it). The
  pinned checker is unchanged.

## Open items from the 2026-12-10 audit
Not done on 2026-12-10, because they need large new runs, a change of a pinned tool, or a human reader.
1. **Theorem.** All 24 cases are closed by computation (the last, 8-30, accepted on 2026-12-12 with `accept.py --drop d1or11d`).
   Before c(PG(2,13)) = 5 is stated as a theorem, the human-review items below (Lemma Delta, Lemma T, the lex-leader and
   D1/D1o/R11d corollaries) remain open.
2. **Human review.** Lemma Delta (needed for 6-23, 7-23, i.e. s >= 24); Lemma T, the triple-point lemma and B4; the
   lex-leader lemma, R8g and the D1/D1o/R11d corollaries (paper, sections on cube directions and on the xcc route).
3. **6-27 t4 = 40 has no DRAT/LRAT certificate** (three exhaustive search programs, 112/112 items). Preferred: run 6-27
   through the all-t4 xcc route (`mkcaseq.py 6 27`, `dropd1o.py`/`accept.py`), which covers every t4 and gives an LRAT
   closure; this is a large run, not started. Until then 6-27 is closed under the weaker standard stated in the paper
   (exact search by at least two independently written programs, said so explicitly), not under the drat-trim rule at
   the top of this file.
4. **CNF-rebuild acceptance of the DRAT routes.**
   - 8-25 primary route (`compute/q13_8_25`, run 47406096813): no script rebuilds all 6,600 CNF hashes; `item.sh` appends
     an unlogged `$EXTRA` to the gen2 flags. Needed: a full rehash script and its output (about 2 CPU-h). (8-25 is also
     closed by the cube-and-conquer route, `check_cnc.py`.)
   - 7-24 t4 = 39 (runs 47541192060, 47559221123): `accept739.py` checks indices and verdicts only; a full rehash of the
     18,480 item CNFs (about 8 CPU-h) and the tier-B certificate (27 MB, sha 73558a2c...) are not archived.
   - 9-28 and 10-31: only the base CNF hashes are rebuilt (`check_base.py`); the 220 leaf CNFs per item (base +
     `units.py`) are bound only by the leaf digest; the shas of `item.sh` and `units.py` are not logged. Needed:
     `check_base.py` rebuilding a sample of leaf CNFs; log both shas in future runs; ENCODING.md §19 written generically
     in k so that it covers 10-31. Also `check_base.py` compares `w[4]` with a prefix-stripped value (duplicate test).
5. **Large level-2 certificates not archived** (30-173 MB each): 7-24 t4 = 35, 36, 37, 38, 40 and 6-25 t4 = 33..37 have
   ITEM lines with hashes only. Needed: publish them, or put the regeneration commands with the expected hashes in the
   paper (the audit regenerated 7-24-35, 7-24-38, 7-24-40, 6-25-33..37 with identical hashes); archive the SURV line
   of the 7-24-38 survivor (now only prose in `compute/c724_l2box/README.md`); add a `v1 >= 2q+1-s` option to the
   verifier so that 7-24-38 ends in CASE IMPOSSIBLE mechanically.
6. **TMAX = 2 route for 6-24 and 7-24** (audit S2 opportunity): run `compute/lemmaT25/itemg.py` with TMAX = 2 on 6-24
   (t4 = 33, 35, 36) and 7-24 (t4 = 31..40), archive, and make it the primary route (it removes BB86, T4-T6 and the
   18,480-item SAT split of 7-24 t4 = 39 from these closures). Not run on 2026-12-10.
7. **Pinned tools (S3), deferred so that no pinned file changes:** fix `lrat-check-strict` (grow the table in a loop,
   reject duplicate literals and lemmas longer than nVar, ASan test in `test_xcc.py`); pin the shas of `dropd1o.py`
   (e86e8c735c11fb35), `dropd1.py` (92da09561674a3ef) and `mkcaseq.py` (f40d9ff35ae7fa22) in `accept.py` and refuse a
   mismatch; give `accept.py --subset` a distinct exit code; assert a single `--drop` per case; log the drat-trim commit
   in the DRAT routes and re-check a sample of DRAT proofs with a second checker; reword the TOCTOU sentence of
   `compute/xcc/NOTE.md` §3 ("cannot alter the CNF ... without being detected"); record the commands of the plan
   certificates of 7-27 and 8-29.
8. **Docstrings of pinned files** (not edited; the paper is the reference version): `dropd1.py` §2 cites the uniqueness
   of the normalising map from ENCODING.md §12.1, which shows existence only (the paper proves uniqueness and shows it is
   not needed); `dropd1.py` §4 justifies R11d by the empty clause of the `--clsvec` CNF, which the direct CNF of the xcc
   route does not contain (paper: corollary of the lex-leader lemma); `dropd1.py` §1, `dropd1o.py` §1 and
   harditems Lemma 2.3 say "steps 3-6 fix every line through P0" (step 5 does not; not used by the paper's proof).
9. **Nits (S4).** `verify_certs.py` and `mycheck.py` do not assert z = 0 when k = None (`verify_o.py` does); Lemma Delta
   (ii): spell out the total-degree argument and pi(b - aY, Y) != 0; Lemma P: add the hypothesis s >= p + 1; 7-22: "no
   Farkas certificate" holds at level one only (Delta_1 also excludes it); the bound s <= 1 + 3k + 2(q - k) is not sharp;
   "type forced" in harditems l.18 holds for single-type cases only; xccl 1.3 is described in the paper, the NOTE samples
   one full UP-implication check; NOTE "minimality dropped": say "beyond the tangents at P0 and Q1";
   `results/q13_825/README.md` still says "under review"; the 2026-12-05 entry of this file says TMAX 4 for 7-24/33, the
   certificate uses TMAX = 5; `results/test_sets/q7_cap4_k*_s*.txt` are not minimal; `cnf4.py` cites a README that does
   not exist.

## 2026-12-10 (03:50 UTC): 7-26 closed by the xcc route (xccl 1.3, D1o)
- **7-26 closed.** Actions run 48425434935 (`compute/y726`, xccl 1.3, all jobs success): all 95,440 items kept by
  D1o+R11d (41,840 of 137,280 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16 17a251b6c22c0e3d)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts.
  `python3 compute/xcc/accept.py 7 26 <logs> --drop d1or11d`: plan verified, verified 95,440/95,440, missing 0, bad 0,
  0 sha mismatches, **ACCEPTED** (`results/q13_726/acceptance_xcc.txt`, logs `results/q13_726/xcc_48425434935/`).
  Split argument: `compute/allt4q/NOTE.md` (coverage, D1o paragraph) + `compute/xcc/NOTE.md` section 2, 3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 7-26, 8-25, 8-26, 8-27, 9-28, 9-29, 10-31, 10-32, 11-34 (14 of 24).

## 2026-12-10 (04:50 UTC): 9-30 closed by the xcc route (xccl 1.3, D1o)
- **9-30 closed.** Actions run 48425447829 (`compute/y930`, xccl 1.3, all jobs success): all 8,620 items kept by
  D1o+R11d (3,920 of 12,540 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16 17a251b6c22c0e3d)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts.
  `python3 compute/xcc/accept.py 9 30 <logs> --drop d1or11d`: plan verified (t4 = 53..66), verified 8,620/8,620, missing 0,
  bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_930/acceptance_xcc.txt`, logs `results/q13_930/xcc_48425447829/`).
  Split argument: `compute/allt4q/NOTE.md` (coverage, D1o paragraph) + `compute/xcc/NOTE.md` section 2, 3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 7-26, 8-25, 8-26, 8-27, 9-28, 9-29, 9-30, 10-31, 10-32, 11-34 (15 of 24).

## 2026-12-10 (07:00 UTC): 8-28 and 10-33 closed by the xcc route (xccl 1.3, D1o)
- **8-28 closed.** Actions run 48425459836 (`compute/y828`, xccl 1.3, all jobs success): all 33,920 items kept by
  D1o+R11d (14,920 of 48,840 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16 17a251b6c22c0e3d)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts.
  `python3 compute/xcc/accept.py 8 28 <logs> --drop d1or11d`: plan verified (spectra t4 = 43..56), verified 33,920/33,920, missing 0,
  bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_828/acceptance_xcc.txt`, logs `results/q13_828/xcc_48425459836/`).
- **10-33 closed.** Actions run 48425474078 (`compute/y1033`, xccl 1.3, all jobs success): all 1,380 items kept by
  D1o+R11d (600 of 1,980 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16 17a251b6c22c0e3d)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts.
  `python3 compute/xcc/accept.py 10 33 <logs> --drop d1or11d`: plan verified (spectra t4 = 73..82), verified 1,380/1,380, missing 0,
  bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_1033/acceptance_xcc.txt`, logs `results/q13_1033/xcc_48425474078/`).
  Split argument: `compute/allt4q/NOTE.md` (coverage, D1o paragraph) + `compute/xcc/NOTE.md` section 2, 3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 7-26, 8-25, 8-26, 8-27, 8-28, 9-28, 9-29, 9-30, 10-31, 10-32, 10-33, 11-34 (17 of 24).

## 2026-12-10 (09:05 UTC): 7-28 closed by the xcc route (xccl 1.3, D1o)
- **7-28 closed.** Actions run 48425487538 (`compute/y728`, xccl 1.3, all jobs success): all 28,280 items kept by
  D1o+R11d (12,640 of 40,920 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16 17a251b6c22c0e3d)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts.
  `python3 compute/xcc/accept.py 7 28 <logs> --drop d1or11d`: plan verified (spectra t4 = 43..49), verified 28,280/28,280,
  missing 0, bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_728/acceptance_xcc.txt`, logs `results/q13_728/xcc_48425487538/`).
  Split argument: `compute/allt4q/NOTE.md` (coverage, D1o paragraph) + `compute/xcc/NOTE.md` section 2, 3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 7-26, 7-28, 8-25, 8-26, 8-27, 8-28, 9-28, 9-29, 9-30, 10-31, 10-32, 10-33, 11-34 (18 of 24).

## 2026-12-10 (13:15 UTC): 9-32 closed by the xcc route (xccl 1.3, D1o)
- **9-32 closed.** Actions run 48425500294 (`compute/y932`, xccl 1.3, all jobs success): all 5,520 items kept by
  D1o+R11d (2,400 of 7,920 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16 17a251b6c22c0e3d)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts.
  `python3 compute/xcc/accept.py 9 32 <logs> --drop d1or11d`: plan verified (spectra t4 = 66..72), verified 5,520/5,520,
  missing 0, bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_932/acceptance_xcc.txt`, logs `results/q13_932/xcc_48425500294/`).
  Split argument: `compute/allt4q/NOTE.md` (coverage, D1o paragraph) + `compute/xcc/NOTE.md` section 2, 3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 7-26, 7-28, 8-25, 8-26, 8-27, 8-28, 9-28, 9-29, 9-30, 9-32, 10-31, 10-32, 10-33, 11-34 (19 of 24).

## 2026-12-10 (23:10 UTC): 7-27 closed by the xcc route (xccl 1.3, D1o)
- **7-27 closed.** Actions run 48425514246 (`compute/y727`, xccl 1.3, all jobs success): all 179,960 items kept by
  D1o+R11d (78,760 of 258,720 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16 17a251b6c22c0e3d)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts.
  `python3 compute/xcc/accept.py 7 27 <logs> --drop d1or11d`: plan verified (spectra t4 = 39..47), verified 179,960/179,960,
  missing 0, bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_727/acceptance_xcc.txt`, logs `results/q13_727/xcc_48425514246/`).
  Split argument: `compute/allt4q/NOTE.md` (coverage, D1o paragraph) + `compute/xcc/NOTE.md` section 2, 3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 7-26, 7-27, 7-28, 8-25, 8-26, 8-27, 8-28, 9-28, 9-29, 9-30, 9-32, 10-31, 10-32, 10-33, 11-34 (20 of 24).

## 2026-12-11 (12:25 UTC): 9-31 closed by the xcc route (xccl 1.3, D1o)
- **9-31 closed.** Actions runs 48425527450 (63 chunks; 24 chunks cancelled by GitHub's 24 h queue limit, never started)
  and 48702702722 (those 24 chunks, `only=55,64-86`, same code), `compute/y931`, xccl 1.3: all 14,260 items kept by
  D1o+R11d (6,200 of 20,460 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16 17a251b6c22c0e3d)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts.
  `python3 compute/xcc/accept.py 9 31 <logs> --drop d1or11d`: plan verified (spectra t4 = 59..69), verified 14,260/14,260,
  missing 0, bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_931/acceptance_xcc.txt`, logs
  `results/q13_931/xcc_48425527450/`, `results/q13_931/xcc_48702702722/`).
  Split argument: `compute/allt4q/NOTE.md` (coverage, D1o paragraph) + `compute/xcc/NOTE.md` section 2, 3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 7-26, 7-27, 7-28, 8-25, 8-26, 8-27, 8-28, 9-28, 9-29, 9-30, 9-31, 9-32, 10-31, 10-32, 10-33, 11-34 (21 of 24).

## 2026-12-11 (20:40 UTC): 8-29 closed by the xcc route (xccl 1.3, D1o)
- **8-29 closed.** Actions runs 48742847970 (chunks 0..41) and 48780365436 (chunks 42..82), `compute/y829`, xccl 1.3;
  the first run 48425540705 was cancelled by GitHub's 24 h queue limit before any job started. All 52,080 items kept by
  D1o+R11d (23,160 of 75,240 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16 17a251b6c22c0e3d)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts, 0 duplicate item indices.
  `python3 compute/xcc/accept.py 8 29 <logs> --drop d1or11d`: plan verified (spectra t4 = 48..58), verified 52,080/52,080,
  missing 0, bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_829/acceptance_xcc.txt`, logs
  `results/q13_829/xcc_48742847970/`, `results/q13_829/xcc_48780365436/`).
  Split argument: `compute/allt4q/NOTE.md` (coverage, D1o paragraph) + `compute/xcc/NOTE.md` section 2, 3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 7-26, 7-27, 7-28, 8-25, 8-26, 8-27, 8-28, 8-29, 9-28, 9-29, 9-30, 9-31, 9-32, 10-31, 10-32, 10-33, 11-34 (22 of 24).
- Open: 8-30 (not yet re-dispatched), 8-31 (run 48835383528, chunks 0..44, running).

## 2026-12-12 (05:00 UTC): 8-31 closed by the xcc route (xccl 1.3, D1o)
- **8-31 closed.** Actions runs 48835383528 (chunks 0..44) and 48880495418 (chunks 45..89), `compute/y831`, xccl 1.3;
  the first run 48425553111 was cancelled by GitHub's 24 h queue limit before any job started. All 14,140 items kept by
  D1o+R11d (6,320 of 20,460 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16 17a251b6c22c0e3d)
  `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts, 0 duplicate item indices.
  `python3 compute/xcc/accept.py 8 31 <logs> --drop d1or11d`: plan verified (spectra t4 = 59..62), verified 14,140/14,140,
  missing 0, bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_831/acceptance_xcc.txt`, logs
  `results/q13_831/xcc_48835383528/`, `results/q13_831/xcc_48880495418/`).
  Split argument: `compute/allt4q/NOTE.md` (coverage, D1o paragraph) + `compute/xcc/NOTE.md` section 2, 3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 7-26, 7-27, 7-28, 8-25, 8-26, 8-27, 8-28, 8-29, 8-31, 9-28, 9-29, 9-30, 9-31, 9-32, 10-31, 10-32, 10-33, 11-34 (23 of 24).
- Open: 8-30 (run 48914447463, chunks 0..41 of 126, running; chunks 42..125 to follow).

## 2026-12-12 (17:12 UTC): 8-30 closed by the xcc route (xccl 1.3, D1o)
- **8-30 closed.** Actions runs 48914447463 (chunks 0..41), 48938198124 (chunks 42..83) and 48960238666 (chunks 84..125),
  `compute/y830`, xccl 1.3; the first run 48425567189 was cancelled by GitHub's 24 h queue limit before any job started.
  All 39,100 items kept by D1o+R11d (17,000 of 56,100 dropped by `dropd1o.py`, sha16 e86e8c735c11fb35, key table sha16
  17a251b6c22c0e3d) `UNSAT`, lrat-check-strict `c VERIFIED` and lrat-trim `s VERIFIED`, 0 other verdicts, 0 duplicate item
  indices (126 logs).
  `python3 compute/xcc/accept.py 8 30 <logs> --drop d1or11d`: plan verified (spectra t4 = 53..60), verified 39,100/39,100,
  missing 0, bad 0, 0 sha mismatches, **ACCEPTED** (`results/q13_830/acceptance_xcc.txt`, logs
  `results/q13_830/xcc_48914447463/`, `results/q13_830/xcc_48938198124/`, `results/q13_830/xcc_48960238666/`).
  Split argument: `compute/allt4q/NOTE.md` (coverage, D1o paragraph) + `compute/xcc/NOTE.md` section 2, 3.
- Closed cases: 6-24, 6-25, 6-27, 7-24, 7-25, 7-26, 7-27, 7-28, 8-25, 8-26, 8-27, 8-28, 8-29, 8-30, 8-31, 9-28, 9-29, 9-30, 9-31, 9-32, 10-31, 10-32, 10-33, 11-34 (24 of 24).
- Open: none. The human-review items of "Open items from the 2026-12-10 audit" remain.
