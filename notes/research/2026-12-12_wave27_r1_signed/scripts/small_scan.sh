#!/bin/bash
# Small-p separation scan: 0/1 vs signed (every weight profile allowed by moment_filter.py, so the
# signed search is complete when no run times out).  Usage: BIN=<dir> ./small_scan.sh r C p1 p2 ...
set -u; BIN=${BIN:?}; HERE=$(dirname "$0"); r=$1; C=$2; shift 2
for p in "$@"; do
  f=$(python3 $HERE/moment_filter.py $r $C $p)
  z=$(timeout 60 nice -n 19 $BIN/kr_branch $p $r $C 0 1 0 | grep -o 'nsol=[0-9]*'); [ -z "$z" ] && z=TIMEOUT
  sig=""
  for n in 0 1 2 3 4; do
    spec=$(echo "$f" | grep -o "n=$n: wpos<=[0-9]*, b<=[0-9]*"); [ -z "$spec" ] && continue
    wp=$(echo $spec | sed 's/.*wpos<=\([0-9]*\).*/\1/'); bm=$(echo $spec | sed 's/.*b<=\([0-9]*\).*/\1/')
    res=$(timeout 60 nice -n 19 $BIN/kr_branch $p $r $C $n 2 0 $wp $bm | grep -o 'nsol=[0-9]*'); [ -z "$res" ] && res=TIMEOUT
    sig="$sig n$n(wpos<=$wp,b<=$bm):$res"
  done
  echo "p=$p r=$r C=$C 01:$z signed:$sig"
done
