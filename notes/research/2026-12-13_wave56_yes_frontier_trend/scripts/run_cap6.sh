#!/bin/bash
# cap-6 dg/gl2t family sweep (wave-50 pipeline, unchanged, called in place) at p = 83, 89, 97, 101.
# usage (from repo root): BIN=<dir with lsinv> TMP=<scratch> bash <this dir>/scripts/run_cap6.sh <outdir>
W50=notes/research/2026-12-13_wave50_cap6_71_73/scripts
for p in 83 89 97 101; do
  python3 $W50/run.py $p 6 ENUM_ALL $1/w_p$p 4 2 3 1200 > $1/cap6_p$p.log 2>&1
done
