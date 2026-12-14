#!/bin/sh
# adversarial maximisation of Rgen / N3 over (0..C)-sets, s ~ 2.5 p (window centre), C = 4 and 5.
OUT=${1:-../out/adversary.jsonl}
for p in 11 13 17 19 23 29 31 37 41 47; do
  s=$(( 5 * p / 2 ))
  it=$(( 120000 / p ))
  for C in 4 5; do
    for obj in Rgen N3; do
      for seed in 1 2; do
        nice -n 19 python3 adversary.py $OUT $p $C $s $it $seed $obj
      done
    done
  done
done
