#!/bin/bash
# Regenerate out/ (about 35 CPU-minutes, one core, nice 19).  Needs python3 with ortools (CP-SAT 9.15) and python-sat;
# W48_BIN = directory with roundingsat (proof-logging build) and veripb; W48_WORK = scratch directory OUTSIDE the
# repository for OPB files and proofs.  control_q9.py imports inst.py from ../../2026-12-13_wave45_q7_core_extraction.
set -e
cd "$(dirname "$0")"
export W48_BIN W48_WORK
# single centre, tiers 0..4 at q = 5 and 0..3 at q = 7 (RoundingSat, pair/triple-product encoding, 60 s, no units)
python3 -c "
from solve import solve; from plane import Plane; import json
for q, ds in ((5, (0,1,2,3,4)), (7, (0,1,2,3))):
    P = Plane(q); O = P.idx[(0,1,0)]
    for d in ds:
        r = solve(q, [O], 'U2', d, timeout=60, P=P); r.pop('S', None); print(json.dumps(r))
" > ../out/single_centre_q5_q7.jsonl
# single centre with scheme-A units, d = 2, 3 (pair/triple encoding, 180 s)
python3 -c "
from solve import solve; from plane import Plane; import json
P = Plane(7); O = P.idx[(0,1,0)]; u = [P.idx[(0,0,1)], P.idx[(0,1,1)], P.idx[(1,0,1)]]
for d in (2, 3):
    r = solve(7, [O], 'U2', d, units_in=u, timeout=180, P=P, name=f'k1d{d}sb'); r.pop('S', None); print(json.dumps(r))
" > ../out/roundingsat_k1_pairenc_q7.jsonl
python3 run_k.py 7 1 arc 2 8 40  > ../out/ladder_q7_d1_arc.jsonl
python3 run_k.py 7 1 line 3 8 40 > ../out/ladder_q7_d1_line.jsonl
python3 run_k.py 7 2 arc 2 3 60  > ../out/ladder_q7_d2_arc.jsonl
python3 batch1.py 9:3:k1:1:60,7:2:arc:3:150,8:3:k1:1:90,11:3:k1:1:90 > ../out/batch1.jsonl
python3 wit.py 7 2 2 60 > ../out/wit_q7_d2.jsonl
python3 extend.py ../out/wit_q7_d2.jsonl 2 > ../out/extend_q7_d2.jsonl
python3 k2d2.py 240 > ../out/k2d2_q7.jsonl
python3 batch2.py 150 proof > ../out/batch2.jsonl
python3 control_q9.py > ../out/controls_q5_q9.jsonl
python3 multisets.py > ../out/multisets.txt
python3 variantB.py 25 > ../out/variantB.jsonl
# k = 1, d = 3, q = 7 with the unary encoding (RoundingSat, UNSAT in about 40 s)
python3 -c "
from solve import solve; from plane import Plane; import json
P = Plane(7); O = P.idx[(0,1,0)]; u = [P.idx[(0,0,1)], P.idx[(0,1,1)], P.idx[(1,0,1)]]
r = solve(7, [O], 'U2', 3, units_in=u, timeout=90, P=P, unary=True, name='k1d3u'); r.pop('S', None); print(json.dumps(r))
" > ../out/k1d3_unary_q7.jsonl
