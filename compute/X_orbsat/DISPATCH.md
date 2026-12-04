# X_orbsat: orbit SAT for <g>-invariant cap-4 blocking sets (cyclic classes without a verdict locally)

- name: X_orbsat, chunks: 12 (one item per chunk), tools: yes, expected: <= 5.3 h per chunk (most finish earlier).
- items (items.jsonl): 0-7 cyclic: q=17 d=4 (2 classes), q=19 d=4, q=23 d=4, 6, 7 (mode proof: CaDiCaL+DRAT, solve <= 11000 s,
  drat-trim <= 8000 s); q=23 d=2, 3 (mode find: kissat 19000 s, no proof).
  All other cyclic classes of composite order (q=17,19) and of every order >= 8 (q=23) were closed locally,
  UNSAT with drat-trim s VERIFIED (local runs; logs to be archived under results/).
- read: grep '^ITEM' in each chunk log. verdict SAT_VERIFIED -> the set is out/*.set.txt (checked by src/verify.py
  in the job; re-check it). UNSAT_VERIFIED needs drat='s VERIFIED'. UNKNOWN / UNSAT_UNCHECKED = no claim.
  Full JSON per item on the RESULT line (CNF sha256, proof sha256, sizes, times).
- What a verdict means: UNSAT = no cap-4 set of PG(2,q) is invariant under that cyclic group (class rep A on the line).
  For q=23 the prime-order classes are d = 2, 3, 7, 11, 23, 79; 11, 23, 79 are closed locally, 7 is item 5,
  2 and 3 are find-only here (too big for a proof in one job).
- items 8-11 (field "gens", "name"): non-cyclic groups without a verdict at 30 s locally: V4 = <diag(-1,1,1),
  diag(1,-1,1)> for q = 17, 19, 23 and S3 (permutation matrices) for q = 23 (mode proof). Every other named
  monomial group (S3, D4, A4, S4, C3xC3, Hessian 9, ...) and every sampled group was UNSAT VERIFIED locally
  (local runs; logs to be archived under results/). For item d = group order.
