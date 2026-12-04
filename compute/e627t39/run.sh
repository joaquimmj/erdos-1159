#!/bin/bash
# Case 6-27 (t4 = 39) of PG(2,13): the 3,346 double-lex selector cubes, CaDiCaL + DRAT + drat-trim.
# usage (from repo root): bash compute/e627t39/run.sh <chunk> <chunks>
# Cube n (0..3345) goes to worker stream n mod (4*chunks); this job runs streams 4*chunk .. 4*chunk+3 in parallel.
# Output: one "RESULT ... [s VERIFIED] ..." line per cube; UNSAT counts only with "s VERIFIED".
chunk=$1; chunks=$2; D=compute/e627t39; W=${WORKERS:-4}
mkdir -p out
for w in $(seq 0 $((W-1))); do
  (cd $D && python3 cube39.py $((W*chunk+w)) $((W*chunks)) ../../out/w$w) &
done
wait
echo "DONE chunk $chunk of $chunks (workers $W)"
