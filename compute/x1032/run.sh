#!/bin/bash
# case 10-32 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1-kept items (todo.txt =
# compute/allt4q/dropd1.py 10 32 --idx; accept with --drop d1): see compute/xcc/NOTE.md
XC=7200 BUDGET=12000 CASE=10-32 DIR=compute/x1032 exec bash compute/xcc/run.sh "$@"
