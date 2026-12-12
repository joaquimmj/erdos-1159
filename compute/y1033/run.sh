#!/bin/bash
# case 10-33 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1o+R11d-kept items (todo.txt =
# compute/allt4q/dropd1o.py 10 33 --r11d --idx; accept with --drop d1or11d): see compute/xcc/NOTE.md, compute/allt4q/NOTE.md.
# 1,380 kept items. Suggested chunks 15 = ceil(kept x 2482 s / 6 / (4 x BUDGET)), max 256: 2482 s = mean wall per item of the
# xccl 1.0 calibration (results/xcc_calibration), 6 = low end of the measured 1.0 -> 1.3 speed-up (xcc NOTE §6). XC, BUDGET as compute/x1033.
XC=10800 BUDGET=9600 CASE=10-33 DIR=compute/y1033 exec bash compute/xcc/run.sh "$@"
