#!/bin/bash
# Coverage re-runs (wave-50 deepen item 2), dedupe OFF, fixed budgets. From the note directory: BIN=.. TMP=.. bash scripts/deepen/run_cov.sh
W=witnesses/deepen; export NODEDUP=1
SEEDS=1,2 nice -19 python3 scripts/run.py 71 6 out/deepen/specs71_dup.txt $W 6 3 5 3000 > out/deepen/cov71.log 2>&1
SEEDS=1,2 nice -19 python3 scripts/run.py 73 6 out/deepen/specs73_dupgl2t.txt $W 6 3 5 3000 > out/deepen/cov73.log 2>&1
SEEDS=1,2,3 nice -19 python3 scripts/run.py 73 6 dg:3:1:2:cy $W 20 10 20 100000 > out/deepen/heis73.log 2>&1
NODEDUP=1 SEEDS=1 nice -19 python3 scripts/run.py 67 6 out/deepen/specs67_dup.txt $W 3 2 3 1500 > out/deepen/calib67_nodedup.log 2>&1
