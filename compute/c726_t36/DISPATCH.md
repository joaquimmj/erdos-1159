# compute/c726_t36: q=13 case 7-26, t4 = 36 only (NOTE.md) -- prepared 2026-12-06; calibration dispatched 2026-12-06 (chunks=2, committed todo.txt); full run awaits a decision (≈2,000-2,300 job-hours)

- name `c726_t36`, tools `yes` (kissat + drat-trim; cadical with SOLVER=cadical).
- items: 332,710 canonical leaves of frame D (NOTE.md §2), one per line of `leaves726.txt.gz` ('lam Zinf Z0 Z1');
  idx = line number - 1. run.sh refuses a leaves file whose decompressed sha256 prefix is not 7445351fdd85004a.
- measured locally (1 core per item, PAR=2, kissat 4.0.4 + drat-trim): 25 of 25 items UNSAT, s VERIFIED (CALIBRATION.tsv):
  solve 27 s + check 34 s on average, max 88 s, generation 0.6 s. Estimate (extrapolation, not a bound): × 1.45-1.58 on
  Actions ≈ 90-98 s per item per core ≈ 8,300-9,100 runner core-hours ≈ 2,100-2,300 job-hours at PAR=4.
- calibration first: chunks=2 with the committed todo.txt (922 items: 0-299, 166000-166299, 332410-332709 and the 22
  other locally calibrated indices; ≈ 461 items per chunk, ≈ 3 h at PAR=4 if the estimate holds). Compare the per-item
  times with CALIBRATION.tsv before going on.
- full run: todo.txt = the complement of the calibration indices (or delete todo.txt and accept 922 repeats), chunks=500
  (≈ 665 items per chunk, ≈ 4.2-4.5 h at PAR=4), dispatched 20 at a time with `only` (25 waves). BUDGET=17000 s: no item
  starts after 4.7 h. Re-run NOT-STARTED / NO VERDICT items through todo.txt with the same chunks value.
- output: `ITEM idx lam Zinf Z0 Z1 verdict drat solve_s check_s sha_cnf16 sha_proof16`, `MODEL idx <points>` on SAT, and
  `summary chunk i: ...`. Closed = `s UNSATISFIABLE` + `s VERIFIED` for all 332,710 items, checked by
  `python3 compute/c726_t36/accept726.py <ITEM lines>` (a MODEL line passing src/verify.py would be a cap-4 set).
- scope: only t4 = 36 of case 7-26; soundness of the side constraints is NOTE.md §1-§3 (tier 0, tier A, and the
  lemma-free level-2 survivors B0; no Lemma T, no BB86 beyond the trivial v1 >= 1). Not reviewed yet.

2026-12-06, local check: dropping S-type (2,1,9,2) from --stypes (justified only by Lemma T with TMAX = 4) gives no speed-up
on the 4 slowest calibration items (kissat -n solve: 34.8/35.0/36.4/34.2 s baseline vs 32.4/33.0/45.4/35.9 s). Not used.
- calibration result (2026-12-07): run 47623016251, 2/2 chunks, 922/922 items `s UNSATISFIABLE` + `s VERIFIED`, no
  duplicate, none missing, (lam, Zinf, Z0, Z1) equal to leaves726.txt.gz; solve mean 38.2 s (median 37, max 94), check
  mean 58.5 s (median 59, max 116); the 25 items also run locally have equal CNF hashes. Projection for the 331,788
  other items: ≈ 97 s per item ≈ 8,900 core-hours ≈ 2,240 job-hours at PAR=4 (≈ 4.7 days at 20 concurrent jobs).
  Calibration items are evidence for those 922 indices only (accept726.py needs all 332,710, deduplicated).
