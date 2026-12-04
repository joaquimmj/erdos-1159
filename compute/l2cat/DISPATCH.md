# compute/l2cat: level-2 catalogue of the 24 open q=13 cases

- name: `l2cat`, tools: `no` (no SAT solver needed; run.sh makes a venv with binary wheels of numpy, scipy, highspy; versions are printed in the log; the exact verifier is stdlib only)
- items: 208 `k-s-t4` (items.py: every t4 still open after level 1, the polynomial certificates and the verified level-2
  kills). Items already finished locally are skipped by putting only the missing ones into `compute/l2cat/todo.txt`
  (one `k-s-t4` per line; the chunk split is by index in items.py, so keep the same `chunks` value).
- chunks: 20, PAR=4 items in parallel per runner, GL=3000 s generation + VL=2400 s exact verification per item,
  BUDGET=15500 s (no item starts later). Expected: <= 5.5 h per chunk.
- what an item does: `l2bb.py k s t4` (full level-1 enumeration by certified branch and bound, level-2 LP Farkas
  certificate or LP-feasible solution per integer type vector x; LEMMAS=1 for s <= 25 only, the lemma filters are
  provably vacuous for s >= 26), then `verify_l2bb.py` (stdlib, Fraction) on the certificate file.
- output (job log, one line per item):
  `ITEM k-s-t4 IMPOSSIBLE-VERIFIED|SURVIVORS|TIMEOUT|MAXX|ERROR|NOT-STARTED|KILLED-UNVERIFIED lemmas=.. x=.. certified=..
  survivors=.. gen=..s verify=..s cert=<sha256/16> VERIFIER-OK ... | CONDITIONAL ON LEMMA P AND LEMMA DELTA|unconditional | CASE IMPOSSIBLE ...`
  then `SURV k-s-t4 i q:c,...` (one per survivor, q = index into the type list of l2bb.setup(k,s,t4), same in
  verify_l2bb.py) and `SURVHASH k-s-t4 n=.. sha256=..`. Last line `summary chunk i: ...`.
- reading: only `IMPOSSIBLE-VERIFIED` excludes a t4 value (the verifier ran on the runner and printed CASE IMPOSSIBLE;
  lemmas=1 means conditional on Lemma P / Lemma Delta of results/counting/polynomial/NOTE.md). The certificate file is
  not retrievable (logs only): the generator is deterministic up to LP tie-breaking, so rerun the item locally to get
  a file, and re-verify it. SURVIVORS lines are the complete list of integer level-1 type vectors that pass level 2
  (exactly: the tree and every certificate were verified), i.e. the input for any further method.
- risk: big enumerations (s >= 26 with wide windows) may time out; those are reported as TIMEOUT with the last progress.
