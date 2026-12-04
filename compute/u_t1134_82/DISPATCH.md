# compute/u_t1134_82: case 11-34, t4 = 82 of PG(2,13), typed CNF in the triangle frame 
- **2026-12-04, calibration:** chunks 0 and 1 (48 items) gave no verdict for any item within 2,400 s (run 47364864857). The remaining chunks were not dispatched.

- name: `u_t1134_82`
- chunks: 20 (items are interleaved, so any subset of chunks samples every (a,b) class)
- expected hours: unknown, up to 5.5 h per chunk (budget-limited). Calibration: locally (load 10-12) one item gave no verdict in ~7 CPU min (kissat and cadical);
  suggested: first dispatch `only=0,1` as a calibration, then the rest.
- what it does: 462 items 'a,b,c,d' (items.py); each builds the CNF (g11_34_82.py + typed.py, needs src/gen_cube.py),
  runs kissat with a DRAT proof (KL=2400 s), and drat-trim (DL=2400 s) if UNSAT. 4 items in parallel (PAR=4).
  No item is started after BUDGET=16000 s.
- output: one line per item in the job log and out/result_<chunk>.txt:
  `ITEM a,b,c,d UNSAT-VERIFIED kissat=..s drat=..s cnf=<sha256/16> proof=<sha256/16> drat-trim: s VERIFIED`
  or `NO-VERDICT`, `NOT-STARTED (budget)`, `UNSAT-UNCHECKED(...)` (does NOT count), `SAT ... verify.py: ...`
  (a SAT line counts only if src/verify.py accepts out/SAT_*.txt; it would be a cap-4 set of PG(2,13)).
  Last line: `summary chunk i: ...`.
- reading results: t4 = 82 of case 11-34 is excluded iff all 462 items are UNSAT-VERIFIED. Reruns: put the missing
  items (one per line) into compute/u_t1134_82/todo.txt; the chunk split stays the same (same `chunks` value!).
- mathematics: NOTE.md of the q=13 notes, section 3 (types, triangle lemma, frame, 21 x 66 split, cube condition 3.5).
  Checks to run once in the repo before trusting a verdict: `python3 verify_l2bb.py certs/p13_k11_s34_t82.json`
  (level-2 verifier and certificate, not yet in the repository), `python3 check_1134.py`, `python3 test_segre.py`, `python3 test_typed.py`.
- risk: items may simply time out (typed counters are weak for CDCL); then the result is a calibration only.
