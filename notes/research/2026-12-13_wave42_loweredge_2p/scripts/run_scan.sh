#!/bin/sh
# min-size scan: one core, nice 19.  Output: ../data/scan.txt
# (17 6) added after review R8; the stored scan.txt predates it. ls_min writes one file per size reached, and the
# run is time-limited, so the smallest size reached depends on machine speed.
cd "$(dirname "$0")"
[ -x ls_min ] || gcc -O2 -o ls_min ls_min.c
for pc in "17 6" "19 6" "23 6" "23 7" "29 6" "29 7" "29 8" "31 6" "31 8" "37 6" "37 8" "41 8" "43 8" "47 8" "53 8" "53 10"; do
  set -- $pc
  nice -n 19 ./ls_min $1 $2 $(( 2*$1 + $1/2 )) 1 30 ../data/ls | tail -2
done > ../data/scan.txt 2>&1
