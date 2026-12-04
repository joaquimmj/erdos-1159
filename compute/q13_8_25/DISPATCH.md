# compute/q13_8_25: case (k, s) = (8, 25) of PG(2,13), cap 4, split (t, K) x Z, DRAT-checked

- name: `q13_8_25`, chunks: **20**, tools: yes. Expected: ~0.5-1 h per chunk (6,600 items, ~330 per chunk, 4 in
  parallel; local calibration on a loaded shared core: 19 items, 4-11 s CaDiCaL + 4-10 s drat-trim each, all
  `s VERIFIED`; see `NOTE.md` and the end of this file).
- what it does: `items.py` lists 6,600 items `k-s-t-M-Z` = 3 values of t (R4) x 10 canonical K (R5) x 220 3-sets Z
  (= S ∩ L2 \ {P0}); item i goes to chunk i mod chunks. `item.sh` builds the CNF
  `gen2.py 13 8 25 --drop pt,t4 --l1 t --p0 M --size2 --l2 Z --elz` (needs src/gen_cube.py, sha256 df71d9b2...,
  printed in the log), runs CaDiCaL with a DRAT proof (SL=1200 s), and drat-trim (DL=1800 s) if UNSAT.
  PAR=4 items at a time, no item starts after BUDGET=19000 s.
- output (job log and out/result_<chunk>.txt), one line per item:
  `ITEM <item> UNSAT-VERIFIED cadical=..s drat=..s cnf=<sha256/16> proof=<sha256/16> drat-trim: s VERIFIED`, or
  `NO-VERDICT`, `NOT-STARTED (budget)`, `UNSAT-UNCHECKED(...)` (does NOT count), or
  `SAT ... verify.py: OK` (counts only with src/verify.py OK on out/SAT_<item>.txt: a cap-4 set of PG(2,13); keep the
  artifact). Last line: `summary chunk i: ...`.
- reading: case 8-25 is excluded iff all 6,600 items are UNSAT-VERIFIED (count `grep -c UNSAT-VERIFIED` over the 20
  logs = 6600, and `python3 items.py all` gives the item list to diff against). Missing items: put them into
  `compute/q13_8_25/todo.txt` (one per line) and rerun with the same chunks=20.
- mathematics: `NOTE.md` §1 (R4: t ∈ {3,2,4} up to the anharmonic group; R5: K canonical under re-choice of L1, L2;
  R8 `--elz`; R9 `--size2`; `--l2 Z` = ENCODING.md §10) and the exhaustiveness test `test_G.py` (output
  `test_G.out`: Klein's q=11 set and four PG(2,7) sets, every flag (P0, L0) has a canonical normal form, all sampled
  canonical forms satisfy the CNF with exactly these flags; negative control for --elz). `--drop pt,t4`: ENCODING.md §6.
