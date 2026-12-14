#!/bin/sh
R=../../../../results
W=../..
rm -f out/gradient_identity.jsonl
run() { python3 -B gradient_identity.py "$@" > /dev/null || echo "FAILED $1"; }
run q7_cap4   7 1 $R/q7_cap4.txt
run q7_s17    7 1 $R/test_sets/q7_cap4_k5_s17.txt
run q11_cap4 11 1 $R/q11_cap4.txt
run q13_cap5 13 1 $R/q13_cap5.txt
run q17_cap5 17 1 $R/q17_cap5.txt
run q19_cap5 19 1 $R/q19_cap5.txt
run p31_K5   31 1 $W/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p31_K5_octa.txt
run p41_K5   41 1 $W/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt
run p47_cap6 47 1 $W/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/PG2_47_cap6_129pts.txt
run SA9       3 2 sa:3
run SA27      3 3 sa:3
run rand13   13 1 random:29:3
run rand31   31 1 random:77:3
