#!/bin/bash
# calibration of case 11-34 by the xcc route (8 D1-kept items, long cap): see compute/xcc/NOTE.md
XC=19800 BUDGET=600 CASE=11-34 DIR=compute/x1134cal exec bash compute/xcc/run.sh "$@"
