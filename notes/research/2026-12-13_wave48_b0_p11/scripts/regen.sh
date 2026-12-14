#!/bin/sh
# Regenerate all W48-b0-p11 data.  Needs python3 with python-sat and numpy, gcc, and in BIN:
# cadical (3.1.0), lrat-check (drat-trim repository), kissat (4.0.4), drat-trim.
# WORK must be a scratch directory OUTSIDE the repository (text LRAT proofs of about 15-40 MB per subcube are
# written there, checked, hashed and deleted).
# usage: scripts/regen.sh BIN WORK      (run from the memo directory)
set -e
BIN=$1; WORK=$2
mkdir -p "$WORK/lw" "$WORK/bw"
gcc -O2 -o "$WORK/enum_mom" scripts/enum_mom.c
# calibration of the enumerator (q = 5: 142+158+158+142 = 600 models; q = 7: none; q = 9 branch v = 1: 168)
for v in 1 2 3 4; do python3 scripts/run_mom.py "$WORK/enum_mom" 5 4 1 0:0,1 1:0,$v; done
python3 scripts/run_mom.py "$WORK/enum_mom" 7 4 1 0:0,1 1:0,1
python3 scripts/run_mom.py "$WORK/enum_mom" 9 4 1 0:0,1 1:0,1
# Lemma-P cube coverage at q = 5, 9 (expect 10 and 7 G-orbits)
python3 scripts/lemma_p_check.py "$WORK/enum_mom" 5
python3 scripts/lemma_p_check.py "$WORK/enum_mom" 9
# binomial encoding calibration (q = 5 model counts 142, 158, 158, 142)
for v in 1 2 3 4; do python3 scripts/count_binom.py 5 4 0:0,1 1:0,$v; done
# main run: 12 cubes x 55 subcubes, CaDiCaL --lrat + lrat-check (about 75 CPU-min)
nice -n 19 python3 scripts/run_lrat_cubes.py "$BIN" "$WORK/lw" data/lrat_cubes.jsonl 2 600
# independent re-check of cube 0 (binomial encoding, split column 10, kissat + drat-trim)
nice -n 19 python3 scripts/run_binom_recheck.py "$BIN" "$WORK/bw" data/binom_recheck_cube0.jsonl 0 10 2
python3 scripts/summarize.py > data/summary.txt
