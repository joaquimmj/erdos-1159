#!/bin/bash
# usage (env CADICAL, DRATTRIM = binaries): drat.sh <chunk> <chunks>
# DRAT-certified version of the h5 search: every H-candidate of h5.c (LIST mode, 69,375 lines; chunk = lines with
# index = chunk mod chunks) -> tomography CNF -> cadical; UNSAT -> drat-trim line; SAT -> the model (it must be one of
# the 72 solutions in h5_out.txt, all of which fail ext5.py).
# Output: one line per candidate: T R verdict cnf_sha16 drat-trim-line|model seconds
set -u
chunk=$1; chunks=$2; D=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d)
gcc -O2 -o $W/h5 "$D/h5.c"
LIST=1 $W/h5 2 12 2>/dev/null | grep '^CAND' | awk -v c=$chunk -v n=$chunks '(NR-1)%n==c' > $W/list
python3 "$D/tomocnf.py" $W < $W/list
n=0
while read -r tag T R; do
  t0=$(date +%s.%N); f=$W/$n.cnf
  out=$("$CADICAL" -q "$f" "$W/f.drat" </dev/null | grep '^s ')
  if [ "$out" = "s UNSATISFIABLE" ]; then
    chk=$("$DRATTRIM" "$f" "$W/f.drat" </dev/null | grep -ao 's [A-Z ]*VERIFIED' | head -1)
  else chk="model:$("$CADICAL" -q "$f" </dev/null | grep '^v' | tr ' ' '\n' | awk '$1>0 && $1<=169{printf "%d,%d;", int(($1-1)/13), ($1-1)%13}')"; fi
  t1=$(date +%s.%N)
  echo "$T $R ${out#s } $(sha256sum < $f | cut -c1-16) ${chk:-none} $(echo "$t1 - $t0" | bc)"
  rm -f $f; n=$((n+1))
done < $W/list
rm -rf $W
