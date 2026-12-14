#!/bin/sh
# usage: sweep.sh LOG "q m mode tl Kstart Kmax" ...   (stops at the first feasible K per spec)
log=$1; shift
for spec in "$@"; do
  set -- $spec
  q=$1; m=$2; mode=$3; tl=$4; K=$5; Kmax=$6
  while [ "$K" -le "$Kmax" ]; do
    out=$(nice -n 19 python3 sat_coset.py "$q" "$m" "$K" "$mode" "$tl")
    echo "$out" >> "$log"
    case "$out" in *'"FEASIBLE"'*|*'"OPTIMAL"'*) break;; esac
    K=$((K+1))
  done
done
