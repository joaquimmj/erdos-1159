#!/bin/bash
# Regenerate every verdict of this memo (wave 48, V*(8) close).
#   BIN  = directory with cadical (3.1.0) and lrat-check (drat-trim repository)
#   WORK = scratch directory OUTSIDE the repository.  LRAT proofs (<= 11.3 MB per cube, 27.7 GB in total) are
#          written there one at a time, checked, and deleted; `keep=MB` keeps gzipped copies in WORK/keep.
#          Only sha256 values are recorded in ../out.
# Usage (from this scripts/ directory): bash run_all.sh BIN WORK
# Cost: about 122 CPU-min in total (solve + LRAT check, as recorded); each class is split in two parts (part=i/2) that run on two cores.
BIN=$1; WORK=$2; O=../out
N="nice -n 19"
mkdir -p $WORK
run2 () {  # sigma profile tag extra-options...
  sg=$1; a=$2; tag=$3; shift 3
  for i in 0 1; do $N python3 cnc3.py 8 $sg $a 600 $BIN $WORK "$@" frob part=$i/2 > $O/q8_s${sg}_a${tag}_p$i.jsonl & done; wait
}
# V = 2: the open class of W45 (both Lemma-P sides) and the HiGHS-only class
run2 0 0,6,3,0 0-6-3-0_v01 verts=0,1 keep=200
run2 1 0,0,6,3 0-0-6-3_v01 verts=0,1
run2 0 0,3,6,0 0-3-6-0_v01 verts=0,1
# V = 20/9
run2 0 0,5,4,0 0-5-4-0_v01 verts=0,1
run2 0 0,4,5,0 0-4-5-0_v01 verts=0,1
$N python3 cnc3.py 8 0 4,5,0,0 120 $BIN $WORK frob > $O/q8_s0_a4-5-0-0.jsonl
$N python3 cnc3.py 8 0 5,4,0,0 120 $BIN $WORK frob > $O/q8_s0_a5-4-0-0.jsonl
# V = 26/9
run2 0 1,6,2,0 1-6-2-0_v01 verts=0,1
run2 0 2,6,1,0 2-6-1-0_v01 verts=0,1
# V = 32/9
run2 0 0,8,0,1 0-8-0-1_v01 verts=0,1
run2 1 1,0,8,0 1-0-8-0_v01 verts=0,1
run2 1 1,5,3,0 1-5-3-0_v01 verts=0,1
run2 0 1,5,3,0 1-5-3-0_v01 verts=0,1
run2 0 3,5,1,0 3-5-1-0_v01 verts=0,1
run2 0 0,3,5,1 0-3-5-1_v01 verts=0,1
# Aggregates (completeness of the cube list + aggregate sha256 per class)
for c in s0_a0-6-3-0_v01 s1_a0-0-6-3_v01 s0_a0-3-6-0_v01 s0_a0-5-4-0_v01 s0_a0-4-5-0_v01 s0_a4-5-0-0 \
         s0_a5-4-0-0 s0_a1-6-2-0_v01 s0_a2-6-1-0_v01 s0_a0-8-0-1_v01 s0_a1-5-3-0_v01 s0_a3-5-1-0_v01 \
         s1_a1-0-8-0_v01 s1_a1-5-3-0_v01 s0_a0-3-5-1_v01; do python3 agg.py $O/q8_${c}*.jsonl; done > $O/aggregates.jsonl
# Cube-cover tests (exhaustive at q = 4, 5; capped model samples at q = 8, 9) and the V = 4 witness
for x in "4 0 0,5,0,0 0,1,2 100000" "4 1 0,0,5,0 0,1 100000" "5 0 0,6,0,0 0,1 100000" \
         "9 0 0,10,0,0 0,1 300" "8 0 2,5,2,0 0,1 100" "8 1 0,2,5,2 0,1 100"; do
  $N python3 test_cover.py $x; done > $O/test_cover.txt
python3 check_witness.py 8 ../../2026-12-13_wave43_pencil_variance_ladder/out/q8_V4_s0_a2-5-2-0.set > $O/witness_V4.txt
# NOTE: the recorded runs used per-cube timeouts of 120-600 s and wall budgets (budget=...); no cube came close
# (max solve 16.4 s over all 4970 recorded cubes), so the timeouts do not affect the recorded hashes.
