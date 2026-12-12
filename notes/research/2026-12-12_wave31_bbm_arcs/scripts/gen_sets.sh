#!/bin/sh
# Generate (1..C)-sets by local search (point indices in plane.py ordering).
# Output goes to ../data/regen/ only, so that re-running never overwrites the
# committed data files (in particular data/cap_q27_C4.txt, the 54-point
# q = 27 set imported from wave 19, which this search does not reproduce).
cd "$(dirname "$0")"
mkdir -p ../data/regen
for spec in "13 5 1" "17 5 1" "19 5 1" "23 5 2" "27 4 1" "25 5 1" "37 6 1"; do
  set -- $spec
  out=../data/regen/cap_q$1_C$2.txt
  timeout 600 nice -n 19 python3 capsearch.py $1 $2 $3 > "$out"
  echo "q=$1 C=$2: $(wc -w < "$out") words"
done
