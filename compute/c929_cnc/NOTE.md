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
Any header line closes the scope of both kinds; idx must be canonical ASCII decimals; `../c929_q/items.sha` must exist.
Damaged lines (a line cut by a cancelled job, a block split by stray output: wrong field count, non-canonical idx,
LEAF rows that do not match the ITEM counts / digest, non-hex hash fields, unrecognised ITEM line) are printed as WARN and
are not evidence, but do not block the closure: another log can still close that idx. Once the digest binds the rows to
the ITEM line, every further failure (index map, rows, cover, rehash) is BAD. A c929_q line `s UNSATISFIABLE` +
`s NOT VERIFIED` is a WARN (drat-trim rejected the proof: tool fault) and not evidence.
Cost of the full rehash: ≈ 0.5 s per item CNF (≈ 40 CPU-min for 4,620), leaf hashes ≈ 0.1 s per item.

**Run-time guards** (`run_cnc.sh`, `cnc_item.sh`, second review): run_cnc aborts unless `$TOOLS/kissat` and
`$TOOLS/drat-trim` run; item stderr goes to a file printed at the end as `stderr: ...` (no unlocked write into a block);
DEADLINE = start + HARD (20100 s): no solver runs past it, so items still running end OPEN and are printed before the
355-min job limit. Only a kissat run cut by the CT limit (timeout exit 124) is re-cubed; a crash or a missing binary
gives `s NO VERDICT`; the first leaf that is not UNSAT + VERIFIED ends the item OPEN. la prints `a 0` for a CNF with an
empty clause (genh writes one for some items, e.g. 1235).

**Tests (local, 2 cores, nice 10).** `test/cnc_smoke.log` = job log of `run.sh 0 1` with todo "1235 593 1235"
(deduplicated to 2 items); `test/q_fixture.log` = the run_case.sh steps for idx 1235 + a synthetic no-verdict line for
593. `test_accept929.py`: the honest logs are accepted (subset 593,1235; mixed c929_q + CnC), and every tamper of the
review (deleted leaf, flipped polarity, duplicated sibling, parent replacing child, shortened cube, foreign leaf hash,
ITEM-only, s_trivial with a non-empty cube, literal 0, out-of-range literal, wrong case header, wrong flags, digest
reuse, MODEL line) and further ones (SAT leaf / verdict, NOT VERIFIED leaf, cover_sha, sha_cnf, Z, header missing,
c929_q sha / SAT / header / fields) is rejected. Second review: Unicode / leading-zero idx, header scopes (a rejected
header of either kind closes both), rows and ITEM line in different files, duplicate header key, CRLF, BOM, the same log
twice, an OPEN block after an accepted one, c929_q UNSAT + NOT VERIFIED (WARN), truncated last LEAF / ITEM line and a
LEAF row split by stray stderr (WARN, not evidence; accepted only with another complete log), SAT / MODEL in damaged lines.
Results: `test_accept929.py` 63 passed, 0 failed (≈ 4 min at machine load ≈ 12); `../harditems/test_cnc_item.sh` 28
passed, 0 failed (toy CNFs and fake tools: la strict input, empty clause, strict la output, "a 0", SAT leaf / whole item,
whole item not verified then cubed, re-cubing with CT = CSC terminates, crashing / missing kissat ends OPEN without
re-cubing, first NOT VERIFIED leaf stops the item, DEADLINE passed / cutting a stalling leaf, run_cnc.sh without tools
aborts, run_cnc.sh SAT block with MODEL + MODELCHECK). The fixtures are the logs of the code before the second review
(the job log format did not change). Smoke run after the second review (same todo, PAR 2, load ≈ 12): idx 1235 s_trivial, idx 593 292 leaves
(331 s solve + 478 s check), cover s VERIFIED, no stderr lines; `accept929.py --subset 593,1235`: SUBSET OK. A fresh
worktree of the commit runs `test_accept929.py` (fixtures committed): 63 passed. Smoke run (PAR 2, machine load
≈ 8): idx 1235 whole item 80 + 508 ms (s_trivial); idx 593 120 s whole-item attempt, then 292 depth-8 cubes, no
re-cube, leaves 354 s solve + 504 s check, cover s VERIFIED, sha_cnf cbd1496e6d7c5592... (as in harditems NOTE §4.5).
`accept929.py --subset 593,1235` on that log: SUBSET OK (2 CNFs rebuilt, 3 s); without --subset: NOT ACCEPTED (4,618 missing).
