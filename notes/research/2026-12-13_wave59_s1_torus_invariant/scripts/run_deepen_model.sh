#!/bin/sh
# Runs the Proposition B+ tests reported in deepen.md, Section 5.1. Output: ../out/deepen_model_moments.txt
for q in 2521 1009; do
 for st in "1 2" "1 3" "2 3"; do
  for e in 1 4 12 36; do
   nice -n 19 python3 deepen_model_moments.py $q $st $e whole:3 1
   nice -n 19 python3 deepen_model_moments.py $q $st $e frac:$((3*e)) 1
   nice -n 19 python3 deepen_model_moments.py $q $st $e mixed:2:$((e+1)) 2
  done
 done
done
for q in 9 27; do
 for st in "1 2" "1 3"; do
  nice -n 19 python3 deepen_model_moments.py $q $st 1 whole:2 1
  nice -n 19 python3 deepen_model_moments.py $q $st 2 frac:4 1
 done
done
