#!/bin/sh
# Main sweep (from this scripts/ directory). Builds planes, runs tabu (vt) and annealing (vc), one core, nice 19.
set -e
gcc -O2 -o vt vt.c; gcc -O2 -o vc vc.c -lm
mkdir -p ../data/planes ../data/runs
for q in 7 11 13 16 17 19 23 25 27 29 31; do [ -f ../data/planes/pg$q.txt ] || nice -n 19 python3 gen_plane.py $q ../data/planes/pg$q.txt; done
for spec in 7:10 11:10 13:60 16:120 17:120 19:150 23:180 25:180 27:180 29:240 31:240; do
  q=${spec%%:*}; t=${spec##*:}
  nice -n 19 ./vt ../data/planes/pg$q.txt $t 1 ../data/runs/vt_q$q
done
for q in 13 16 17 19 23 25 27 29 31; do
  nice -n 19 ./vc ../data/planes/pg$q.txt 60 1 ../data/runs/vc_q$q 2 0.15 30000
done
