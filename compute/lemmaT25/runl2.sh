#!/bin/bash
# usage: TMAX=3 PAR=1 runl2.sh items.txt tag
D=$(cd "$(dirname "$0")" && pwd); cd $D
export GL=${GL:-20000} VL=${VL:-40000} MAXX=${MAXX:-3000000}
xargs -P ${PAR:-1} -I{} bash -c 'python3 itemg.py {} > out/l2_T${TMAX}_{}.txt 2>&1' < $1
