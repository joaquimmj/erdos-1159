#!/bin/sh
# sweep.sh C TIMEOUT OUTFILE : all f at p = 17..47
C=$1; T=$2; OUT=$3
for p in 17 19 23 29 31 37 41 43 47; do
  r=""
  for d in 3 4 5 6; do if [ $(( (p-1) % d )) -eq 0 ]; then r=$d; break; fi; done
  FL="sq inv cube D3 D5 rand3 rand4 rand5 none"
  [ -n "$r" ] && FL="$FL pow$r"
  for f in $FL; do
    s=$(date +%s.%N)
    line=$(timeout $T nice -n 19 python3 fixedf.py $p $f $C 1 --out ${OUT%.txt}_sols.jsonl)
    e=$(date +%s.%N)
    [ -z "$line" ] && line="{\"q\": $p, \"f\": \"$f\", \"C\": $C, \"res\": \"TIMEOUT\", \"wall\": $T}"
    echo "$line" | cut -c1-400 >> $OUT
  done
done
