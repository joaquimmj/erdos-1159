# compute/q13_9_28_lx: case (k, s) = (9, 28) of PG(2,13), cap 4, split (t, K) x Z x Zm, every leaf DRAT-checked

- name: `q13_9_28_lx`, chunks: **80**, tools: yes. Dispatch in batches of 20 (`only=0,...,19`, then `20,...,39`, ...).
  Suggested first: `only=0,1` as a calibration (both logs end with a summary line; compare the per-leaf times).
- size: 4620 Z-items (items.py: 3 t x canonical K x 220 Z), each split into 220 leaves Zm = S ∩ {y = m x} \ {P0},
  m = min M; 1016400 leaves in all. Item i goes to chunk i mod chunks (~58 Z-items per chunk).
- expected: local calibration (shared core, nice 10) ~2.5-4 s per leaf (CaDiCaL + drat-trim), i.e. ~900-1,300 CPU-h in all,
  ~3.5-4.5 h per chunk with 4 items in parallel. No Z-item starts after BUDGET s (run.sh); unstarted ones print
  `NOT-STARTED (budget)`.
- leaf CNF: `gen2.py 13 9 28 --drop pt,t4 --l1 t --p0 M --size2 --l2 Z --elz` (built once per Z-item; needs
  src/gen_cube.py, sha256 df71d9b2..., printed in the log) + the 13 unit clauses of `units.py m Zm` (= `--lx m:Zm`,
  test_units.py). CaDiCaL with DRAT (SL=300 s per leaf), drat-trim (DL=600 s) if UNSAT.
- output (job log, out/result_<chunk>.txt): per Z-item one line
  `ITEM <k-s-t-M-Z> UNSAT-VERIFIED leaves=220/220 base=<sha256/16 of base CNF> leafdigest=<sha256/16 of the leaf file>`
  or `ITEM ... OPEN leaves=n/220 ...` preceded by one `LEAF ...` line per leaf that is not UNSAT-VERIFIED
  (NO-VERDICT / UNSAT-UNCHECKED / SAT ... verify.py: ...). Per-leaf lines (with each leaf's CNF and proof sha256/16)
  are in out/leaves_<item>.txt (artifact). A SAT leaf counts only if src/verify.py says OK on out/SAT_*.txt
  (= a cap-4 set of PG(2,13): keep the artifact, stop).
- reading: case 9, 28 is excluded iff all 4620 Z-items print UNSAT-VERIFIED leaves=220/220 (diff against
  `PYTHONPATH=src python3 compute/q13_9_28_lx/items.py all`). Reruns: missing Z-items into compute/q13_9_28_lx/todo.txt, same chunks.
  An OPEN Z-item with NO-VERDICT leaves needs a further split of those leaves (not prepared).
- mathematics: NOTE.md §1 (R4, R5, R8 --elz, R9 --size2, --l2 Z = ENCODING.md §10, --lx = split on a third
  4-secant) and §2 (leaf assembly, cost table); test_G.py / test_G.out (exhaustiveness on Klein's q=11 set and four
  PG(2,7) sets, including the --lx flag set).
