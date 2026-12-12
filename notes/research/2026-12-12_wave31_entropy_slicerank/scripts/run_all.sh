#!/bin/sh
# Reproduce every table of memo.md (about 1 CPU-minute in total).
cd "$(dirname "$0")"
nice -n 19 python3 sets.py         > ../data/sets_check.txt
nice -n 19 python3 entropy.py 300   > ../data/entropy.txt
nice -n 19 python3 ruzsa_all.py     > ../data/ruzsa_allcharts.txt
nice -n 19 python3 pairmi.py        > ../data/pairmi.txt
nice -n 19 python3 hilbert.py       > ../data/hilbert.txt
nice -n 19 python3 flatten.py       > ../data/flatten.txt
nice -n 19 python3 f2kernel.py      > ../data/f2kernel.txt
nice -n 19 python3 twoconics.py     > ../data/twoconics.txt
