#!/bin/bash
# case 9-30 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1-kept items (todo.txt =
# compute/allt4q/dropd1.py 9 30 --idx; accept with --drop d1): see compute/xcc/NOTE.md
XC=3600 BUDGET=16800 CASE=9-30 DIR=compute/x930 exec bash compute/xcc/run.sh "$@"
