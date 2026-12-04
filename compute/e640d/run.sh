#!/bin/bash
# Case 6-27, t4 = 40 of PG(2,13): exhaustive config-level search in the D-frame (DISPATCH.md), two independent
# implementations (tomod.c: dynamic slope order + forward checking; tomo2d.c: fixed consecutive order, finite differences).
# usage (from repo root): bash compute/e640d/run.sh <chunk> <chunks>
# Items: F = 0..6 (orbit reps of the 4-set of 4-secant columns) x impl in {tomod, tomo2d} x sub = 0..SUB-1 (split of the
# slope-2 configurations by index); item n goes to job n mod chunks; WORKERS items run in parallel per job.
# Output: one "RESULT ..." line per item; the case is excluded iff all 7*2*SUB items print leaves-consistent sols=0 and
# both implementations cover every F (sols = sets passing the full line-size check at a leaf; any SOL line must be examined).
chunk=$1; chunks=$2; D=$(cd "$(dirname "$0")" && pwd); W=${WORKERS:-4}; S=${SUB:-8}
B=$(mktemp -d)
gcc -O2 -o $B/tomod $D/tomod.c && gcc -O2 -o $B/tomo2d $D/tomo2d.c || { echo "BUILD FAILED"; exit 1; }
for f in 0 1 2 3 4 5 6; do python3 $D/in_d.py $f > $B/in_$f.txt || { echo "INPUT FAILED $f"; exit 1; }; done
echo "build ok: tomod.c $(sha256sum $D/tomod.c | cut -c1-16) tomo2d.c $(sha256sum $D/tomo2d.c | cut -c1-16) in_d.py $(sha256sum $D/in_d.py | cut -c1-16)"
item() {   # n -> f impl j
  local n=$1 f=$(( $1 / (2*S) )) r=$(( $1 % (2*S) )); local impl=tomod; [ $r -ge $S ] && impl=tomo2d; local j=$(( r % S ))
  local t0=$(date +%s.%N)
  local out=$($B/$impl 1000 $j $S < $B/in_$f.txt 2>/dev/null; echo "rc=$?")
  local t1=$(date +%s.%N)
  local nodes=$(echo "$out" | grep '^nodes' | cut -c7-) leaves=$(echo "$out" | grep '^leaves' | awk '{print $2}')
  local sols=$(echo "$out" | grep '^leaves' | awk '{print $4}') rc=$(echo "$out" | grep -o 'rc=[0-9]*')
  echo "RESULT 6-27 t4=40 item $n F=$f impl=$impl sub=$j/$S $rc leaves=$leaves sols=${sols:-MISSING} nodes=[$nodes] time=$(awk "BEGIN{printf \"%.1f\", $t1 - $t0}")s in_sha=$(sha256sum $B/in_$f.txt | cut -c1-16)"
  echo "$out" | grep '^SOL' | sed "s/^/SOL item $n: /"
}
export -f item; export B S
seq 0 $((7*2*S - 1)) | awk -v c=$chunk -v n=$chunks '$1 % n == c' | xargs -P $W -I{} bash -c 'item {}'
echo "DONE chunk $chunk of $chunks"
