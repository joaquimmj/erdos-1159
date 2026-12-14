#!/bin/sh
# exact c_B(p): smallest C for which shape B0 exists; per-instance limit $1 s
T=${1:-60}
for p in 7 11 13 17 19 23; do for C in 4 5 6 7; do
  out=$(timeout $T nice -n 19 python3 cb_sat.py $p $C 2>&1 | grep "p=")
  [ -z "$out" ] && out="p=$p C=$C: TIMEOUT(${T}s)"
  echo "$out"
  case "$out" in *": SAT"*) break;; esac
done; done
