#!/bin/bash
# Case 8-27, t4 = 39 of PG(2,13): exhaustive tomography search in the frame of DISPATCH.md, two independent
# implementations (tomo14.c: dynamic direction order, projective Lagrange, tag pruning; tomo14b.c: static order,
# Gaussian elimination, tags checked at the leaf).  usage: bash run.sh <chunk> <chunks>   (WORKERS, SUB env)
# Items: impl in {tomo14, tomo14b} x sub = 0..SUB-1 (split of the 10 vertical-orbit branches by index mod SUB);
# item n goes to job n mod chunks. Output: one "RESULT ..." line per item; excluded iff every item has rc=0 sols=0.
chunk=${1:-0}; chunks=${2:-1}; D=$(cd "$(dirname "$0")" && pwd); W=${WORKERS:-2}; S=${SUB:-10}
B=$(mktemp -d)
gcc -O2 -o $B/tomo14 $D/tomo14.c && gcc -O2 -o $B/tomo14b $D/tomo14b.c || { echo "BUILD FAILED"; exit 1; }
python3 $D/in_827.py > $B/in.txt || { echo "INPUT FAILED"; exit 1; }
echo "build ok: tomo14.c $(sha256sum $D/tomo14.c | cut -c1-16) tomo14b.c $(sha256sum $D/tomo14b.c | cut -c1-16) in_827.py $(sha256sum $D/in_827.py | cut -c1-16) in $(sha256sum $B/in.txt | cut -c1-16)"
item() {
  local n=$1 impl=tomo14; [ $1 -ge $S ] && impl=tomo14b; local j=$(( $1 % S )); local t0=$(date +%s.%N)
  local out=$($B/$impl 1000 $j $S < $B/in.txt 2>/dev/null; echo "rc=$?"); local t1=$(date +%s.%N)
  local nodes=$(echo "$out" | grep '^nodes' | cut -c7-) leaves=$(echo "$out" | grep '^leaves' | awk '{print $2}')
  local sols=$(echo "$out" | grep '^leaves' | awk '{print $4}') rc=$(echo "$out" | grep -o 'rc=[0-9]*')
  echo "RESULT 8-27 t4=39 item $n impl=$impl sub=$j/$S $rc leaves=$leaves sols=${sols:-MISSING} nodes=[$nodes] time=$(awk "BEGIN{printf \"%.1f\", $t1 - $t0}")s in_sha=$(sha256sum $B/in.txt | cut -c1-16)"
  echo "$out" | grep '^SOL' | sed "s/^/SOL item $n: /"
}
export -f item; export B S
seq 0 $((2*S - 1)) | awk -v c=$chunk -v n=$chunks '$1 % n == c' | xargs -P $W -I{} bash -c 'item {}'
echo "DONE chunk $chunk of $chunks"
