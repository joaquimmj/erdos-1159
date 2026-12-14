#!/bin/bash
# Run the repo's two independent checkers (src/verify.py: line enumeration; compute/sweep/verify_pairs.py: pair
# counting) on every witness file of ../witnesses (name q{q}_K{C}_*.txt, q prime).
# usage (from the repository root): bash notes/research/2026-12-13_wave50_cap6_71_73/scripts/verify_all.sh
D=notes/research/2026-12-13_wave50_cap6_71_73
for f in $D/witnesses/q*_K*.txt; do
  b=$(basename "$f"); q=$(echo "$b" | sed -E 's/^q([0-9]+)_K([0-9]+)_.*/\1/'); K=$(echo "$b" | sed -E 's/^q([0-9]+)_K([0-9]+)_.*/\2/')
  a=$(python3 src/verify.py "$f" "$q" "$K" | tail -1)
  c=$(python3 compute/sweep/verify_pairs.py "$f" "$q" "$K" | tail -1)
  echo "$b | verify.py: $a | verify_pairs.py: $c"
done
