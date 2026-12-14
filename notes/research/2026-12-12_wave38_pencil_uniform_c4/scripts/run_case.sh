#!/bin/bash
# usage: run_case.sh BIN_DIR WORK_DIR q C variant Oin [timeout_s]
# Builds the CNF, runs CaDiCaL with a DRAT proof, checks UNSAT with drat-trim,
# decodes and verifies SAT models.  One line of output per case.
BIN=$1; W=$2; q=$3; C=$4; V=$5; O=$6; T=${7:-600}; X="${8:-}"
HERE=$(cd "$(dirname "$0")" && pwd)
tag="q${q}_C${C}_${V/:/-}_O${O}${X:+_$X}"
cnf=$W/$tag.cnf; prf=$W/$tag.drat; log=$W/$tag.log
nice -n 19 python3 "$HERE/pu_cnf.py" $q $C $V $O $cnf $X > /dev/null
t0=$(date +%s.%N)
nice -n 19 timeout $T $BIN/cadical -q --no-binary $cnf $prf > $log 2>&1
rc=$?
t1=$(date +%s.%N)
st=$(grep '^s ' $log | head -1)
sha=$(sha256sum $cnf | cut -c1-16)
if [ "$st" = "s UNSATISFIABLE" ]; then
  d=$(nice -n 19 $BIN/drat-trim $cnf $prf -t $T 2>&1 | tr "\r" "\n" | grep -ao "s [A-Z ]*VERIFIED" | head -1)
  t2=$(date +%s.%N)
  echo "$tag UNSAT solve=$(echo "$t1-$t0"|bc)s drat-trim:[$d] check=$(echo "$t2-$t1"|bc)s cnf_sha=$sha"
  rm -f $prf
elif [ "$st" = "s SATISFIABLE" ]; then
  r=$(nice -n 19 python3 "$HERE/decode.py" $q $log $W/$tag.set)
  echo "$tag SAT solve=$(echo "$t1-$t0"|bc)s $r cnf_sha=$sha"
  rm -f $prf
else
  echo "$tag UNKNOWN(rc=$rc) time=$(echo "$t1-$t0"|bc)s cnf_sha=$sha"
  rm -f $prf
fi
