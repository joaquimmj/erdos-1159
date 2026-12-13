#!/bin/bash
# F21 transfer schedule (wave-50 deepen item 3). From the note directory: BIN=<dir with lsfix> TMP=<scratch> bash scripts/deepen/run_f21.sh
W=witnesses/deepen; S="1,2,3,4,5"; S10="1,2,3,4,5,6,7,8,9,10"
f() { nice -19 python3 scripts/deepen/f21.py "$@" $W $BIN $TMP; }
for C in 4 5 6; do f 29 $C $S 5; f 43 $C $S 5; done
f 71 6 $S10 20
f 71 5 $S 10
for p in 113 127; do f $p 6 $S 40; f $p 7 $S 10; done
for p in 197 211 239; do f $p 6 $S 30; f $p 7 $S 15; done
