#!/bin/sh
# Run from the repository root. One core, nice 19; about 1 CPU-minute in total
# (load_patterns.py measured at 52 s).
# The input list is pinned in data/inputs.txt (553 witness files, repo-relative paths), so
# witness directories added later do not change the table. It was produced once by
#   find notes/research results drafts -name "*.txt" \( -path "*wit*" -o -path "results/*" \)
#   | grep -v SHA256 | grep -v "results/q13_[0-9]\|q13_826\|independent_checks\|q13_nearmiss\|xcc\|quartics\|counting"
# restricted to files that existed before wave 28 and that load_patterns.py accepts (prime p >= 5).
D=notes/research/2026-12-12_wave28_p1_mod3stab
FILES=$(cat $D/data/inputs.txt)
cd $D/scripts
nice -19 python3 load_patterns.py $(for f in $FILES; do echo ../../../../$f; done) > ../data/load_patterns.tsv
python3 summarize.py ../data/load_patterns.tsv > ../data/summary.txt
nice -19 python3 mod3_excess.py ../../../../results/q7_cap4.txt ../../../../results/q11_cap4.txt \
  ../../../../drafts/barriers_note/witnesses/PG2_5_cap4_9pts.txt ../../../../results/test_sets/q7_cap4_*.txt \
  ../../../../results/q13_nearmiss/*.txt ../../../../results/q13_cap5*.txt ../../../../results/q17_cap5.txt \
  ../../../../notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt \
  ../../../../notes/research/2026-12-12_wave25_cap8_401/witnesses/p461_K8_singer_571_1.txt > ../data/mod3_excess.tsv
