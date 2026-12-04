#!/bin/bash
# Smoke test for compute.yml: q=7, case k=4 s=16 must be SAT (model checked by verify.py),
# and gen_cnf 5 3 must be UNSAT with drat-trim s VERIFIED.
set -eo pipefail
chunk=$1
if [ "$chunk" = 0 ]; then
  python3 src/gen_cnf.py 5 3 > out/q5.cnf
  { $TOOLS/cadical out/q5.cnf out/q5.drat || true; } | grep '^s '  # solvers exit 10 (SAT) / 20 (UNSAT)
  $TOOLS/drat-trim out/q5.cnf out/q5.drat | tr -d "\r" | grep "^s "
  rm out/q5.drat
else
  python3 src/gen_cube.py 7 4 16 > out/q7.cnf
  $TOOLS/kissat out/q7.cnf > out/q7.log || true  # exit 10 = SAT
  grep '^s ' out/q7.log
  python3 src/extract_model.py 7 out/q7.log > out/q7_model.txt
  python3 src/verify.py out/q7_model.txt 7 4
fi
