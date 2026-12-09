#!/bin/bash
# case 10-33 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1-kept items (todo.txt =
# compute/allt4q/dropd1.py 10 33 --idx; accept with --drop d1): see compute/xcc/NOTE.md
XC=10800 BUDGET=9600 CASE=10-33 DIR=compute/x1033 exec bash compute/xcc/run.sh "$@"
