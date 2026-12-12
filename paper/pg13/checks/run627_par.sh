#!/bin/bash
# Third search program for case 6-27, t4 = 40 (q = 13): 7 frames x 4 jobs, 3 jobs at a time.
# Usage (from the repository root): bash paper/pg13/checks/run627_par.sh <workdir>
# Copies tomv.c, in627.py, tomv_io.py, run627.sha from results/independent_checks/e640d_tomv/ into <workdir>,
# compiles tomv, builds in0..in6.txt, checks them against run627.sha, runs the 28 jobs and writes run627.log there.
set -e
SRC="$(cd "$(dirname "$0")/../../.." && pwd)/results/independent_checks/e640d_tomv"
W="$1"; mkdir -p "$W"; cd "$W"
cp "$SRC"/{tomv.c,in627.py,tomv_io.py,run627.sha} .
gcc -O2 -o tomv tomv.c
for i in 0 1 2 3 4 5 6; do python3 in627.py $i > in$i.txt; done
sha256sum -c run627.sha
job(){ i=$1; j=$2; s=$(date +%s.%N); out=$(./tomv $j 4 < in$i.txt); rc=$?
  echo "F=$i j=$j rc=$rc t=$(echo "$(date +%s.%N) - $s" | bc | cut -c1-6)s $out" > res_${i}_$j.txt; }
export -f job
for i in 0 1 2 3 4 5 6; do for j in 0 1 2 3; do echo "$i $j"; done; done | xargs -P 3 -n 2 bash -c 'job "$@"' _
for i in 0 1 2 3 4 5 6; do for j in 0 1 2 3; do cat res_${i}_$j.txt; done; done > run627.log
