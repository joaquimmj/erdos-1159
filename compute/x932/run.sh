#!/bin/bash
# case 9-32 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1-kept items (todo.txt =
# compute/allt4q/dropd1.py 9 32 --idx; accept with --drop d1): see compute/xcc/NOTE.md
XC=7200 BUDGET=13200 CASE=9-32 DIR=compute/x932 exec bash compute/xcc/run.sh "$@"
