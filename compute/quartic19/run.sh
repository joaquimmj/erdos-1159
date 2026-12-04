#!/bin/bash
# Independent re-check of the quartic search at q=19 with results/quartics/independent/qv.c (written without the
# original quartic.c). One job per cross-ratio class: lambda in {2,3,4,8} (chunk index 0..3).
# Prints qv's summary: forms tested, hits (must be 0), best near-miss.
set -e
L=(2 3 4 8); lam=${L[$1]}
gcc -O2 -march=native -o /tmp/qv results/quartics/independent/qv.c
echo "q=19 lambda=$lam"
# 21 (u,v) classes split over the 4 cores
for r in "0 6" "6 11" "11 16" "16 21"; do /tmp/qv search 19 $lam $r > /tmp/qv_${lam}_${r// /_}.txt 2>&1 & done; wait
cat /tmp/qv_*.txt
