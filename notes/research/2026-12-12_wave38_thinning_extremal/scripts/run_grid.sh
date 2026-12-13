#!/bin/bash
# Grid: p in {307,401,503}, K in {5,6,8,10,12}; classes R (unconstrained), C (inside a curve union), CF (unconstrained, curve seed).
# usage (from this directory): gcc -O2 -o tl tl.c -lm ; bash run_grid.sh   -> writes ../out/grid_p<p>.txt
cd "$(dirname "$0")"
TR=15; TC=6
for p in 307 401 503; do
  o=../out/grid_p$p.txt; : > $o
  for K in 5 6 8 10 12; do
    for s in 1 2; do nice -n 19 ./tl $p $K $TR $s R | grep -E "^(START|RESULT)" >> $o; done
    case $K in
      5)  specs="C:3,2 CF:3,2 C:3,3 C:3,3,3 CF:3 CF:2,2";;
      6)  specs="C:3,3 CF:3,3 C:3,3,3 C:2,2,2 CF:3,2 C:3,3,3,3";;
      8)  specs="C:3,3,2 CF:3,3,2 C:3,3,3 C:3,3,3,3 C:3,3,3,3,3 CF:3,3";;
      10) specs="C:3,3,2,2 CF:3,3,3 C:3,3,3,3 C:3,3,3,3,3 C:3,3,3,3,3,3 C:3,3,3,3,3,3,3";;
      12) specs="C:3,3,3,3 CF:3,3,3,3 C:3,3,3,3,3,3 C:3,3,3,3,3,3,3 C:3,3,3,3,3,3,3,3 C:3,3,3,3,3,3,3,3,3";;
    esac
    for sp in $specs; do m=${sp%%:*}; c=${sp#*:}
      for s in 1 2; do nice -n 19 ./tl $p $K $TC $s $m $c | grep -E "^(GAMMA|START|RESULT)" >> $o; done
    done
  done
done
echo DONE
