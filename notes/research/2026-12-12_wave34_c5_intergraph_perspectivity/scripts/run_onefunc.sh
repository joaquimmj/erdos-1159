#!/bin/bash
# One-function shape S = graph(f) U phi(graph f) U I: solutions found in 20 s wall per (p, C, phi).
cd "$(dirname "$0")"
out=../data/onefunc.txt; : > $out
for pc in "13 5" "17 6" "19 6" "23 8"; do
  set -- $pc; p=$1; C=$2
  gen=$(python3 -c "
p=$p
from sympy import primitive_root; print(primitive_root(p))")
  for phi in "1 0 1" "1 1 0" "$((p-1)) 0 0" "$gen 0 0" "2 0 0"; do
    n=$(timeout 20 nice -n 19 ./ls1 $p $C $phi 5 50 20000 | tee ../data/onefunc_p${p}_C${C}_$(echo $phi | tr ' ' '_').txt | wc -l)
    echo "p=$p C=$C phi(a,b,c)=($phi): $n solutions in 20 s" >> $out
  done
done
