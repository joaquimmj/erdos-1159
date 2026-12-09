# compute/c929_all: dispatch plan (2026-12-08)
- Runner: 4 items in parallel per job (PAR=4), SC = 3,600 s, CC = 7,200 s, BUDGET = 9,000 s (no item starts later;
  9,000 + 3,600 + 7,200 + tool build ≈ 20,100 s < 21,300 s job limit). Disk: ≤ 4 proofs of ≈ 1.4 GB; memory: 4 drat-trim
  of ≈ 2 GB.
- chunks = 290 for the calibration (≈ 16 items per job). Reviewer estimate: Actions ≈ 1.5x slower than this machine,
  ≈ 55-85 min per item, so a job finishes ≈ 2-3 rounds of 4 before BUDGET: the rest prints NOT-STARTED. The full run
  re-sizes chunks from the calibration timings (likely ≈ 600 chunks of ≈ 8 items) and uses todo.txt = the indices
  not yet UNSAT + VERIFIED.
- Calibration: `gh workflow run compute.yml -R joaquimmj/erdos-1159 --ref dev -f name=c929_all -f chunks=290 -f only=0,1 -f tools=yes`
- Full run: the same with `-f only=<2..289 in batches>`; then accept929all.py on all ITEM lines, rehash929all.py, and
  re-run any NOT-STARTED / timed-out index through todo.txt.
- todo.txt: committing it changes what every later batch runs (chunk numbers then index the todo list). Commit it
  only between batches, with all earlier batches finished, and record the commit in this file.
- Evidence: ITEM lines are taken from the job logs (strip the timestamp prefix up to `Z ITEM\t`), stored under
  results/q13_929_all/ before the logs expire (90 days), then accept929all.py and rehash929all.py.

