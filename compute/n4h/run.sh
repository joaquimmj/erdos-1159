#!/bin/bash
# Theorem T4 (q = 13, |S| = 24): no 2-secant of a cap-4 set carries 4 triple points.  compute.yml, tools = yes.
# usage: run.sh <chunk> <chunks>
#  1. enum4.py --canon must reproduce canon4.txt (7,259 canonical H-candidates of the Lemma T frame, n = 4);
#  2. run4.py: every candidate with index = chunk mod chunks -> lean CNF -> CaDiCaL (DRAT) -> drat-trim;
#  3. h4.c (independent exact search, own enumeration of all 55 T sets, no orbit reduction) on m3 values of this chunk.
set -eu
chunk=$1; chunks=$2; D=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d)
python3 "$D/enum4.py" --canon > $W/canon.txt 2>/dev/null
cmp $W/canon.txt "$D/canon4.txt" && echo "canon4.txt reproduced ($(wc -l < $W/canon.txt) candidates)"
CADICAL=$TOOLS/cadical DRATTRIM=$TOOLS/drat-trim REPO=$PWD WORK=$W python3 "$D/run4.py" $chunk $chunks "$D/canon4.txt"
gcc -O2 -o $W/h4 "$D/h4.c"
for m3 in $(seq 2 12 | awk -v c=$chunk -v n=$chunks '(NR-1)%n==c'); do $W/h4 $m3 $m3 2>/dev/null | grep -E "^(SOL|TOTAL)" | sed "s/^/H4 m3=$m3 /"; done
rm -rf $W
