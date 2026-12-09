#!/bin/bash
# case 11-34 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1-kept items (todo.txt =
# compute/allt4q/dropd1.py 11 34 --idx; accept with --drop d1): see compute/xcc/NOTE.md
XC=14400 BUDGET=6000 CASE=11-34 DIR=compute/x1134 exec bash compute/xcc/run.sh "$@"
