#!/bin/bash
# Driver for the wave-27 runs.  Usage: BIN=<dir with compiled binaries> ./run_all.sh <outdir>
# Binaries: kr_branch (from kr_branch.c), kr_sa (from kr_sa.c); gcc -O3 -march=native.
# Each job prints one line "tag p r C : <solver SUMMARY line or TIMEOUT> <seconds>".
set -u
OUT=$1; BIN=${BIN:?}
P1=$(python3 -c "from sympy import primerange; print(*primerange(101,398))")
P2=$(python3 -c "from sympy import primerange; print(*primerange(401,998))")
job(){ # tag timeout cmd...
  local tag=$1 to=$2; shift 2; local s=$(date +%s.%N)
  local out=$(timeout $to nice -n 19 "$@" 2>/dev/null | grep SUMMARY)
  [ -z "$out" ] && out="TIMEOUT"
  printf "%s %s : %s %.1fs\n" "$tag" "$*" "$out" "$(echo "$(date +%s.%N)-$s"|bc)"
}
export -f job; export BIN
{
 # (1) 0/1 census reproduction, all (r,C,p)
 for r in 3 2; do for C in 7 8; do for p in $P1; do echo "job z01 200 $BIN/kr_branch $p $r $C 0 1 0"; done; done; done
 for C in 7 8; do for p in $P2; do echo "job z01 200 $BIN/kr_branch $p 3 $C 0 1 0"; done; done
} > $OUT/jobs_01.txt
NONE_R3C7=$(python3 -c "from sympy import primerange; print(*primerange(151,398))")
NONE_R3C8="313 349 359 367 373 379 383 389"
NONE_R2C7=$P1
NONE_R2C8=$(echo $P1 | tr ' ' '\n' | grep -v '^103$' | tr '\n' ' ')
{
 # (2) nonnegative integer weights (b <= 2 orbits of weight 2), budgets from moment_filter.py
 for p in $NONE_R3C7; do echo "job n0w2 200 $BIN/kr_branch $p 3 7 0 2 0 5 2"; done
 for p in $NONE_R3C8; do echo "job n0w2 200 $BIN/kr_branch $p 3 8 0 2 0 6 2"; done
 for p in $NONE_R2C7; do echo "job n0w2 200 $BIN/kr_branch $p 2 7 0 2 0 5 2"; done
 for p in $NONE_R2C8; do echo "job n0w2 200 $BIN/kr_branch $p 2 8 0 2 0 6 2"; done
 # (3) exactly one orbit of weight -1
 for p in $NONE_R3C7; do echo "job n1 120 $BIN/kr_branch $p 3 7 1 2 0 6 1"; done
 for p in $NONE_R3C8; do echo "job n1 150 $BIN/kr_branch $p 3 8 1 2 0 7 2"; done
 for p in $NONE_R2C7; do echo "job n1 30 $BIN/kr_branch $p 2 7 1 2 0 6 1"; done
 for p in $NONE_R2C8; do echo "job n1 30 $BIN/kr_branch $p 2 8 1 2 0 7 2"; done
 # (4) unrestricted support, weights in {-1,0,1,2}: randomized local search (no verdict if NONE)
 # NOTE: the recorded runs (results/raw_runs.txt) contain only a subset of these SA jobs: kr:3 C=7 at
 # 151..397, kr:3 C=8 at the 8 primes, kr:2 C=7 at 101..113 (56 jobs, 53 with output); see memo section 4.
 for p in $NONE_R3C7; do echo "job sa 60 $BIN/kr_sa $p 3 7 -1 1 6000000"; done
 for p in $NONE_R3C8; do echo "job sa 60 $BIN/kr_sa $p 3 8 -1 1 6000000"; done
 for p in $NONE_R2C7; do echo "job sa 60 $BIN/kr_sa $p 2 7 -1 1 6000000"; done
 for p in $NONE_R2C8; do echo "job sa 60 $BIN/kr_sa $p 2 8 -1 1 6000000"; done
} > $OUT/jobs_signed.txt
cat $OUT/jobs_01.txt $OUT/jobs_signed.txt | xargs -P 3 -I{} bash -c "{}" > $OUT/raw_runs.txt
