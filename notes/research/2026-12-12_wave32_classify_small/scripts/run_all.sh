#!/bin/sh
# Exhaustive classification runs actually performed (one core, nice 19; run from the memo directory).
# Note: the in-process interrupt of CaDiCaL did not fire reliably; use an external timeout.
nice -n 19 timeout 200 python3 scripts/classify.py 7 4 13 120 out/q7_C4_K13.jsonl        # COMPLETE, 150 s
nice -n 19 timeout 200 python3 scripts/classify.py 9 4 13 60 out/q9_C4_K13.jsonl         # killed at 200 s
nice -n 19 timeout 300 python3 scripts/classify.py 11 4 21 300 out/q11_C4_K21.jsonl      # killed, no model; the stored log of this run is out/q11_C4_K21_TIMEOUT.log (no .jsonl was kept)
