#!/bin/sh
# Run from scripts/ after run_all.sh. Outputs ../data/analysis_q9.jsonl, curves.jsonl, moments.jsonl
cd "$(dirname "$0")"
nice -n 19 python3 analyze.py 9 4 ../data/baer_q9.txt ../data/ls_q9_C4_s1.txt ../data/ls_q9_C4_s2.txt ../data/ls_q9_C4_s3.txt > ../data/analysis_q9.jsonl
: > ../data/curves.jsonl
for spec in "13 5 ../data/ls_q13_C5_s1.txt" "23 6 ../data/ls_q23_C6_s1.txt" "27 6 ../data/ls_q27_C6_s1.txt" "29 6 ../data/ls_q29_C6_s1.txt" "31 6 ../data/ls_q31_C6_s1.txt ../data/ls_q31_C6_s2.txt" "41 5 ../data/repo_p41_K5.txt"; do
  set -- $spec; q=$1; C=$2; shift 2
  nice -n 19 python3 curves.py $q $C 4000 "$@" >> ../data/curves.jsonl
done
: > ../data/moments.jsonl
for spec in "9 4 ../data/baer_q9.txt ../data/ls_q9_C4_s1.txt" "13 5 ../data/ls_q13_C5_s1.txt ../data/ls_q13_C5_s2.txt" "19 6 ../data/ls_q19_C6_s1.txt" "27 6 ../data/ls_q27_C6_s1.txt" "31 6 ../data/ls_q31_C6_s1.txt" "41 5 ../data/repo_p41_K5.txt"; do
  set -- $spec; q=$1; C=$2; shift 2
  nice -n 19 python3 moments.py $q $C 100000 "$@" >> ../data/moments.jsonl
done
