#!/bin/bash
# Run the three checkers on every witness file of ../witnesses (file name p{p}_K{K}_*.txt).
# usage (from the repository root): bash notes/research/2026-12-13_wave47_cap6_p59_target/scripts/verify_all.sh
D=notes/research/2026-12-13_wave47_cap6_p59_target
for f in $D/witnesses/p*_K*.txt; do
  b=$(basename "$f"); p=$(echo "$b" | sed -E 's/^p([0-9]+)_K([0-9]+)_.*/\1/'); K=$(echo "$b" | sed -E 's/^p([0-9]+)_K([0-9]+)_.*/\2/')
  a=$(python3 src/verify.py "$f" "$p" "$K" | tail -1)
  b2=$(python3 compute/sweep/verify_pairs.py "$f" "$p" "$K" | tail -1)
  c=$(python3 $D/scripts/check_dual.py "$f" "$p" "$K" | tail -1)
  echo "$b | verify.py: $a | verify_pairs.py: $b2 | check_dual.py: $c"
done
