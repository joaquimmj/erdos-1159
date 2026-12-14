#!/bin/bash
# Admissible mixed-torus groups gl2:d:f (d >= 8, gcd(d,p-1) <= 6, d/gcd(d,p-1) <= 6) at primes where no cap-6 set
# is recorded in the repo; 2 local-search seeds x 20 s each, no complete search. Run from this note's directory.
# usage: BIN=... bash scripts/run_extension.sh outdir "p1 p2 ..."
OUT=$1; PRIMES=$2
for p in $PRIMES; do
  ds=$(python3 -c "
import sys; sys.path.insert(0,'scripts'); import mygroups as M; from math import gcd
p=$p; print(','.join(f'gl2:{d}:{f}' for d in M.G.divisors(p*p-1) if d>=8 and gcd(d,p-1)<=6 and d//gcd(d,p-1)<=6 for f in (0,1)))")
  [ -n "$ds" ] && SEEDS=1,2 nice -19 python3 scripts/ginst.py $p 6 $ds $OUT 20 0 0 8 1500
done
