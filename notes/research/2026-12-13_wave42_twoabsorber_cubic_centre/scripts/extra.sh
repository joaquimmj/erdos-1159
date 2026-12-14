#!/bin/sh
# Follow-up runs (one core, nice 19). Run from the memo directory: sh scripts/extra.sh
cc -O2 -o scripts/ls3 scripts/ls3.c || exit 1
o=data/extra.txt; : > $o
echo "# A: 60 s runs, C=6" >> $o
for p in 41 53; do for m in 0 1; do for s in 11 12; do nice -n 19 scripts/ls3 $p $m 6 60 $s data/sols.txt 0.01 0 >> $o; done; done; done
echo "# B: extra seeds p=47 C=6, 8 s" >> $o
for m in 0 1; do for s in 4 5 6 7 8; do nice -n 19 scripts/ls3 47 $m 6 8 $s data/sols.txt 0.01 0 >> $o; done; done
echo "# C: UNRES with size cap 3p (p=41: 123, p=43: 129) and 3p-3, C=6, 8 s" >> $o
for s in 1 2 3; do nice -n 19 scripts/ls3 41 2 6 8 $s data/sols.txt 0.01 0 123 >> $o; nice -n 19 scripts/ls3 41 2 6 8 $s data/sols.txt 0.01 0 120 >> $o; done
for s in 1 2 3; do nice -n 19 scripts/ls3 43 2 6 8 $s data/sols.txt 0.01 0 129 >> $o; nice -n 19 scripts/ls3 43 2 6 8 $s data/sols.txt 0.01 0 126 >> $o; done
echo DONE >> $o
