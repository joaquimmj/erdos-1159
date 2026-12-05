# compute/q13_10_31_lx: case (k, s) = (10, 31) of PG(2,13), cap 4, split (t, K) x Z x Zm, every leaf DRAT-checked

Copy of compute/q13_9_28_lx; only cases.txt (`10 31`), this file and the sample list of test_units.py differ
(gen2.py, item.sh, run.sh, items.py, units.py, pgl.py, test_G.py are byte-identical; nothing in them depends on k).

- name: `q13_10_31_lx`, chunks: **198** (10 Z-items = 2,200 leaves per chunk). Dispatch `only=0,1` first as a
  calibration, then batches of 20. If the calibration chunks take < 1.2 h, re-dispatch the rest with fewer chunks
  (put the missing items in todo.txt; run.sh filters any chunk count by it).
- size: 1,980 Z-items (items.py: 3 t x 3 canonical K x 220 Z; K = {0,1} u M, M in
  {2.3.4.5.6.7.8.9, 2.3.4.5.6.7.8.10, 2.3.4.5.6.7.9.10}), 220 leaves each (Zm = S ∩ {y = 2x} \ {P0}; m = min M = 2
  for all three K): 435,600 leaves.
- expected (local sample 2026-12-05, 24 leaves over 12 Z-items, all UNSAT, all drat-trim s VERIFIED): CaDiCaL
  1.8-9.8 s (mean 5.0) + drat-trim 1.7-9.7 s (mean 4.6) per leaf on a shared core; a same-stream comparison gives
  10-31 leaf ≈ 10x a 9-28 leaf. 9-28 on Actions: 1.35-2.0 s per leaf-core. Projection: 8-17 s per leaf-core on a
  runner, ~1,000-2,000 core-h in all, i.e. 250-500 runner-hours (4 vCPU); 10 Z-items per chunk ≈ 1.0-2.6 h
  (central ~1.7 h); ~10 rounds of 20 jobs.
- leaf CNF: `gen2.py 13 10 31 --drop pt,t4 --l1 t --p0 M --size2 --l2 Z --elz` + the 13 unit clauses of
  `units.py 2 Zm` (= `--lx 2:Zm`, test_units.py on 9 leaves of 10-31). SL=300 s per leaf (max CaDiCaL time seen 14.7 s), DL=600 s.
- output and reading: as compute/q13_9_28_lx. Case 10-31 is excluded iff all 1,980 Z-items print
  `UNSAT-VERIFIED leaves=220/220` (diff against `PYTHONPATH=src python3 compute/q13_10_31_lx/items.py all`).
- mathematics: compute/q13_9_28_lx/NOTE.md §1 = ENCODING.md §12 (R4, R5, R8, R9, --lx; none uses k beyond K = {0,1} u M
  and the count s − 1 − 3k = 0 of R9) and test_G.py.
- option R11 (NOTE_tight.md §4, new, needs review first): use `r11.py` and the item.sh of `q13_11_34_lx` (cases.txt
  `10 31`). Paired local test on 8 leaves of t = 2 / t = 4 items: 14.8 → 8.0, 14.3 → 0.1, 9.8 → 5.5, 6.7 → 0.3 s (t = 2),
  5.1 → 0.2, 20.3 → 0.1, 4.6 → 0.3, 16.8 → 0.1 s (t = 4), all UNSAT VERIFIED; t = 3 unchanged. Projection with R11:
  ~580 local core-h instead of ~1,200 (≈ 380-580 runner core-h), ~60 chunks of 33 Z-items instead of 198 of 10.
