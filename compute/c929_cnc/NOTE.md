# Case 9-29 by cube-and-conquer, merged with c929_q (2026-12-09)
Same items and CNFs as `../c929_q`: index map `../allt4q/mkcaseq.py 9 29` (4,620 rows, sha256/16 in `items.sha` =
`../c929_q/items.sha` = 149700b205897b43, checked by `../harditems/run_cnc.sh` before anything runs), reps in `reps.txt`
(= `../harditems/h929/reps.txt`), CNF of an item = `../harditems/genh.py <row args> --clsvec --drop pt` (flags pinned
in `run.sh`). Every item is solved by `../harditems/cnc_item.sh` (whole item for MONO_T s, else la cubes, every leaf
kissat + drat-trim, cover-pure drat-trim; ENCODING.md §13.1 (b)); `../harditems/NOTE.md` §5.
Dispatch: compute.yml with `name=c929_cnc`, `tools=yes`; `todo.txt` (ranges a-b) = the idx not yet accepted, e.g.
`accept929.py --todo compute/c929_cnc/todo.txt <logs>`. Collect job logs (`gh api .../actions/jobs/<id>/logs`), not artifacts.

**Job log format** (`run_cnc.sh`): header `CNCRUN case=9-29 type=4,1,0 flags=--clsvec --drop pt items=<sha16> reps=<sha16>
la=<sha16> DEPTH.. MONO_T..`; per item one block printed under flock: `LEAF idx <CUBE j lits solver drat ms ms
sha256(leaf CNF)>` per leaf, `MODEL`/`MODELCHECK` if SAT, then `ITEM idx 9-29 rep l1 Z verdict leaves verified recubed
cover solve_ms check_ms wasted_ms sha_cnf digest cover_sha` (digest = sha256 of exactly the LEAF rows of the block).

**Acceptance** = `python3 compute/c929_cnc/accept929.py [--jobs n] <all c929_q and c929_cnc job logs>` printing
`ACCEPTED: all 4,620 items ...`. Per idx either a c929_q line (s UNSATISFIABLE + s VERIFIED, fields = mkcaseq row,
after the `items 9-29: ... (expected ...)` header) or a CnC line with its LEAF rows (counts, digest, digest not reused,
canonical literals 1 ≤ |l| ≤ nv, every leaf UNSAT + VERIFIED, s_trivial only as one empty cube, cover_sha = the cover
CNF of the rows, independent complete DPLL cover check). Every item with evidence is rebuilt with genh (both kinds;
equal sha_cnf if both exist) and every leaf CNF hash is recomputed (`p cnf nv nc+k` + body + units, prefix hashed once
per cube length). Any MODEL line or SAT verdict is BAD. `--subset` is for tests only and never prints ACCEPTED.
Cost of the full rehash: ≈ 0.5 s per item CNF (≈ 40 CPU-min for 4,620), leaf hashes ≈ 0.1 s per item.

**Tests (local, 2 cores, nice 10).** `test/cnc_smoke.log` = job log of `run.sh 0 1` with todo "1235 593 1235"
(deduplicated to 2 items); `test/q_fixture.log` = the run_case.sh steps for idx 1235 + a synthetic no-verdict line for
593. `test_accept929.py`: the honest logs are accepted (subset 593,1235; mixed c929_q + CnC), and every tamper of the
review (deleted leaf, flipped polarity, duplicated sibling, parent replacing child, shortened cube, foreign leaf hash,
ITEM-only, s_trivial with a non-empty cube, literal 0, out-of-range literal, wrong case header, wrong flags, digest
reuse, MODEL line) and further ones (SAT leaf / verdict, NOT VERIFIED leaf, cover_sha, sha_cnf, Z, header missing,
c929_q sha / SAT / header / fields) is rejected.
Results: `test_accept929.py` 41 passed, 0 failed (≈ 110 s); `../harditems/test_cnc_item.sh` 20 passed, 0 failed (toy
CNFs and fake tools: la strict input, strict la output, "a 0", SAT leaf / whole item, whole item not verified then
cubed, re-cubing with CT = CSC terminates, run_cnc.sh SAT block with MODEL + MODELCHECK). Smoke run (PAR 2, machine load
≈ 8): idx 1235 whole item 80 + 508 ms (s_trivial); idx 593 120 s whole-item attempt, then 292 depth-8 cubes, no
re-cube, leaves 354 s solve + 504 s check, cover s VERIFIED, sha_cnf cbd1496e6d7c5592... (as in harditems NOTE §4.5).
`accept929.py --subset 593,1235` on that log: SUBSET OK (2 CNFs rebuilt, 3 s); without --subset: NOT ACCEPTED (4,618 missing).
