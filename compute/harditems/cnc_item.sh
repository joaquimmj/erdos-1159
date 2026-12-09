#!/bin/bash
# Cube-and-conquer for one item CNF, every piece DRAT-checked (ENCODING.md §13.1 (b), cover-pure):
#   1. cubes = la <cnf> $DEPTH (look-ahead cuber la.c; a complete decision tree, heuristic only)
#   2. each cube: <cnf> + its literals as unit clauses -> kissat with proof, time limit CT; UNSAT -> drat-trim.
#      A cube whose kissat run hit the time limit CT (timeout exit 124, no verdict) is re-cubed: la on <cnf> + units,
#      depth DEPTH2, children = cube + sub-path (again a complete tree below the cube); a cube that la cannot split is
#      solved with the full limit CSC. A kissat run that ends without a verdict for any other reason (crash, missing
#      binary, out of memory) is recorded as "s NO VERDICT" and is not re-cubed.
#      The first recorded leaf that is not UNSAT + VERIFIED (and not SAT) stops the item: verdict OPEN.
#   DEADLINE (epoch s, optional): no solver or checker runs past it (limits are cut to the time left); a leaf started
#      after it is not solved, so the item ends OPEN and its block is still printed (no work cut off by a job kill).
#   3. cover: "p cnf nv #leaves" with the negated leaf cubes alone -> kissat + drat-trim must give s VERIFIED.
# Lemma (§13.1): (3) and every leaf UNSAT imply <cnf> UNSAT.  Nothing depends on how the cubes were chosen.
#   MONO_T > 0: first the whole CNF (the empty cube) with limit MONO_T. UNSAT + drat-trim s VERIFIED: one leaf, the empty
#   cube, no cover needed ("s trivial"). SAT: the item is SAT (below). Anything else (no verdict, UNSAT not verified):
#   the attempt is discarded (wasted_ms) and the item is cubed.
# la output is parsed strictly: every line must be "a( -?[1-9][0-9]*)* 0" with |l| <= nv ("a 0" = the empty cube), la
#   must exit 0 and print at least one line; otherwise the item ends OPEN (no cube is invented or repaired).
# A leaf (or the whole CNF) with s SATISFIABLE stops the item: verdict SAT, the kissat output is kept in <workdir>/sat.out
#   (the leaf CNF contains <cnf>, so its model is a model of <cnf>); the caller decodes and verifies it.
# usage: cnc_item.sh <cnf> <workdir>   env LA (la binary; default $TOOLS/la), TOOLS, DEPTH (8), DEPTH2 (4), CT (60),
#   CSC (3600), CCC (7200), MONO_T (0), DEADLINE (unset: none)
# prints: CNC <verdict> leaves=<n> unsat_verified=<m> recubed=<r> cover=<v> solve_ms check_ms wasted_ms maxleaf_ms digest cover_sha
#   verdict = UNSAT-VERIFIED iff cover VERIFIED (or trivial) and all leaves UNSAT + VERIFIED; SAT; else OPEN.
#   One row per leaf in <workdir>/cubes.log:  CUBE j lits solver drat solve_ms check_ms sha256(leaf CNF)   (tab separated)
#   digest = sha256 of cubes.log; cover_sha = sha256 of the cover CNF ("-" if none). All hashes are full sha256.
cnf=$1; w=$2; DEPTH=${DEPTH:-8}; DEPTH2=${DEPTH2:-4}; CT=${CT:-60}; CSC=${CSC:-3600}; CCC=${CCC:-7200}; MONO_T=${MONO_T:-0}
LA=${LA:-$TOOLS/la}; mkdir -p $w
read _ _ nv nc < <(grep -m1 '^p cnf' $cnf)
grep -v -e '^[cp]' -e '^$' $cnf > $w/body             # same body filter as the acceptance rebuild (no comments, no empty lines)
mk() { local k=$(echo $1 | wc -w); { echo "p cnf $nv $((nc + k))"; cat $w/body; for l in $1; do echo "$l 0"; done; } > $2; }
# lacubes <cnf> <depth> <out>: strict parse of la output into one cube per line (literals separated by one space)
lacubes() {
  "$LA" "$1" "$2" > $w/la.out 2> $w/la.err || return 1
  awk -v nv=$nv 'BEGIN { bad = 0 }
    { if ($0 !~ /^a( -?[1-9][0-9]*)* 0$/) { bad = 1; exit }
      s = ""; for (i = 2; i < NF; i++) { l = $i + 0; if (l < 0) l = -l; if (l > nv) { bad = 1; exit }; s = s (i > 2 ? " " : "") $i }
      print s }
    END { if (bad || NR == 0) exit 1 }' $w/la.out > $3
}
: > $w/cubes.log; : > $w/leaves; : > $w/queue; rm -f $w/sat.out $w/sat.cube
ts=0; tc=0; tw=0; mx=0; j=0; rc=0; open=0; sat=0
# left <limit>: the limit cut to the seconds left before DEADLINE (<= 0: deadline passed)
left() { local l=$1; if [ "${DEADLINE:-0}" -gt 0 ]; then local r=$((DEADLINE - $(date +%s))); [ $r -lt $l ] && l=$r; fi; echo $l; }
# leaf <lits> <limit>: solve the leaf CNF; sets st, v, krc (exit status of timeout+kissat; 124 = time limit), ms_s, ms_c,
#   hs; keeps kissat output in $w/q.out
leaf() {
  mk "$1" $w/q.cnf
  local L=$(left $2); [ $L -lt 1 ] && L=1
  local a=$(date +%s%N); timeout $L $TOOLS/kissat -q $w/q.cnf $w/q.drat > $w/q.out 2>&1; krc=$?; local b=$(date +%s%N)
  st=$(grep -m1 '^s ' $w/q.out); v=-
  local LC=$(left $CCC)
  if [ "$st" = "s UNSATISFIABLE" ] && [ $LC -ge 1 ]; then v=$({ timeout $LC $TOOLS/drat-trim $w/q.cnf $w/q.drat -t $LC 2>&1 || true; } | tr -d '\r' | grep -E '^s (VERIFIED|NOT VERIFIED)' | head -1); fi
  local c=$(date +%s%N); hs=$(sha256sum $w/q.cnf | cut -c1-64)
  ms_s=$(( (b-a)/1000000 )); ms_c=$(( (c-b)/1000000 ))
  rm -f $w/q.cnf $w/q.drat
}
record() {   # record <lits>: one leaf row
  printf 'CUBE\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $j "$1" "${st:-s NO VERDICT}" "${v:--}" $ms_s $ms_c $hs >> $w/cubes.log
  echo "$1" >> $w/leaves
  ts=$((ts + ms_s)); tc=$((tc + ms_c)); [ $((ms_s + ms_c)) -gt $mx ] && mx=$((ms_s + ms_c)); j=$((j+1))
  if [ "$st" = "s SATISFIABLE" ]; then sat=1; cp $w/q.out $w/sat.out; echo "$1" > $w/sat.cube; fi
}
whole=0
if [ $MONO_T -gt 0 ] && [ $(left 1) -ge 1 ]; then                                    # the whole CNF (empty cube) first
  leaf "" $MONO_T
  if { [ "$st" = "s UNSATISFIABLE" ] && [ "$v" = "s VERIFIED" ]; } || [ "$st" = "s SATISFIABLE" ]; then record ""; whole=1
  else tw=$((tw + ms_s + ms_c)); fi                             # not decided + verified: discard, cube the item
fi
if [ $whole = 0 ]; then lacubes $cnf $DEPTH $w/cubes0 && sed 's/^/N|/' $w/cubes0 > $w/queue || open=1; fi
while [ $open = 0 ] && [ $sat = 0 ] && [ -s $w/queue ]; do
  [ $(left 1) -lt 1 ] && { open=1; break; }                     # deadline passed: stop, item OPEN
  e=$(head -1 $w/queue); sed -i 1d $w/queue
  split=${e%%|*}; lits=${e#*|}                                  # explicit flag: N = normal cube, S = la could not split it
  lim=$CT; [ "$split" = S ] && lim=$CSC
  leaf "$lits" $lim
  if [ -z "$st" ] && [ $krc = 124 ] && [ "$split" = N ]; then   # time limit CT hit, no verdict: re-cube below this cube
    tw=$((tw + ms_s + ms_c)); rc=$((rc+1))
    mk "$lits" $w/r.cnf
    if ! lacubes $w/r.cnf $DEPTH2 $w/sub; then open=1; break; fi
    if [ $(wc -l < $w/sub) -le 1 ]; then echo "S|$lits" >> $w/queue        # cannot split: full limit CSC
    else while read -r s; do echo "N|${lits:+$lits }$s" | sed 's/ *$//' >> $w/queue; done < $w/sub; fi
    rm -f $w/r.cnf; continue
  fi
  record "$lits"
  if [ $sat = 0 ] && ! { [ "$st" = "s UNSATISFIABLE" ] && [ "$v" = "s VERIFIED" ]; }; then open=1; break; fi   # failed leaf: stop
done
[ -s $w/queue ] && [ $sat = 0 ] && open=1                       # stopped early (la failure): never a partial cover
n=$(wc -l < $w/leaves); cov=-; csha=-
if [ $sat = 1 ] || [ $open = 1 ] || [ $n = 0 ]; then cov=-
elif [ $n = 1 ] && [ -z "$(head -1 $w/leaves)" ]; then cov="s trivial"   # one empty cube: the CNF itself
else
  { echo "p cnf $nv $n"; awk '{s=""; for(i=1;i<=NF;i++) s=s (-$i) " "; print s "0"}' $w/leaves; } > $w/cover.cnf
  csha=$(sha256sum $w/cover.cnf | cut -c1-64)
  L=$(left $CCC); : > $w/cover.out
  [ $L -ge 1 ] && { timeout $L $TOOLS/kissat -q $w/cover.cnf $w/cover.drat > $w/cover.out 2>&1 || true; }; cov=$(grep -m1 '^s ' $w/cover.out)
  L=$(left $CCC)
  if [ "$cov" = "s UNSATISFIABLE" ]; then cov=-; [ $L -ge 1 ] && cov=$({ timeout $L $TOOLS/drat-trim $w/cover.cnf $w/cover.drat -t $L 2>&1 || true; } | tr -d '\r' | grep -E '^s (VERIFIED|NOT VERIFIED)' | head -1); fi
  cov=${cov:-s NO VERDICT}
fi
m=$(grep -c $'\ts UNSATISFIABLE\ts VERIFIED\t' $w/cubes.log)
verd=OPEN; [ $sat = 1 ] && verd=SAT
[ $sat = 0 ] && [ $open = 0 ] && { [ "$cov" = "s VERIFIED" ] || [ "$cov" = "s trivial" ]; } && [ "$m" = "$n" ] && verd=UNSAT-VERIFIED
echo "CNC $verd leaves=$n unsat_verified=$m recubed=$rc cover=${cov// /_} solve_ms=$ts check_ms=$tc wasted_ms=$tw maxleaf_ms=$mx digest=$(sha256sum $w/cubes.log | cut -c1-64) cover_sha=$csha"
rm -f $w/body $w/cover.drat $w/queue $w/sub $w/q.out $w/r.cnf
