#!/bin/bash
# case 9-30 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1o+R11d-kept items (todo.txt =
# compute/allt4q/dropd1o.py 9 30 --r11d --idx; accept with --drop d1or11d): see compute/xcc/NOTE.md, compute/allt4q/NOTE.md.
# 8,620 kept items. Suggested chunks 8 = ceil(kept x 350 s / 6 / (4 x BUDGET)), max 256: 350 s = mean wall per item of the
# xccl 1.0 calibration (results/xcc_calibration), 6 = low end of the measured 1.0 -> 1.3 speed-up (xcc NOTE §6). XC, BUDGET as compute/x930.
XC=3600 BUDGET=16800 CASE=9-30 DIR=compute/y930 exec bash compute/xcc/run.sh "$@"
