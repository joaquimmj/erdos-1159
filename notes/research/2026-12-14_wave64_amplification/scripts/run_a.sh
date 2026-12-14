#!/bin/sh
# angle (a) batch; appends to out/rk_stats.jsonl
python3 -B rk_stats.py q7_cap4 7 1 /home/user/erdos-1159/results/q7_cap4.txt
python3 -B rk_stats.py q7_rand16 7 1 random:16:1
python3 -B rk_stats.py q11_cap4 11 1 /home/user/erdos-1159/results/q11_cap4.txt
python3 -B rk_stats.py q11_rand21 11 1 random:21:1
python3 -B rk_stats.py q17_cap5 17 1 /home/user/erdos-1159/results/q17_cap5.txt
python3 -B rk_stats.py q17_rand44 17 1 random:44:1
python3 -B rk_stats.py q19_cap5 19 1 /home/user/erdos-1159/results/q19_cap5.txt
python3 -B rk_stats.py q19_rand50 19 1 random:50:1
python3 -B rk_stats.py q27_SA_t3 3 3 sa:3
python3 -B rk_stats.py q27_rand55 3 3 random:55:1
python3 -B rk_stats.py q32_binary 2 5 binary
python3 -B rk_stats.py q32_rand157 2 5 random:157:1
python3 -B rk_stats.py p41_K5 41 1 /home/user/erdos-1159/notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt 40
python3 -B rk_stats.py p59_K7 59 1 /home/user/erdos-1159/notes/research/2026-12-11_sweep_p41_151/witnesses/p59_K7.txt 30
python3 -B rk_stats.py p59_C7_asym 59 1 /home/user/erdos-1159/notes/research/2026-12-13_wave52_asymmetric_witnesses/witnesses/p59_C7_f1_r0.txt 30
python3 -B rk_stats.py p71_C7_asym 71 1 /home/user/erdos-1159/notes/research/2026-12-13_wave52_asymmetric_witnesses/witnesses/p71_C7_f1_r0.txt 24
python3 -B rk_stats.py p103_C8_asym 103 1 /home/user/erdos-1159/notes/research/2026-12-13_wave52_asymmetric_witnesses/witnesses/p103_C8_f1_r0.txt 12
