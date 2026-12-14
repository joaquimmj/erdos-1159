#!/bin/bash
# Hit rate of the admissible mixed-torus groups gl2:d:f (d >= 8) at primes where cap-6 sets are known
# (61, 67, 79) and at 47, 53: 1 seed x 20 s of lsinv ls per spec. Run from this note's directory.
OUT=$1; PRIMES=$2
for p in $PRIMES; do
  ds=$(python3 -c "
import sys; sys.path.insert(0,'scripts'); import mygroups as M; from math import gcd
p=$p; print(','.join(f'gl2:{d}:{f}' for d in M.G.divisors(p*p-1) if d>=8 and gcd(d,p-1)<=6 and d//gcd(d,p-1)<=6 for f in (0,1)))")
  [ -n "$ds" ] && SEEDS=1 nice -19 python3 scripts/ginst.py $p 6 $ds $OUT 20 0 0 8 1500
done
