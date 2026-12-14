#!/bin/sh
# max k (bijective slopes, D chosen by the solver) for cap <= C, small primes; per-instance time limit $1 s
T=${1:-40}
for C in 3 4 5 6; do for p in 11 13 17 19 23; do
  for k in 2 3 4 5 6 7 8; do
    out=$(timeout $T nice -n 19 python3 dlt_sat.py $p $C $k free $T 2>&1 | grep "p=")
    [ -z "$out" ] && out="p=$p C=$C k=$k D=free: TIMEOUT(${T}s)"
    echo "$out"
    case "$out" in *": SAT"*) ;; *) break;; esac
  done
done; done
