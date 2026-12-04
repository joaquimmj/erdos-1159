#!/bin/bash
# one item k-s-t-M-Z: build the CNF (gen2.py, flags of NOTE.md), CaDiCaL with DRAT proof, drat-trim if UNSAT.
# Prints exactly one line.  env: SL (solver seconds, default 1200), DL (drat-trim seconds, default 1800), D (dir).
it=$1; SL=${SL:-1200}; DL=${DL:-1800}
IFS=- read k s t M Z <<< "$it"
f=out/c_$it
PYTHONPATH=src python3 $D/gen2.py 13 $k $s --drop pt,t4 --l1 $t --p0 ${M//./,} --size2 --l2 ${Z//./,} --elz $EXTRA > $f.cnf
h=$(sha256sum $f.cnf | cut -c1-16)
t0=$(date +%s)
timeout $SL $TOOLS/cadical -q $f.cnf $f.drat > $f.log 2>&1; rc=$?
t1=$(date +%s)
if [ $rc = 20 ]; then
  hp=$(sha256sum $f.drat | cut -c1-16)
  dt=$(timeout $DL $TOOLS/drat-trim $f.cnf $f.drat 2>&1 | tr -d '\r' | grep '^s ' | head -1 || true); t2=$(date +%s)
  if [ "$dt" = "s VERIFIED" ]; then v=UNSAT-VERIFIED; else v="UNSAT-UNCHECKED(${dt:-drat-trim timeout})"; fi
  echo "ITEM $it $v cadical=$((t1-t0))s drat=$((t2-t1))s cnf=$h proof=$hp drat-trim: ${dt:-none}"
elif [ $rc = 10 ]; then
  cp $f.log out/SAT_$it.log
  python3 src/extract_model.py 13 $f.log > out/SAT_$it.txt
  vf=$(python3 src/verify.py out/SAT_$it.txt 13 4 2>&1 | tail -1)
  echo "ITEM $it SAT cadical=$((t1-t0))s cnf=$h model=out/SAT_$it.txt verify.py: $vf"
else
  echo "ITEM $it NO-VERDICT cadical>${SL}s cnf=$h"
fi
rm -f $f.drat $f.cnf $f.log
