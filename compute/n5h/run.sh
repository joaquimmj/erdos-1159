#!/bin/bash
# usage: run.sh <chunk> <chunks>   chunk = range of m3 values: chunks of {2..12}
# Both searches for one chunk of m3 values, then the extension check on their solutions.
set -eu
chunk=$1; chunks=$2; D=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d)
gcc -O2 -o $W/h5 "$D/h5.c"
for m3 in $(seq 2 12 | awk -v c=$chunk -v n=$chunks '(NR-1)%n==c'); do
  t0=$(date +%s); $W/h5 $m3 $m3 > $W/c.txt 2> $W/c.err; t1=$(date +%s)
  python3 "$D/h5py.py" $m3 $m3 > $W/py.txt; t2=$(date +%s)
  echo "m3=$m3 C: $(tail -1 $W/c.txt) [$((t1-t0)) s]  py: $(awk '$1=="CAND"' $W/py.txt | wc -l) T-sets, $(grep -c '^SOL' $W/py.txt || true) solutions [$((t2-t1)) s]"
  echo "   ext(C): $(python3 "$D/ext5.py" $W/c.txt | tail -1)"
  echo "   ext(py): $(python3 "$D/ext5.py" $W/py.txt | tail -1)"
done
rm -rf $W
