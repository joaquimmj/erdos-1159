#!/bin/bash
# case 9-31 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1o+R11d-kept items (todo.txt =
# compute/allt4q/dropd1o.py 9 31 --r11d --idx; accept with --drop d1or11d): see compute/xcc/NOTE.md, compute/allt4q/NOTE.md.
# 14,260 kept items. Suggested chunks 58 = ceil(kept x 1280 s / 6 / (4 x BUDGET)), max 256: 1280 s = mean wall per item of the
# xccl 1.0 calibration (results/xcc_calibration), 6 = low end of the measured 1.0 -> 1.3 speed-up (xcc NOTE §6). XC, BUDGET as compute/x931.
XC=7200 BUDGET=13200 CASE=9-31 DIR=compute/y931 exec bash compute/xcc/run.sh "$@"
