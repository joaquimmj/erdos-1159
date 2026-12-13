#!/bin/sh
# sweep_ls.sh SECS OUT : local search, p = 17..47, C = 6 then 5, all f
S=$1; OUT=$2
for C in 6 5; do
for p in 17 19 23 29 31 37 41 43 47; do
  r=""
  for d in 3 4 5 6; do if [ $(( (p-1) % d )) -eq 0 ]; then r=$d; break; fi; done
  FL="none sq inv cube D3 D5 rand3 rand4 rand5"
  [ -n "$r" ] && FL="$FL pow$r"
  for f in $FL; do
    nice -n 19 python3 run_ls.py $p $f $C $S 1 1 --out ${OUT%.txt}_sols.jsonl >> $OUT
  done
  nice -n 19 python3 run_ls.py $p rand3 $C $S 1 2 --out ${OUT%.txt}_sols.jsonl >> $OUT
done
done
