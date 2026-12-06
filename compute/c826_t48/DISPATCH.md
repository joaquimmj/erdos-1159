# compute/c826_t48: q=13 case 8-26, t4 = 48 only (NOTE.md) -- dispatched 2026-12-06 (all 6,600 items, chunks=24)

- name `c826_t48`, tools `yes` (kissat + drat-trim; cadical with SOLVER=cadical).
- items: 6,600 = 10 canonical P0-pencils (reps.txt, P0 of type (5,1,0,8)) x l1 = t in {2,3,4} (Lemma R4) x 220 sets
  Z = S ∩ L2 \ {P0}. idx = ((rep-1)*3 + pos(t in (2,3,4)))*220 + pos(Z in itertools.combinations(range(1,13),3)).
- side constraints: only `--t3 0 --v4min 6 --p0type 5,1,0` (spectrum and per-point arithmetic, tier A0 of NOTE.md §1);
  no level-2 certificate, no Lemma T, no Blokhuis-Brouwer bound is used.
- measured locally (this machine, 1 core per item, nice 10, kissat 4.0.4 + drat-trim; CALIBRATION.tsv): see NOTE.md §5.
  c724_t39 ran 1.45x-1.6x slower per item on Actions than locally (c724_t40 run 47438316447: 1.45x; c724_t39 run
  47541192060: 32.1 s vs 20.3 s, 1.58x). Estimate (extrapolation, not a bound): NOTE.md §6.
- calibration first: chunks=2 with the committed todo.txt (`0-219 4620-4839`: two full (rep,t) groups, rep 1 t = 2 and
  rep 8 t = 2; 440 items, 220 per job, ~2.3-2.5 h per job at PAR=4 if the local ratio holds).
- full run: todo.txt = the 6,160 items not in the calibration (`220-4619 4840-6599`), chunks=20 (308 items per chunk,
  ~3.2-3.5 h at PAR=4 if the calibration matches), one wave of 20 jobs. BUDGET=17000 s: no item starts after 4.7 h.
  Re-run NOT-STARTED / NO VERDICT items through todo.txt (indices or ranges a-b) with the same chunks value.
- output: `ITEM idx rep l1 Z verdict drat solve_s check_s sha_cnf16 sha_proof16`, `MODEL idx <points>` on SAT, and
  `summary chunk i: ...`. Closed = `s UNSATISFIABLE` + `s VERIFIED` for all 6,600 items
  (`python3 compute/c826_t48/accept826.py <ITEM files>`; a MODEL line passing src/verify.py would be a cap-4 set).
- scope: only t4 = 48 of case 8-26; soundness of the side constraints and of the split: NOTE.md §1-§3.

## 2026-12-06
- Reviewed by two skeptic agents (programs, not human referees): not refuted. One minor finding: accept826.py
  counted a NO VERDICT line plus its re-run as a duplicate; it now skips `s NO VERDICT` / `s UNKNOWN` lines
  (fail-safe: the item stays missing unless a re-run is UNSAT + VERIFIED).
- Separate calibration skipped: 30 items are DRAT-verified locally and the Actions/local ratio is known from c724.
  todo.txt = `0-6599`, chunks=24 (275 items per job, est. ~3 h per job at PAR=4).
- Run 47610916472: 24/24 jobs, 6,600/6,600 items UNSAT + VERIFIED, accept826.py ACCEPTED. Case closed (NOTE.md §7).
