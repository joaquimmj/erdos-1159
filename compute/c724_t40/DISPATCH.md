# compute/c724_t40: q=13 case 7-24, t4 = 40 only (NOTE724.md)

- name `c724_t40`, tools `yes` (kissat + drat-trim; cadical with SOLVER=cadical).
- items: 50,160 = 38 canonical P0-pencils (reps.txt) x l1 in {2,3,4,5,6,12} x 220 sets Z = S ∩ L2 \ {P0}.
  idx = ((rep-1)*6 + pos(l1))*220 + pos(Z in itertools.combinations(range(1,13),3)).
- measured locally (shared machine, 1 core): kissat ~18 s solve + ~15 s drat-trim per item (12 items, 10 pencils), cadical ~29 + 17 s
  (10 items). All 20 sampled items closed (s VERIFIED). Extrapolation: ~460 core-hours with kissat.
- calibration first: chunks=1 with todo.txt = `0-439` (two full (rep,l1) groups, 440 items, ~1 h at PAR=4).
- full run: chunks=40 (~1,254 items, ~2.9 h per chunk at PAR=4 if a runner core matches this machine; margin for slower
  runners), dispatched in two waves of 20 (`only` = 0..19, then 20..39);
  BUDGET=17000 s guarantees that no item starts late enough to break the 355-min job limit. Re-run the NOT-STARTED and
  NO VERDICT items via todo.txt (indices or ranges a-b) with the same chunks value.
- output: `ITEM idx rep l1 Z verdict drat solve_s check_s sha_cnf16 sha_proof16`, `MODEL idx <points>` on SAT, and
  `summary chunk i: ...`. Closed = `s UNSATISFIABLE` + `s VERIFIED`.
- scope: only t4 = 40; the t4 values 33, 35-39 of case 7-24 are not covered.
