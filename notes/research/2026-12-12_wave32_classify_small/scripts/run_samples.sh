#!/bin/sh
# sampling batch (one core, nice 19); run from the memo directory
for km in 14 16 18 20 22 24 26 28; do nice -n 19 timeout 40 python3 scripts/sample.py 9 4 6 $km out/samp_q9_C4.jsonl 0 $km; done
for km in 21 23 25 27 30 33; do nice -n 19 timeout 60 python3 scripts/sample.py 11 4 6 $km out/samp_q11_C4.jsonl 0 $km; done
for km in 18 21 24 27 30; do nice -n 19 timeout 30 python3 scripts/sample.py 11 5 6 $km out/samp_q11_C5.jsonl 0 $km; done
for km in 21 24 27 30 34 38; do nice -n 19 timeout 30 python3 scripts/sample.py 13 5 6 $km out/samp_q13_C5.jsonl 0 $km; done
for km in 14 18 22; do nice -n 19 timeout 30 python3 scripts/sample.py 9 5 6 $km out/samp_q9_C5.jsonl 0 $km; done
