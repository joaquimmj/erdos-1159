#!/bin/bash
# calibration of case 10-32 by the xcc route (8 D1-kept items, long cap): see compute/xcc/NOTE.md
XC=19800 BUDGET=600 CASE=10-32 DIR=compute/x1032cal exec bash compute/xcc/run.sh "$@"
