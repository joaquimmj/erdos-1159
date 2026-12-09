#!/bin/bash
# case 8-27 by the xcc route (xccl + lrat-check-strict + lrat-trim on the direct CNF), D1-kept items (todo.txt =
# compute/allt4q/dropd1.py 8 27 --idx; accept with --drop d1): see compute/xcc/NOTE.md
XC=3600 BUDGET=16800 CASE=8-27 DIR=compute/x827 exec bash compute/xcc/run.sh "$@"
