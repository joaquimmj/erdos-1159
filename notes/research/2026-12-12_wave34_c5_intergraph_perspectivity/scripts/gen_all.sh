#!/bin/bash
# Generates all witness files used in the memo (run from scripts/). Output: ../data/*.jsonl
cd "$(dirname "$0")"
D=../data
for pc in "3 2 4" "7 1 4" "11 1 5" "13 1 5" "11 1 6" "13 1 6"; do
  set -- $pc; f=$D/sat_q$(( $1 ** $2 ))_C$3.jsonl; : > $f
  for s in $(seq 1 50); do timeout 20 nice -n 19 python3 gen_sat.py $1 $2 $3 $s >> $f; done
done
for pc in "11 5 30" "13 5 30" "13 6 30" "17 6 60" "19 6 60" "23 7 200" "23 8 60" "29 14 60" "31 16 60"; do
  set -- $pc; f=$D/ls_p$1_C$2.jsonl
  timeout $3 nice -n 19 ./ls $1 $2 7 50 200000 100 | python3 -c "
import sys, json
for k, l in enumerate(sys.stdin): print(json.dumps(dict(q=$1, p=$1, r=1, C=$2, seed=k, S=json.loads(l))))" > $f
done
