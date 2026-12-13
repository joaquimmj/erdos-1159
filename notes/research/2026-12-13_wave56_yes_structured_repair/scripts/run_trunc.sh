#!/bin/sh
# repair of truncated frontier witnesses: target cap F-1, fixed skeleton (pure repair) and free (seeded) mode
# usage: run_trunc.sh p F secs
p=$1; F=$2; s=$3; K=$((F-1))
cd "$(dirname "$0")/.."
for mode in 1 0; do
  nice -n 19 scripts/sr data/pg$p.D repair data/t$p.idx $K 1 $s $mode runs/rt${p}_K${K}_f$mode.txt | tail -1 | sed "s/^/p=$p /"
done
nice -n 19 scripts/sr data/pg$p.D repair runs/empty.txt $K 1 $s 0 runs/rc${p}_K${K}.txt | tail -1 | sed "s/^/p=$p control /"
