#!/bin/sh
# usage: ls_up.sh LOG "q m mode secs Kstart Kmax" ...  (raise K until FEASIBLE)
log=$1; shift
for spec in "$@"; do
  set -- $spec
  q=$1; m=$2; mode=$3; secs=$4; K=$5; Kmax=$6
  while [ "$K" -le "$Kmax" ]; do
    out=$(nice -n 19 python3 ls_coset.py "$q" "$m" "$K" "$mode" "$secs")
    echo "$out" >> "$log"
    case "$out" in *'"FEASIBLE"'*) break;; esac
    K=$((K+1))
  done
done
