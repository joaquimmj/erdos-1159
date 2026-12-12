#!/bin/bash
# usage: runall.sh r C plist
r=$1; C=$2; shift 2
for p in "$@"; do
  tot=0; ks=""
  for k in $(seq 1 $C); do
    out=$(nice -n 19 ./kr1d_search $p $r $C $k 2>/dev/null | python3 vcheck.py $p $r $C)
    n=$(echo "$out" | sed 's/.*solutions(T with some V)=//')
    tot=$((tot+n)); [ "$n" != "0" ] && ks="$ks k$k:$n"
  done
  echo "p=$p r=$r C=$C total=$tot $ks"
done
