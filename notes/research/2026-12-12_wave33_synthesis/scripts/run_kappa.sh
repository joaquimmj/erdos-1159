#!/bin/sh
NR=..; C="nice -n 19 python3 scripts/kappa.py"
for i in 0 1 2 3 4; do $C 9 q9_set$i json:$NR/2026-12-12_wave30_closure/data/sets_q9.json:$i; done
$C 27 q27_54set json:$NR/2026-12-12_wave30_closure/data/sets_q27.json:0
$C 7 q7_cap4 $NR/2026-12-12_wave30_closure/data/q7_cap4.txt
$C 11 q11_Klein $NR/2026-12-12_wave30_closure/data/q11_cap4.txt
$C 13 q13_cap5 $NR/2026-12-12_wave30_closure/data/q13_cap5.txt
$C 17 q17_cap5 $NR/2026-12-12_wave30_closure/data/q17_cap5.txt
$C 19 q19_cap5 $NR/2026-12-12_wave30_closure/data/q19_cap5.txt
W=$NR/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit
for f in PG2_23_cap5_s53_1.txt PG2_29_cap5_s78_1.txt PG2_31_cap5_s77_1.txt PG2_37_cap5_s84_1.txt PG2_43_cap5_s101_1.txt; do p=$(echo $f | sed 's/PG2_\([0-9]*\)_.*/\1/'); [ -f $W/$f ] && $C $p $f $W/$f; done
$C 47 p47_cap6 $NR/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/PG2_47_cap6_148pts.txt
