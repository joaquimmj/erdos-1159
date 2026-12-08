# compute/c929_all: dispatch plan (2026-12-08)
- Runner: 4 items in parallel per job (PAR=4), SC = 3,600 s, CC = 7,200 s, BUDGET = 9,500 s (no item starts later;
  9,500 + 3,600 + 7,200 + tool build ≈ 20,600 s < 21,300 s job limit). Disk: ≤ 4 proofs of ≈ 1.4 GB; memory: 4 drat-trim
  of ≈ 2 GB.
- chunks = 290 (≈ 16 items per job, ≈ 4 rounds of 4 at ≈ 45 min per item ≈ 3 h per job).
- Calibration: `gh workflow run compute.yml -R joaquimmj/erdos-1159 --ref dev -f name=c929_all -f chunks=290 -f only=0,1 -f tools=yes`
- Full run: the same with `-f only=<2..289 in batches>`; then accept929all.py on all ITEM lines, rehash929all.py, and
  re-run any NOT-STARTED / timed-out index through todo.txt.
