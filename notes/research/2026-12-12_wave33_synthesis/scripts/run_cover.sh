#!/bin/sh
# Runs curvecover.py on the repo witnesses (run from this memo's directory; paths relative to it).
R=../../..; NR=..; C="nice -n 19 python3 scripts/curvecover.py"
for i in 0 1 2 3 4; do $C 9 q9_set$i json:$NR/2026-12-12_wave30_closure/data/sets_q9.json:$i 20000; done
$C 27 q27_54set json:$NR/2026-12-12_wave30_closure/data/sets_q27.json:0 20000
$C 27 q27_random54 random:54 20000
W=$NR/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit
for f in $(ls $W | grep -E 'PG2_(29|31|37|43)_cap5'); do p=$(echo $f | sed 's/PG2_\([0-9]*\)_.*/\1/'); $C $p $f $W/$f 20000; done
$C 41 p41_cap5_G48 $NR/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/PG2_41_cap5_99pts.txt 20000 2>/dev/null
$C 43 random101 random:101 20000
$C 47 p47_cap6 $NR/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/PG2_47_cap6_148pts.txt 20000
$C 79 p79_cap6 $NR/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/PG2_79_cap6_301pts.txt 10000
$C 79 random301 random:301 10000
$C 101 p101_cap8_free $NR/2026-12-12_wave30_incidence/out/anneal_p101_C8.txt 8000
$C 101 random385 random:385 8000
$C 151 p151_K8_kr3 $NR/2026-12-12_wave24_kcensus/witnesses/p151_K8_kr_3.txt 6000
$C 151 p151_cap9_free $NR/2026-12-12_wave30_incidence/out/anneal_p151_C9.txt 6000
