#!/bin/sh
# Sweep driver (one core, nice 19). Run from the memo directory:  sh scripts/sweep.sh
# Output: data/sweep.txt  (columns: q mode C seed solved best_cost best_nviol size time iters minload maxload)
#         data/sols.txt   (solved sets, point ids as in ls3.c)
cc -O2 -o scripts/ls3 scripts/ls3.c || exit 1
T=8; NZ=0.01; TN=0
out=data/sweep.txt; : > $out; : > data/sols.txt
run() { nice -n 19 scripts/ls3 $1 $2 $3 $T $4 data/sols.txt $NZ $TN >> $out; }
for p in 17 19 23 29 31 37; do for m in 0 1 2; do for s in 1 2 3; do run $p $m 5 $s; done; done; done
for p in 17 23 29 31 37 41 43 47 53 59 61; do for m in 0 1 2 3; do for s in 1 2 3; do run $p $m 6 $s; done; done; done
for p in 31 37 41 43 47 53 59 61; do for m in 0 1 2; do for s in 1 2 3; do run $p $m 7 $s; done; done; done
for C in 4 5; do for m in 0 1 2; do for s in 1 2 3; do run 9 $m $C $s; done; done; done
for C in 4 5 6; do for m in 0 4 1 2; do for s in 1 2 3; do run 27 $m $C $s; done; done; done
echo DONE >> $out
