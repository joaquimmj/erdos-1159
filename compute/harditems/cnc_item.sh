#!/bin/bash
# Cube-and-conquer for one item CNF, every piece DRAT-checked (ENCODING.md §13.1 (b), cover-pure):
#   1. cubes = la <cnf> $DEPTH (look-ahead cuber la.c; a complete decision tree, heuristic only)
#   2. each cube: <cnf> + its literals as unit clauses -> kissat with proof, time limit CT; UNSAT -> drat-trim.
#      A cube without verdict within CT is re-cubed: la on <cnf> + units, depth DEPTH2, children = cube + sub-path
#      (again a complete tree below the cube); a cube that la cannot split is solved with the full limit CSC.
#   3. cover: "p cnf nv #leaves" with the negated leaf cubes alone -> kissat + drat-trim must give s VERIFIED.
# Lemma (§13.1): (3) and every leaf UNSAT imply <cnf> UNSAT.  Nothing depends on how the cubes were chosen.
#   MONO_T > 0: first the whole CNF (the empty cube) with limit MONO_T; only without verdict it is cubed (then cover as in 3;
#   a lone empty cube needs no cover: "s trivial").
# usage: cnc_item.sh <cnf> <workdir>   env TOOLS, DEPTH (8), DEPTH2 (4), CT (60), CSC (3600), CCC (7200), MONO_T (0)
# prints: CNC <verdict> leaves=<n> unsat_verified=<m> recubed=<r> cover=<v> solve_ms check_ms wasted_ms maxleaf_ms digest
#   verdict = UNSAT-VERIFIED iff cover VERIFIED and all leaves UNSAT + VERIFIED; one line per leaf in <workdir>/cubes.log
cnf=$1; w=$2; DEPTH=${DEPTH:-8}; DEPTH2=${DEPTH2:-4}; CT=${CT:-60}; CSC=${CSC:-3600}; CCC=${CCC:-7200}; mkdir -p $w
read _ _ nv nc < <(grep -m1 '^p cnf' $cnf)
grep -v '^[cp]' $cnf > $w/body
mk() { local k=$(echo $1 | wc -w); { echo "p cnf $nv $((nc + k))"; cat $w/body; for l in $1; do echo "$l 0"; done; } > $2; }
if [ "${MONO_T:-0}" -gt 0 ]; then echo "" > $w/queue; else $TOOLS/la $cnf $DEPTH 2> $w/la.err | sed 's/^a //; s/ 0$//' > $w/queue; fi
first=1   # MONO_T > 0: the whole CNF (empty cube) is tried first with limit MONO_T, then cubed at DEPTH if no verdict
: > $w/cubes.log; : > $w/leaves; ts=0; tc=0; tw=0; mx=0; j=0; rc=0
while [ -s $w/queue ]; do
  lits=$(head -1 $w/queue); sed -i 1d $w/queue
  lim=$CT; case "$lits" in *-split-) lim=$CSC; lits=${lits% -split-};; esac
  [ $first = 1 ] && [ "${MONO_T:-0}" -gt 0 ] && lim=$MONO_T
  mk "$lits" $w/q.cnf
  a=$(date +%s%N); st=$({ timeout $lim $TOOLS/kissat -q $w/q.cnf $w/q.drat 2>&1 || true; } | grep '^s ' | head -1); b=$(date +%s%N)
  if [ -z "$st" ] && [ $first = 1 ] && [ "${MONO_T:-0}" -gt 0 ]; then   # whole CNF: no verdict within MONO_T -> cubes
    first=0; tw=$((tw + (b-a)/1000000)); rm -f $w/q.cnf $w/q.drat
    $TOOLS/la $cnf $DEPTH 2> $w/la.err | sed 's/^a //; s/ 0$//' > $w/queue; continue
  fi
  first=0
  if [ -z "$st" ] && [ $lim = $CT ]; then                       # no verdict: re-cube below this cube
    tw=$((tw + (b-a)/1000000)); rc=$((rc+1))
    $TOOLS/la $w/q.cnf $DEPTH2 2>/dev/null | sed 's/^a //; s/ 0$//' > $w/sub
    if [ $(wc -l < $w/sub) -le 1 ]; then echo "$lits -split-" >> $w/queue        # cannot split: full limit
    else while read -r s; do echo "$lits $s" | sed 's/ *$//' >> $w/queue; done < $w/sub; fi
    rm -f $w/q.cnf $w/q.drat; continue
  fi
  v=-
  if [ "$st" = "s UNSATISFIABLE" ]; then v=$({ timeout $CCC $TOOLS/drat-trim $w/q.cnf $w/q.drat -t $CCC 2>&1 || true; } | tr -d '\r' | grep -E '^s (VERIFIED|NOT VERIFIED)' | head -1); fi
  c=$(date +%s%N); hs=$(sha256sum $w/q.cnf | cut -c1-16)
  printf 'CUBE\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $j "$lits" "${st:-s NO VERDICT}" "${v:--}" $(( (b-a)/1000000 )) $(( (c-b)/1000000 )) $hs >> $w/cubes.log
  echo "$lits" >> $w/leaves
  ts=$((ts + (b-a)/1000000)); tc=$((tc + (c-b)/1000000)); [ $(( (c-a)/1000000 )) -gt $mx ] && mx=$(( (c-a)/1000000 )); j=$((j+1))
  rm -f $w/q.cnf $w/q.drat
done
n=$(wc -l < $w/leaves)
if [ $n = 1 ] && [ -z "$(head -1 $w/leaves | tr -d ' ')" ]; then cov="s trivial"; else   # one empty cube: the CNF itself
{ echo "p cnf $nv $n"; awk '{s=""; for(i=1;i<=NF;i++) s=s (-$i) " "; print s "0"}' $w/leaves; } > $w/cover.cnf
$TOOLS/kissat -q $w/cover.cnf $w/cover.drat > $w/cover.out 2>&1; cov=$(grep '^s ' $w/cover.out | head -1)
if [ "$cov" = "s UNSATISFIABLE" ]; then cov=$($TOOLS/drat-trim $w/cover.cnf $w/cover.drat 2>&1 | tr -d '\r' | grep -E '^s (VERIFIED|NOT VERIFIED)' | head -1); fi
fi
m=$(grep -c $'\ts UNSATISFIABLE\ts VERIFIED\t' $w/cubes.log)
verd=OPEN; { [ "$cov" = "s VERIFIED" ] || [ "$cov" = "s trivial" ]; } && [ "$m" = "$n" ] && verd=UNSAT-VERIFIED
echo "CNC $verd leaves=$n unsat_verified=$m recubed=$rc cover=${cov// /_} solve_ms=$ts check_ms=$tc wasted_ms=$tw maxleaf_ms=$mx digest=$(sha256sum $w/cubes.log | cut -c1-16)"
rm -f $w/body $w/cover.drat $w/queue $w/sub
