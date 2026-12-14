#!/bin/sh
# reduced schedule (compute budget): maximise Rgen over (0..C)-sets, s = 5p/2.
OUT=${1:-../out/adversary.jsonl}
for p in 17 19 23; do s=$(( 5 * p / 2 )); for C in 4 5; do
  nice -n 19 python3 adversary.py $OUT $p $C $s 4000 1 Rgen; done; done
for p in 29 31 37 41 47; do s=$(( 5 * p / 2 ));
  nice -n 19 python3 adversary.py $OUT $p 5 $s 1500 1 Rgen; done
for p in 29 37; do s=$(( 5 * p / 2 ));
  nice -n 19 python3 adversary.py $OUT $p 4 $s 1500 1 Rgen; done
