#!/bin/sh
# Tangent statistics on stored sets (prime witnesses, non-prime models, random controls).
R=../../../../results
W=../..
rm -f out/tangent_stats.jsonl
run() { python3 -B tangent_stats.py "$@" > /dev/null || echo "FAILED $1"; }
run q7_cap4      7 1 $R/q7_cap4.txt
run q7_s17       7 1 $R/test_sets/q7_cap4_k5_s17.txt
run q11_cap4    11 1 $R/q11_cap4.txt
run q13_cap5    13 1 $R/q13_cap5.txt
run q17_cap5    17 1 $R/q17_cap5.txt
run q19_cap5    19 1 $R/q19_cap5.txt
run p31_K5      31 1 $W/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p31_K5_octa.txt
run p41_K5      41 1 $W/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt
run p47_cap6    47 1 $W/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/PG2_47_cap6_129pts.txt
run p59_C7      59 1 $W/2026-12-13_wave52_asymmetric_witnesses/witnesses/p59_C7_f1_r0.txt
run p67_cap6    67 1 $W/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/PG2_67_cap6_217pts.txt
run p71_C7      71 1 $W/2026-12-13_wave52_asymmetric_witnesses/witnesses/p71_C7_f1_r0.txt
run p79_cap6    79 1 $W/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/PG2_79_cap6_301pts.txt
run p103_C8    103 1 $W/2026-12-13_wave52_asymmetric_witnesses/witnesses/p103_C8_f1_r0.txt
run p139_C9    139 1 $W/2026-12-13_wave52_asymmetric_witnesses/witnesses/p139_C9_f1_r0.txt
run p151_K8    151 1 $W/2026-12-12_wave24_kcensus/witnesses/p151_K8_kr_3.txt
run p193_K8    193 1 $W/2026-12-12_wave24_kcensus/witnesses/p193_K8_kr_3.txt
run p401_K9    401 1 $W/2026-12-12_wave25_structure/witnesses/p401_K9_krmu_m4_r3.txt
# non-prime models
run SA9          3 2 sa:3
run SA27         3 3 sa:3
run SA81         3 4 sa:3
run binary32     2 5 binary
run binary128    2 7 binary
# random controls (not blocking), sizes matched to p59_C7 and p103_C8
run rand59      59 1 random:208:1
run rand103    103 1 random:392:1
