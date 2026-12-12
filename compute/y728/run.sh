#!/bin/bash
# case 7-28 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1o+R11d-kept items (todo.txt =
# compute/allt4q/dropd1o.py 7 28 --r11d --idx; accept with --drop d1or11d): see compute/xcc/NOTE.md, compute/allt4q/NOTE.md.
# 28,280 kept items. Suggested chunks 11 = ceil(kept x 154 s / 6 / (4 x BUDGET)), max 256: 154 s = mean wall per item of the
# xccl 1.0 calibration (results/xcc_calibration), 6 = low end of the measured 1.0 -> 1.3 speed-up (xcc NOTE §6). XC, BUDGET as compute/x728.
XC=3600 BUDGET=16800 CASE=7-28 DIR=compute/y728 exec bash compute/xcc/run.sh "$@"
