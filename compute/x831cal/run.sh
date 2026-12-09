#!/bin/bash
# calibration of case 8-31 by the xcc route (8 D1-kept items, long cap): see compute/xcc/NOTE.md
XC=19800 BUDGET=600 CASE=8-31 DIR=compute/x831cal exec bash compute/xcc/run.sh "$@"
