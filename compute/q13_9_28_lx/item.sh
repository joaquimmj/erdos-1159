#!/bin/bash
# one Z-item k-s-t-M-Z, split into the 220 leaves Zm = S ∩ {y = m x} \ {P0}, m = min M (gen2 --lx m:Zm, NOTE.md).
# Each leaf: CaDiCaL with DRAT proof (SL s), drat-trim (DL s) if UNSAT. Per-leaf lines go to out/leaves_<item>.txt;
# prints one line per Z-item (counts + sha256 digest of the per-leaf lines) and one line per leaf that is not
# UNSAT-VERIFIED.  env: SL (default 300), DL (default 600), D (dir); NLEAF (testing only: first NLEAF leaves).
it=$1; SL=${SL:-300}; DL=${DL:-600}
IFS=- read k s t M Z <<< "$it"; m=${M%%.*}
f=out/b_$it; L=out/leaves_$it.txt; : > $L
PYTHONPATH=src python3 $D/gen2.py 13 $k $s --drop pt,t4 --l1 $t --p0 ${M//./,} --size2 --l2 ${Z//./,} --elz > $f.cnf
read _ _ nv nc < <(grep -m1 "^p cnf" $f.cnf); grep -v "^[cp]" $f.cnf > $f.body
hb=$(sha256sum $f.cnf | cut -c1-16)
for Zm in $(python3 -c "import itertools;print(' '.join('.'.join(map(str,c)) for c in itertools.combinations(range(1,13),3)))" | tr " " "\n" | head -${NLEAF:-220}); do
  g=out/l_${it}_$Zm
  { echo "p cnf $nv $((nc + 13))"; cat $f.body; PYTHONPATH=src python3 $D/units.py $m ${Zm//./ }; } > $g.cnf
  h=$(sha256sum $g.cnf | cut -c1-16); t0=$(date +%s)
  timeout $SL $TOOLS/cadical -q $g.cnf $g.drat > $g.log 2>&1; rc=$?; t1=$(date +%s)
  if [ $rc = 20 ]; then
    hp=$(sha256sum $g.drat | cut -c1-16)
    dt=$(timeout $DL $TOOLS/drat-trim $g.cnf $g.drat 2>&1 | tr -d '\r' | grep '^s ' | head -1 || true); t2=$(date +%s)
    if [ "$dt" = "s VERIFIED" ]; then v=UNSAT-VERIFIED; else v="UNSAT-UNCHECKED(${dt:-drat-trim timeout})"; fi
    echo "LEAF $it $m:$Zm $v cadical=$((t1-t0))s drat=$((t2-t1))s cnf=$h proof=$hp" >> $L
  elif [ $rc = 10 ]; then
    cp $g.log out/SAT_${it}_$Zm.log
    python3 src/extract_model.py 13 $g.log > out/SAT_${it}_$Zm.txt
    vf=$(python3 src/verify.py out/SAT_${it}_$Zm.txt 13 4 2>&1 | tail -1)
    echo "LEAF $it $m:$Zm SAT cadical=$((t1-t0))s cnf=$h model=out/SAT_${it}_$Zm.txt verify.py: $vf" >> $L
  else
    echo "LEAF $it $m:$Zm NO-VERDICT cadical>${SL}s cnf=$h" >> $L
  fi
  rm -f $g.cnf $g.drat $g.log
done
rm -f $f.cnf $f.body
nv=$(grep -c ' UNSAT-VERIFIED ' $L); dg=$(sha256sum $L | cut -c1-16)
grep -v ' UNSAT-VERIFIED ' $L || true
if [ $nv = 220 ]; then echo "ITEM $it UNSAT-VERIFIED leaves=220/220 base=$hb leafdigest=$dg"; else echo "ITEM $it OPEN leaves=$nv/220 base=$hb leafdigest=$dg"; fi
