#!/bin/sh
# angles (a)/(c): explicit R_1 lower bounds and two-success triple counts; appends to out/rk_recip.jsonl
python3 -B rk_recip.py q7_cap4 7 1 /home/user/erdos-1159/results/q7_cap4.txt
python3 -B rk_recip.py q11_cap4 11 1 /home/user/erdos-1159/results/q11_cap4.txt
python3 -B rk_recip.py q11_rand21 11 1 random:21:1
python3 -B rk_recip.py q17_cap5 17 1 /home/user/erdos-1159/results/q17_cap5.txt
python3 -B rk_recip.py q17_rand44 17 1 random:44:1
python3 -B rk_recip.py q19_cap5 19 1 /home/user/erdos-1159/results/q19_cap5.txt
python3 -B rk_recip.py q19_rand50 19 1 random:50:1
python3 -B rk_recip.py q27_SA_t3 3 3 sa:3
python3 -B rk_recip.py q27_rand55 3 3 random:55:1
python3 -B rk_recip.py q32_binary 2 5 binary
python3 -B rk_recip.py q32_rand157 2 5 random:157:1
python3 -B rk_recip.py p41_K5 41 1 /home/user/erdos-1159/notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt
python3 -B rk_recip.py p41_rand99 41 1 random:99:1
python3 -B rk_recip.py p59_C7_asym 59 1 /home/user/erdos-1159/notes/research/2026-12-13_wave52_asymmetric_witnesses/witnesses/p59_C7_f1_r0.txt
python3 -B rk_recip.py p59_rand208 59 1 random:208:1
python3 -B rk_recip.py p71_C7_asym 71 1 /home/user/erdos-1159/notes/research/2026-12-13_wave52_asymmetric_witnesses/witnesses/p71_C7_f1_r0.txt
