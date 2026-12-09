#!/bin/bash
# calibration sample of case 9-29 for the xcc route (64 random items of todo.txt; same item map as compute/x929): see
# compute/xcc/NOTE.md.  Its XITEM lines count for compute/xcc/accept.py 9 29 like those of compute/x929.
CASE=9-29 DIR=compute/x929cal exec bash compute/xcc/run.sh "$@"
