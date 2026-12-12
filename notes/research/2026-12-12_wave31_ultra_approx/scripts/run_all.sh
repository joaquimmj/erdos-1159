#!/bin/sh
# Run from scripts/. Results: ../data/analysis.jsonl
cd "$(dirname "$0")"
out=../data/analysis.jsonl; : > $out
nice -n 19 python3 analyze.py 9 4 ../data/baer_q9.txt ../data/ls_q9_C4_s1.txt ../data/ls_q9_C4_s2.txt ../data/ls_q9_C4_s3.txt >> $out
nice -n 19 python3 analyze.py 13 5 ../data/ls_q13_C5_s1.txt ../data/ls_q13_C5_s2.txt ../data/ls_q13_C5_s3.txt >> $out
nice -n 19 python3 analyze.py 17 5 ../data/ls_q17_C5_s1.txt ../data/ls_q17_C5_s2.txt >> $out
nice -n 19 python3 analyze.py 19 6 ../data/ls_q19_C6_s1.txt >> $out
nice -n 19 python3 analyze.py 23 6 ../data/ls_q23_C6_s1.txt >> $out
nice -n 19 python3 analyze.py 27 6 ../data/ls_q27_C6_s1.txt ../data/ls_q27_C6_s2.txt >> $out
nice -n 19 python3 analyze.py 29 6 ../data/ls_q29_C6_s1.txt >> $out
nice -n 19 python3 analyze.py 31 6 ../data/ls_q31_C6_s1.txt >> $out
nice -n 19 python3 analyze.py 41 5 ../data/repo_p41_K5.txt >> $out
