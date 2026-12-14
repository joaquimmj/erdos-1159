#!/bin/bash
# core A: k=4 cap 7 at p = 409; random control seed 2; pair-identity-conditioned control (seed 3, all solutions printed)
export TMPDIR=${TMPDIR:-/tmp}
python3 singerk.py 409 4 7 2 6 120 >> ../out/k4_cap7.jsonl
RANDD=2 python3 runall.py 199 701 3 9 2 6 60 ../out/k3_rand2_199_701.jsonl
RANDD=3 KENUM_BIN=kenum2 KENUM_PRINT=1 python3 runall.py 199 461 3 9 2 6 60 ../out/k3_rand3cond_199_461.jsonl
