#!/bin/bash
# T3 on GitHub Actions (compute.yml): run3r.py over canon3.txt, 4 processes per job.
# usage (repo root): bash compute/lemmaT25/run.sh <chunk> <chunks>   -> sub-chunks chunk*4+j of chunks*4 (j = 0..3)
# Output: run3r.py ITEM lines (ITEM idx T R verdict sha_cnf sha_proof drat-trim solve_s check_s).
chunk=$1; chunks=$2; D=compute/lemmaT25
echo "repo $(git rev-parse HEAD 2>/dev/null) run3r $(sha256sum $D/run3r.py | cut -c1-16) cnfr $(sha256sum $D/cnfr.py | cut -c1-16) canon3 $(sha256sum $D/canon3.txt | cut -c1-16)"
for t in cadical drat-trim; do src=$(dirname "$(readlink -f $TOOLS/$t)"); echo "tool $t $(git -C "$src" rev-parse HEAD 2>/dev/null || echo '?')"; done
for j in 0 1 2 3; do CADICAL=$TOOLS/cadical DRATTRIM=$TOOLS/drat-trim WORK=/tmp python3 $D/run3r.py $((chunk*4+j)) $((chunks*4)) & done
wait
echo "done chunk $chunk/$chunks"
