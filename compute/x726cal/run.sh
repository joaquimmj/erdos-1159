#!/bin/bash
# calibration of case 7-26 by the xcc route (8 D1-kept items, long cap): see compute/xcc/NOTE.md
XC=19800 BUDGET=600 CASE=7-26 DIR=compute/x726cal exec bash compute/xcc/run.sh "$@"
