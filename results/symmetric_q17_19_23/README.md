# Symmetric cap-4 blocking sets of PG(2,q), q = 17, 19, 23: partial data (no theorem)

Orbit SAT for sets invariant under a group G of collineations (`gsat.py`): one variable per point orbit, per line
orbit "at least one point" plus a sequential counter for "at most 4" (each orbit counted |O ∩ L| times). UNSAT is
claimed only with drat-trim `s VERIFIED` (CNF and proof sha256 on every line of `runs/*.jsonl`); a SAT model would be
expanded to points and checked by `src/verify.py`. Calibration: at q = 11 the search finds Klein's 21-set for the
cyclic classes of order 2, 3, 4, 7 and for the named monomial groups (`runs/cyc_q11.jsonl`, `runs/named11.jsonl`);
at q = 13 it agrees with `results/q13_symmetric` on the 25 cyclic classes of order ≥ 7 (`runs/cyc13.jsonl`).

**Closed (UNSAT, drat-trim s VERIFIED):**
- every cyclic class of PGL(3,q) of composite order d ≥ 6 for q = 17 (26 classes) and q = 19 (35 classes)
  (`cyc.py`: one representative per class, as in `results/q13_symmetric/classes.py`);
- q = 23: every cyclic class of order d ≥ 8 (30 classes, including the prime orders 11, 23, 79), and d = 6, 7;
- the cyclic classes of order 4 (q = 17: 2, q = 19: 1) and V4 = ⟨diag(−1,1,1), diag(1,−1,1)⟩ for q = 17, 19, and
  S3 (permutation matrices) at q = 23, on GitHub Actions (run 47364859531, `runs/actions_47364859531.txt`);
- random 2-generator subgroups, named monomial groups and subgroups of a conic stabiliser
  (`runs/grp*`, `runs/small*`, `runs/named*`, `runs/conic*`), except the entries marked UNKNOWN there.

**Not closed:** the cyclic classes of prime order of PGL(3,17) and PGL(3,19) (orders 2, 3, 17, 307 and
2, 3, 5, 19, 127 are not in these logs), the classes of order 2, 3, 4 and V4 at q = 23 (no verdict in 11,000–19,000 s
on Actions), and the UNKNOWN entries of the logs. Every nontrivial group contains an element of prime order, so a
statement "no cap-4 blocking set of PG(2,q) has a nontrivial collineation" needs exactly the prime-order classes;
it is **not** established here for q = 17, 19 or 23.
