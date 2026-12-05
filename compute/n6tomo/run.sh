#!/bin/bash
# usage: run.sh <chunk> <chunks>   (env: CADICAL, DRATTRIM = solver / checker binaries; P=13 K=6 by default)
# For each instance of tomo.py (4092 for p=13, K=6) with index = chunk mod chunks: CNF -> cadical (DRAT) -> drat-trim.
# Prints: name  verdict  cnf_sha256  drat-trim-line  seconds
set -u
chunk=$1; chunks=$2; P=${P:-13}; K=${K:-6}
D=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d)
python3 "$D/tomo.py" $P $K list | awk -v c=$chunk -v n=$chunks '(NR-1)%n==c' | while read name; do
  t0=$(date +%s.%N)
  python3 "$D/tomo.py" $P $K cnf "$name" </dev/null > $W/f.cnf
  out=$("$CADICAL" -q "$W/f.cnf" "$W/f.drat" </dev/null | grep '^s ')
  if [ "$out" = "s UNSATISFIABLE" ]; then
    chk=$("$DRATTRIM" "$W/f.cnf" "$W/f.drat" </dev/null | grep -ao 's [A-Z ]*VERIFIED' | head -1)
  else chk="-"; fi
  t1=$(date +%s.%N)
  echo "$name ${out#s } $(sha256sum < $W/f.cnf | cut -c1-16) ${chk:-none} $(echo "$t1 - $t0" | bc)"
done
rm -rf $W
