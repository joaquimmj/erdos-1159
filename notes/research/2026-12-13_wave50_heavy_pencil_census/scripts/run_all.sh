#!/bin/sh
# Reproduce the census (one core, nice 19). Big outputs go to $WORK (default: ./work, outside version control).
set -e
cd "$(dirname "$0")"
WORK=${WORK:-./work}; mkdir -p "$WORK"
nice -19 python3 test_small.py                                   # A = B = brute force on random sets, q = 4,5,7,8,9
nice -19 python3 collect.py ../../../.. "$WORK/manifest.json" 11 600
nice -19 python3 census.py "$WORK/manifest.json" "$WORK/census_lo.jsonl" 23 100 10
nice -19 python3 census.py "$WORK/manifest.json" "$WORK/census_hi.jsonl" 101 192 3
nice -19 python3 census.py "$WORK/manifest.json" "$WORK/census_hi.jsonl" 193 249 1
NR2=0 nice -19 python3 census.py "$WORK/manifest.json" "$WORK/census_hi.jsonl" 250 600 1
nice -19 python3 yes_census.py "$WORK/yes.jsonl" 10
cat "$WORK/census_lo.jsonl" "$WORK/census_hi.jsonl" > "$WORK/census_all.jsonl"
python3 analyse.py ../out/census_table.tsv "$WORK/census_all.jsonl"
python3 analyse.py ../out/yes_table.tsv "$WORK/yes.jsonl"
