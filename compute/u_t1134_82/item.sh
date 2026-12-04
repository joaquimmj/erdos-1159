#!/bin/bash
# one item: build CNF, kissat with DRAT proof, drat-trim if UNSAT; prints exactly one result line.
it=$1; D=compute/u_t1134_82; KL=${KL:-2400}; DL=${DL:-2400}
f=out/c_${it//,/_}
PYTHONPATH=$D:src python3 $D/g11_34_82.py $f.cnf $it
h=$(sha256sum $f.cnf | cut -c1-16)
t0=$(date +%s)
timeout $KL $TOOLS/kissat -q $f.cnf $f.drat > $f.log 2>&1; rc=$?
t1=$(date +%s)
if [ $rc = 20 ]; then
  hp=$(sha256sum $f.drat | cut -c1-16)
  dt=$(timeout $DL $TOOLS/drat-trim $f.cnf $f.drat 2>&1 | tr -d '\r' | grep '^s ' | head -1); t2=$(date +%s)
  if [ "$dt" = "s VERIFIED" ]; then v=UNSAT-VERIFIED; else v="UNSAT-UNCHECKED(${dt:-drat-trim timeout})"; fi
  echo "ITEM $it $v kissat=$((t1-t0))s drat=$((t2-t1))s cnf=$h proof=$hp drat-trim: ${dt:-none}"
elif [ $rc = 10 ]; then
  cp $f.log out/SAT_${it//,/_}.log
  python3 src/extract_model.py 13 $f.log > out/SAT_${it//,/_}.txt
  vf=$(python3 src/verify.py out/SAT_${it//,/_}.txt 13 4 2>&1 | tail -1)
  echo "ITEM $it SAT kissat=$((t1-t0))s cnf=$h model=out/SAT_${it//,/_}.txt verify.py: $vf"
else
  echo "ITEM $it NO-VERDICT kissat>${KL}s cnf=$h"
fi
rm -f $f.drat $f.cnf
