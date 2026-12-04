#!/bin/bash
# 7 F x 4 jobs (first-slope candidates split by index mod 4), sequential on one core
cd "$(dirname "$0")"
for i in 0 1 2 3 4 5 6; do for j in 0 1 2 3; do
  s=$(date +%s.%N); out=$(./tomv $j 4 < in$i.txt); rc=$?
  echo "F=$i rc=$rc t=$(echo "$(date +%s.%N) - $s" | bc | cut -c1-6)s $out"
done; done
