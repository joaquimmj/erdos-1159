# compute/e627t39: case 6-27 of PG(2,13), t4 = 39, all 3,346 double-lex selector cubes with DRAT proofs

Dispatch: `compute.yml` with name = e627t39, chunks = 10, tools = yes. Each job runs 4 workers (4-core runner);
cube n (0..3345, (i, j) order) goes to worker stream n mod 40. Expected time per job: about 30 min
(local sample of 12 cubes: CNF build ~15 s, CaDiCaL 0.4-35 s, drat-trim 0.7-16 s per cube; `../../m/sample39.log`).
Timeouts per cube: TO_SOLVE = 3000 s, TO_CHECK = 6000 s (env, defaults in cube39.py).

Output: one line per cube
`RESULT 6-27 t4=39 cube n i=.. j=.. UNSAT cadical=..s drat-trim=..s [s VERIFIED] cnf_sha256=.. proof_sha256=.. proof_bytes=..`
Success criterion: 3,346 distinct cube numbers 0..3345, each UNSAT with `[s VERIFIED]`. Any SAT line comes with a
MODEL line (never expected; would have to be decoded and checked with src/verify.py). Any UNKNOWN / NOT VERIFIED /
missing cube: rerun that cube (it is fully determined by (i, j); `python3 mk39L.py i j --pow 11 --sel` gives the
same CNF, the sha256 in the line identifies it).
Collect: `grep -h '^RESULT' logs | awk '{print $4}' | sort -un | wc -l` and `grep -c 's VERIFIED'`.

Files: cube39.py (driver), mk39L.py (cubes, double lex), gentomo.py (CNF builder), orbits.py, gen_cube.py (counter,
identical to src/gen_cube.py). Soundness: NOTE_split.md sections 1-4 (constraints, implied clauses, split
exhaustiveness 3.6) and tests test_gentomo.py, test_lex2.py, test_powers.py, test_sel.py in E2.
Local check done: `WORKERS=1 bash compute/e627t39/run.sh 0 280` (12 cubes, all UNSAT, s VERIFIED).
