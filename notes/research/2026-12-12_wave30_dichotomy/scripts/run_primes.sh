#!/bin/sh
# runs corr.py on the repo witnesses (paths relative to the repo root passed as $1)
R=$1; NR=$R/notes/research; O=$(dirname $0)/../out
cd $(dirname $0)
for spec in "13 5 $R/results/q13_cap5.txt" "17 5 $R/results/q17_cap5.txt" "19 5 $R/results/q19_cap5.txt"   "47 6 $NR/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/PG2_47_cap6_148pts.txt"   "79 6 $NR/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/PG2_79_cap6_301pts.txt"   "101 8 $NR/2026-12-12_wave30_incidence/out/anneal_p101_C8.txt"   "101 4 conics:2"   "151 9 $NR/2026-12-12_wave30_incidence/out/anneal_p151_C9.txt"   "197 7 $NR/2026-12-10_wave9_construct_triangle/W9-construct/twit/torus_p197_r19_C7.txt"   "211 8 $NR/2026-12-12_wave23_largep/witnesses/p211_K8_singer_39_1.txt"   "233 8 $NR/2026-12-12_wave23_largep/witnesses/p233_K8_kr_3.txt"   "461 8 $NR/2026-12-12_wave25_cap8_401/witnesses/p461_K8_singer_571_1.txt"; do
  set -- $spec
  echo "### p=$1 C=$2 $(basename $3) $(date +%s)"
  nice -n 19 python3 corr.py $1 1 $2 $3 3
done
