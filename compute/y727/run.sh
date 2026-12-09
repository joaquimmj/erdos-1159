#!/bin/bash
# case 7-27 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1o+R11d-kept items (todo.txt =
# compute/allt4q/dropd1o.py 7 27 --r11d --idx; accept with --drop d1or11d): see compute/xcc/NOTE.md, compute/allt4q/NOTE.md.
# 179,960 kept items. Suggested chunks 43 = ceil(kept x 95 s / 6 / (4 x BUDGET)), max 256: 95 s = mean wall per item of the
# xccl 1.0 calibration (results/xcc_calibration), 6 = low end of the measured 1.0 -> 1.3 speed-up (xcc NOTE §6). XC, BUDGET as compute/x727.
XC=3600 BUDGET=16800 CASE=7-27 DIR=compute/y727 exec bash compute/xcc/run.sh "$@"
