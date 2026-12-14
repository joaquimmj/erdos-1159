#!/bin/sh
W=../..
A=$W/2026-12-13_wave52_asymmetric_witnesses/witnesses/p59_C7_f1_r0.txt
B=$W/2026-12-13_wave52_asymmetric_witnesses/witnesses/p103_C8_f1_r0.txt
rm -f out/prune_minimal.jsonl
python3 -B prune_minimal.py binary32 2 5 binary 1 random
python3 -B prune_minimal.py binary32 2 5 binary 1 greedy
python3 -B prune_minimal.py binary128 2 7 binary 1 greedy
python3 -B prune_minimal.py p59_C7 59 1 $A 1 greedy
python3 -B prune_minimal.py p59_C7x2 59 1 $A+$A 1 random
python3 -B prune_minimal.py p59_C7x2 59 1 $A+$A 1 greedy
python3 -B prune_minimal.py p103_C8 103 1 $B 1 greedy
python3 -B prune_minimal.py p103_C8x2 103 1 $B+$B 1 greedy
