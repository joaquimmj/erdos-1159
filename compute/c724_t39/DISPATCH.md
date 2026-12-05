# compute/c724_t39: q=13 case 7-24, t4 = 39 only (NOTE.md) -- dispatched 2026-12-05

- name `c724_t39`, tools `yes` (kissat + drat-trim; cadical with SOLVER=cadical).
- items: 18,480 = 14 canonical P0-pencils (reps.txt, P0 of type (6,0,1,7)) x l1 in {2,3,4,5,6,12} x 220 sets
  Z = S ∩ L2 \ {P0}. idx = ((rep-1)*6 + pos(l1))*220 + pos(Z in itertools.combinations(range(1,13),3)).
- measured locally (this machine, 1 core per item, kissat 4.0.4 + drat-trim): 20 of 20 items UNSAT, s VERIFIED (all 14
  pencils, all six l1; CALIBRATION.tsv): solve 12 s + check 8 s on average, max 26 s, ~20 s per item with generation.
  c724_t40 ran 1.45x slower per item on Actions than locally (run 47438316447: 27 + 21 s vs 18 + 15 s). Estimate
  (extrapolation, not a bound): 18,480 x 29 s ≈ 150 runner core-hours ≈ 37 job-hours at PAR=4.
- calibration first: chunks=1 with the committed todo.txt (`0-219 9240-9459`: two full (rep,l1) groups, rep 1 l1 = 2 and
  rep 8 l1 = 2; 440 items, ~55 min at PAR=4).
- full run: delete todo.txt, chunks=16 (1,155 items per chunk, ~2.3 h at PAR=4 if the calibration matches), e.g. two
  waves of 8 (`only` = 0..7, 8..15). BUDGET=17000 s: no item starts after 4.7 h. Re-run NOT-STARTED / NO VERDICT items
  through todo.txt (indices or ranges a-b) with the same chunks value.
- output: `ITEM idx rep l1 Z verdict drat solve_s check_s sha_cnf16 sha_proof16`, `MODEL idx <points>` on SAT, and
  `summary chunk i: ...`. Closed = `s UNSATISFIABLE` + `s VERIFIED` for all 18,480 items (a MODEL line passing
  src/verify.py would be a cap-4 set).
- scope: only t4 = 39 of case 7-24; soundness of the side constraints is NOTE.md §1-§3 (uses TMAX = 3 = T4, the
  verified level-2 certificates of 7-24-39, and the Blokhuis-Brouwer bound).

## Runs
- calibration run 47541192060 (chunks=1, todo `0-219 9240-9459`): 440/440 items `s UNSATISFIABLE` + `s VERIFIED`, 440
  distinct indices; Actions: solve 18.6 s + check 13.5 s per item on average, max 44 s; 1 h 3 min for the job.
  Lines in results/q13_724_t39/items_done.txt.
- full run: todo.txt = `220-9239 9460-18479` (the 18,040 items not in the calibration), chunks=16 (1,127-1,128 items per
  chunk, ~2.5 h at PAR=4). Run 47559221123: 16/16 chunks `0 not started, 0 models`, 18,040 items UNSAT + VERIFIED
  (2 h 13 min to 2 h 35 min per chunk). Merged with the calibration: `accept739.py` ACCEPTED, 18,480/18,480.
