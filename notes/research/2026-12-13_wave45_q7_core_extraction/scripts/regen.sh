#!/bin/bash
# Regenerate every result of this directory (about 25 CPU-minutes, one core).
# Needs: python3 with python-sat; W45_BIN = directory with cadical (3.1), lrat-check, drat-trim,
# roundingsat (proof logging build), veripb (3.0.2); W45_WORK = scratch directory for CNF/OPB/proofs
# (proofs are 10-45 MB each and are NOT stored in the repository; compare sha256 prefixes with
# out/certify_q7.jsonl and out/lrat_recheck_q7.txt).
# Notes (review R5): the memo reports 4 MUS seeds for U3 (mus_q7_U3.jsonl has 4 lines; the 4th seed was an
# extra manual run of run_mus.py); this script runs 3 seeds per shape. out/lrat_recheck_q7.txt (text-LRAT re-run
# with lrat-check after certify.py first wrote binary LRAT) and out/nec_q7_U3_sample.json (8 re-checked U3
# representatives) were produced by manual runs and are not regenerated here. The lrat/lrat_sha fields of
# out/certify_q7.jsonl are marked INVALID for that reason.
set -e
cd "$(dirname "$0")"
export W45_BIN W45_WORK
for sh in U3 U2 B0; do nice -n 19 python3 -u run_mus.py 7 $sh 3 > ../out/mus_q7_$sh.jsonl; done
nice -n 19 python3 -u families.py 7 U3 fam  > ../out/families_q7.jsonl
nice -n 19 python3 -u families.py 7 U2 fam >> ../out/families_q7.jsonl
nice -n 19 python3 -u families.py 7 U3 nec  > ../out/nec_q7_U3.json
nice -n 19 python3 -u families.py 7 U2 nec  > ../out/nec_q7_U2.json
for sh in U2 U3; do nice -n 19 python3 -u relax5.py 7 $sh 5 1,6,26,43,49,13; done > ../out/relax5_q7.jsonl
python3 -c "
import json
for sh in ['U2','U3','B0']:
    e=json.loads(open(f'../out/mus_q7_{sh}.jsonl').readline()); json.dump(e['labels'],open(f'../out/mus_q7_{sh}_seed0.labels.json','w'))"
for sh in U3 U2 B0; do
  python3 -u certify.py 7 $sh q7_${sh}_full
  python3 -u certify.py 7 $sh q7_${sh}_mus ../out/mus_q7_${sh}_seed0.labels.json
done > ../out/certify_q7.jsonl
for a in "5 U3" "9 U3" "9 U2" "9 B0"; do nice -n 19 python3 control.py $a 60; done > ../out/controls.jsonl
nice -n 19 python3 -u nec_sample.py 8 U3 30 rand:6 > ../out/nec_sample_q8_U3.jsonl
nice -n 19 python3 -u nec_sample.py 8 U3 30 randLB:4 >> ../out/nec_sample_q8_U3.jsonl
