#!/bin/bash
# compute/pg13_final/c724_t38: case 7-24, t4 = 38. Run from the repository root:  bash compute/pg13_final/c724_t38/run.sh
# Needs python3 (stdlib) for the checks; numpy, scipy, highspy only to regenerate certificates (REGEN=1).
set -euo pipefail
D=compute/pg13_final/c724_t38; G=compute/lemmaT25; B=compute/c724_l2box
python3 -I $D/check_handproof.py                       # numbers of the written proof (all s = 24 spectra)
python3 -I $D/check_survivor.py                        # the old survivor: (E1)/(E2), (P1), (RB) re-derived
for f in T2int T2; do
  python3 -I $D/check_farkas_T2.py $D/certs/${f}_p13_k7_s24_t38.json   # independent stdlib checker, plain box
  TMAX=2 python3 $G/verify_l2bbTg.py $D/certs/${f}_p13_k7_s24_t38.json # repository verifier
done
TMAX=3 python3 $D/verify_l2bbT4bb.py $D/certs/BB_T3_p13_k7_s24_t38.json  # T = 3 + (P1) as type restriction
if [ "${FULL:-0}" = 1 ]; then  # the archived T = 3 tree (2,820 vectors; about 17 min locally)
  gzip -dc $D/certs/T3_p13_k7_s24_t38.json.gz > T3_p13_k7_s24_t38.json
  TMAX=3 python3 $B/verify_l2bbT4.py T3_p13_k7_s24_t38.json
fi
if [ "${REGEN:-0}" = 1 ]; then  # regenerate (deterministic on a fixed platform; hashes in SHA256SUMS)
  TMAX=2 T4BOX=1 P=13 python3 $G/l2bbTg.py 7 24 38 T2_p13_k7_s24_t38.json
  BB=1 TMAX=3 T4BOX=1 P=13 python3 $D/l2bbT4bb.py 7 24 38 BB_T3_p13_k7_s24_t38.json
  TMAX=3 T4BOX=1 P=13 python3 $B/l2bbT4.py 7 24 38 T3_p13_k7_s24_t38.json 400000
  sha256sum T2_p13_k7_s24_t38.json BB_T3_p13_k7_s24_t38.json T3_p13_k7_s24_t38.json
fi
