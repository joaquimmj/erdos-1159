#!/bin/sh
# usage: ls_sweep.sh LOG "q m mode secs Kstart" ...  (lower K while FEASIBLE; stop at first NOT_FOUND)
log=$1; shift
for spec in "$@"; do
  set -- $spec
  q=$1; m=$2; mode=$3; secs=$4; K=$5
  while [ "$K" -ge 3 ]; do
    out=$(nice -n 19 python3 ls_coset.py "$q" "$m" "$K" "$mode" "$secs")
    echo "$out" >> "$log"
    case "$out" in *'"FEASIBLE"'*) K=$((K-1));; *) break;; esac
  done
done
