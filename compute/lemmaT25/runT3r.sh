#!/bin/bash
# T3 locally: run3r.py over canon3.txt (1,711 candidates); usage: SSIZE=25 NCH=3 runT3.sh
D=$(cd "$(dirname "$0")" && pwd); NCH=${NCH:-3}
for c in $(seq 0 $((NCH-1))); do
  CADICAL=$HOME/tools/bin/cadical DRATTRIM=$HOME/tools/bin/drat-trim SKIP=${SKIP:-} python3 "$D/run3r.py" $c $NCH > "$D/out/t3r${TAG:-}_${c}of${NCH}.txt" &
done
wait
