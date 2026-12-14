#!/bin/bash
# Regenerates every file in ../out.  Needs: python3 with pysat, ortools, scipy; CaDiCaL (3.1 used) and drat-trim.
# CNF and DRAT files are written to $WORK, which must be OUTSIDE the repository; DRAT proofs are deleted after
# checking (only sha256 prefixes are kept in the logs).  One core, nice 19; total about 25 CPU-minutes.
# usage: CADICAL=/path/cadical DRATTRIM=/path/drat-trim WORK=/scratch/dir bash regen.sh
set -e
cd "$(dirname "$0")"
export DRAT=1
python3 run_relax.py 7 'V<2' 1-inf,0-4,1-6,1-5 60 > ../out/windows_q7.txt
for q in 5 7 9; do python3 run_relax.py $q U 1-4 120; done > ../out/windows_exact_U.txt
python3 run_twopoint.py 7 'V<2' 60 > ../out/twopoint_q7.txt
python3 run_twopoint.py 5 U 60 > ../out/twopoint_q5.txt
python3 run_twopoint.py 9 U 60 > ../out/twopoint_q9.txt
for c in "5 0 0,6,0,0" "5 1 0,0,6,0" "7 0 0,8,0,0" "7 1 0,0,8,0"; do for md in exact F3 block; do python3 f3_dual.py $c $md 300; done; done > ../out/f3_dual.txt
python3 -c "
from profiles import profiles
for d in profiles(7)[0]:
    if d['Vsum'] < 2: print(d['sigma'], ','.join(map(str, d['a'])))" | while read sg a; do python3 f3_dual.py 7 $sg $a F3 60; done >> ../out/f3_dual.txt
