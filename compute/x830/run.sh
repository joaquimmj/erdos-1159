#!/bin/bash
# case 8-30 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1-kept items (todo.txt =
# compute/allt4q/dropd1.py 8 30 --idx; accept with --drop d1): see compute/xcc/NOTE.md
XC=7200 BUDGET=13200 CASE=8-30 DIR=compute/x830 exec bash compute/xcc/run.sh "$@"
