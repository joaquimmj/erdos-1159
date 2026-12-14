#!/bin/bash
# from repo root: cap-6 wave-50 pipeline at 89, 101; then verify_pairs on the p = 2593 witness
W50=notes/research/2026-12-13_wave50_cap6_71_73/scripts; D=notes/research/2026-12-13_wave56_yes_frontier_trend
for p in 89 101; do python3 $W50/run.py $p 6 ENUM_ALL $D/out/w_p$p 4 2 3 1200 > $D/out/cap6_p$p.log 2>&1; done
python3 compute/sweep/verify_pairs.py $D/witnesses/p2593_K10_singer_11617_0_k1.txt 2593 10 > $D/out/verify_pairs_p2593.txt 2>&1
