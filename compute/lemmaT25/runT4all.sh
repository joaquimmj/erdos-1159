#!/bin/bash
# T4 at s = 25 and s = 26 locally: run4s.py over all 7,259 canonical candidates, NCH chunks in parallel per s.
D=$(cd "$(dirname "$0")" && pwd); NCH=${NCH:-3}
for s in 25 26; do
  for c in $(seq 0 $((NCH-1))); do
    SSIZE=$s CADICAL=$HOME/tools/bin/cadical DRATTRIM=$HOME/tools/bin/drat-trim python3 "$D/run4s.py" $c $NCH > "$D/out/t4_s${s}_${c}of${NCH}.txt" &
  done
  wait
done
