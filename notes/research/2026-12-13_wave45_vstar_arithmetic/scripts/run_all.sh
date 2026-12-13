#!/bin/bash
# Regenerate every verdict of this memo.  BIN = directory with cadical (3.1.0), lrat-check
# (drat-trim repository) and kissat; WORK = scratch directory OUTSIDE the repository
# (LRAT proofs reach ~330 MB per cube and are deleted after checking; only sha256 is kept).
# Usage: bash run_all.sh BIN WORK     (run from this scripts/ directory; ~45 CPU-min total)
BIN=$1; WORK=$2; O=../out
N="nice -n 19"
$N python3 pairing.py 7 2 > $O/pairing_q7.txt
$N python3 pairing.py 8 4 > $O/pairing_q8.txt
$N python3 pairing.py 11 3 > $O/pairing_q11.txt
# q = 8, V = 8/9 and 14/9 classes (certified), V = 2 classes
# NOTE (review R4): the recorded out/q8_s0_a0-8-1-0.cnc.jsonl comes from a run WITHOUT frob (x0 cubes 0 and 1,
# i.e. (0,2) and (0,3), one per Frobenius orbit). This frob line emits sorted cube literals, so its cube-CNF sha256
# prefixes are 01558562... and 777a4edf... instead of the recorded ebd190d7... and 44432371... (same cubes,
# different CNF byte order).
$N python3 cnc.py 8 0 0,8,1,0 200 $BIN $WORK x0 frob > $O/q8_s0_a0-8-1-0.cnc.jsonl
$N python3 cnc.py 8 0 1,8,0,0 200 $BIN $WORK frob > $O/q8_s0_a1-8-0-0.cnc.jsonl
$N python3 cnc.py 8 0 0,7,2,0 200 $BIN $WORK x0 frob > $O/q8_s0_a0-7-2-0.cnc.jsonl
$N python3 cnc.py 8 0 2,7,0,0 150 $BIN $WORK frob > $O/q8_s0_a2-7-0-0.cnc.jsonl
$N python3 cnc.py 8 0 1,7,1,0 200 $BIN $WORK x0 frob > $O/q8_s0_a1-7-1-0.cnc.jsonl
$N python3 cnc.py 8 0 3,6,0,0 150 $BIN $WORK frob > $O/q8_s0_a3-6-0-0.cnc.jsonl
$N python3 cnc.py 8 0 0,6,3,0 170 $BIN $WORK x0 frob budget=330 > $O/q8_s0_a0-6-3-0.cnc.jsonl
for x in "8 0 0,3,6,0" "8 0 6,3,0,0"; do $N python3 cnc.py $x 40 $BIN $WORK frob budget=60 | tail -1; done > $O/q8_lp_V2_certify.jsonl
# q = 8, V = 26/9 and 32/9 partial runs
$N python3 cnc.py 8 0 3,5,1,0 60 $BIN $WORK frob budget=120 > $O/q8_s0_a3-5-1-0.cnc.jsonl
$N python3 cnc.py 8 0 2,6,1,0 60 $BIN $WORK frob budget=120 > $O/q8_s0_a2-6-1-0.cnc.jsonl
$N python3 solve_one.py 8 1 0,0,6,3 60 $BIN $WORK solver=kissat > $O/q8_s1_a0-0-6-3.kissat.txt
# q = 7: the three HiGHS-only exclusions of W43 (and their Lemma-P partners)
for x in "7 0 6,2,0,0" "7 0 5,3,0,0" "7 1 0,6,2,0" "7 1 0,5,3,0"; do $N python3 cnc.py $x 30 $BIN $WORK nocube | tail -1; done > $O/q7_lp_only_certify.jsonl
# q = 11 probe, small-q U2 controls, polynomial U2 family
$N python3 cnc.py 11 0 1,10,1,0 120 $BIN $WORK nocube > $O/q11_s0_a1-10-1-0.cnc.jsonl
for x in "3 0 0,4,0,0" "4 0 0,5,0,0" "5 0 0,6,0,0" "9 0 0,10,0,0"; do $N python3 cnc.py $x 30 $BIN $WORK nocube | tail -2; done > $O/u2_small_q.txt
for q in 5 7 8 9 11 16; do $N python3 u2_poly.py $q 3 | tail -2; done > $O/u2_poly.txt
