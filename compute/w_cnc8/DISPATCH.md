# w_cnc8: close q = 13 cases 8-25 and 8-26 by cube-and-conquer with DRAT proofs (part W)

**Dispatch:** `compute.yml` with name = `w_cnc8`, chunks = `12`, tools = `yes` (48 workers). Cases run in order
(cases.txt): 8-25, then 8-26. Expected wall time about 3-4 h per chunk.
8-25 (local pilot, item 17: 122 of its 256 march cubes, all s VERIFIED, mean 8.2 s, median 2.7 s, max 111 s per cube incl.
drat-trim, on a machine at load 9 -> ~2,100 s per item (90% CI 1,500-2,800 s), 30 items -> ~18 CPU-h.
8-26 (local pilot, item t=2 M=2.3.4.5.6.7: 8 random of its 256 march cubes, all s VERIFIED, solve+check 0.8-177 s, mean
66 s -> ~17,000 s per item, ~140 CPU-h for 30 items; heavy-tailed, the true value may be 2x off). If the job log shows `todo` lines (deadline
hit), copy all `todo` lines into `compute/w_cnc8/todo.txt` (and keep only the case lines still needed in cases.txt) and dispatch again (resume mode runs only those nodes).

**What it does.** Case 8-s is split into its 30 items (t, M): t in {3, 2, 4} (part G R4, anharmonic orbits), M =
K \ {0,1} with K canonical (part G R5), base CNF `gen2.py 13 8 s --drop pt,t4 --l1 t --p0 M --size2`
(= `knuth.cnf_text`, R9 for --size2; `test_knuth.py` asserts clause-for-clause equality with gen2). Exhaustiveness of
the items: part G NOTE_reductions.md section 1 and its test `test_G.py` (real PG(2,7) and Klein q=11 sets).
For each item, march_cu -d 8 (github.com/marijnheule/CnC, commit 705b60c6, deterministic) gives cubes c_1..c_n; the
cover check proves that the negated cubes are UNSAT (drat-trim), i.e. every assignment satisfies some cube. Each cube
F + units is solved by CaDiCaL with DRAT, checked by drat-trim. A cube that times out at 900 s is re-cubed (-d 6),
with its own cover check, and the sub-cubes are solved with cap 2400 s.

**How to read it.** Download the job logs of all chunks (and of resume runs) and run
`python3 compute/w_cnc8/check_cnc.py 8 25 <all logs>` (and `... 8 26 <all logs>`) (needs `knuth.py`, `gen2.py`, `gen_cube.py` next to it).
It rebuilds every item CNF with the generator and checks its sha256, the cube linkage (labels, literals), every cube
CNF sha256 (F + units), every cover CNF sha256, and prints `item i: CLOSED/open` and `8-25: n/30 items closed`,
with `CASE CLOSED` only if all 30 items are closed, no SAT node and no error.
Lines: `item`, `cover-pure`/`cover-F`, `cube <case> <label> <verdict> ... [s VERIFIED] cnf=<sha256> proof=<sha256>`,
`split`, `todo`. A `SAT model` line at the end with `OK` from src/verify.py is a cap-4 blocking set of PG(2,13):
keep the artifact and stop.

**Caveat before claiming a case closed:** the items rely on part G R4, R5, R9 (and part C gen2), which are tested
(test_G.py, test_knuth.py) but not yet written into ENCODING.md; that write-up is required first.

Files: run.sh, cnc_case.py, check_cnc.py, knuth.py, gen2.py, gen_cube.py (byte copy of src/gen_cube.py, checked by
run.sh), test_knuth.py, cases.txt (`8 25 8 6 900,2400`, `8 26 8 6 900,2400`).
