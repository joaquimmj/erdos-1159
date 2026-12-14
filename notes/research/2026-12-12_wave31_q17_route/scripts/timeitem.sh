#!/bin/bash
# usage (repo root): XCCL=<binary> CAP=<s> timeitem.sh p k s type seed ncol subseed
# search only (proof to /dev/null): prints  p k-s type seed ncol subseed rc wall_s search-nodes nodes
D=$(dirname "$0"); w=$(mktemp -d "${TMPDIR:-.}/ti_XXXXXX")
python3 "$D/sample_items.py" "$@" > $w/a.cnf 2> $w/row || { echo "GENFAIL $*"; rm -rf $w; exit 1; }
t0=$(date +%s.%N); nice -n 19 timeout ${CAP:-300} "$XCCL" $w/a.cnf > /dev/null 2> $w/err; rc=$?; t1=$(date +%s.%N)
echo "$1 $2-$3 $4 seed=$5 ncol=$6 sub=$7 rc=$rc wall=$(echo "$t1 - $t0" | bc) $(grep -o 'search-nodes=[0-9]*' $w/err) $(grep -o 'nodes [0-9]*' $w/err | head -1 | tr ' ' '=')"
rm -rf $w
