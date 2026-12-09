#!/bin/bash
# All-t4 pencil split (index map of ../c929_all) with --clsvec --drop pt (NOTE.md §2-§3); every item solved by
# cube-and-conquer (cnc_item.sh: look-ahead cubes from la.c, each leaf kissat + drat-trim, cover-pure drat-trim).
# usage (repo root): bash compute/harditems/<dir>/run.sh <chunk> <chunks>   (wrapper sets D K S TYPE; MODE=cnc)
#   env PAR (4), BUDGET s (12000: no item starts later), FLAGS ("--clsvec --drop pt"), DEPTH (8), DEPTH2 (4), CT (60), MONO_T (120),
#   OUT (out: per-item leaf logs for the artifact)
# Items: $D/todo.txt if present (indices or ranges a-b), else all; chunk = j % chunks.
# One line per item (tab separated):
#   ITEM idx rep l1 Z verdict leaves verified recubed cover solve_ms check_ms sha_cnf leafdigest
#   (verdict UNSAT-VERIFIED iff the cover and every leaf are drat-trim s VERIFIED; or ITEM idx NOT-STARTED budget)
chunk=$1; chunks=$2; H=compute/harditems
export PAR=${PAR:-4} BUDGET=${BUDGET:-12000} FLAGS=${FLAGS:---clsvec --drop pt} DEPTH=${DEPTH:-8} DEPTH2=${DEPTH2:-4} CT=${CT:-60} MONO_T=${MONO_T:-120} OUT=${OUT:-out} D K S TYPE H
NREP=$(grep -c . $D/reps.txt); export NREP; mkdir -p $OUT
TMP=${TMPDIR:-/tmp}/hc_${K}_${S}_$$; mkdir -p $TMP; export TMP
[ -x $TOOLS/la ] || gcc -O2 -o $TOOLS/la $H/la.c
echo "repo $(git rev-parse HEAD 2>/dev/null) genh $(sha256sum $H/genh.py | cut -c1-16) gen826all $(sha256sum $H/gen826all.py | cut -c1-16) la $(sha256sum $H/la.c | cut -c1-16) cnc $(sha256sum $H/cnc_item.sh | cut -c1-16) reps $(sha256sum $D/reps.txt | cut -c1-16) case $K-$S type $TYPE flags '$FLAGS' DEPTH=$DEPTH DEPTH2=$DEPTH2 CT=$CT MONO_T=$MONO_T"
for t in kissat drat-trim; do src=$(dirname "$(readlink -f $TOOLS/$t)"); echo "tool $t $(git -C "$src" rev-parse HEAD 2>/dev/null || echo '?') $($TOOLS/$t --version 2>/dev/null | head -1)"; done
python3 - $chunk $chunks > $TMP/items.txt <<'PY'
import sys, os
ch, n = map(int, sys.argv[1:3]); D = os.environ['D']
idx = range(int(os.environ['NREP']) * 3 * 220)
if os.path.exists(f'{D}/todo.txt'):
    idx = []
    for t in open(f'{D}/todo.txt').read().split():
        a, _, b = t.partition('-'); idx += range(int(a), int(b or a) + 1)
for j, i in enumerate(idx):
    if j % n == ch: print(i)
PY
echo "chunk $chunk/$chunks: $(wc -l < $TMP/items.txt) items, PAR=$PAR BUDGET=$BUDGET"
start=$(date +%s); export start
one() {
  i=$1
  if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then printf 'ITEM\t%s\tNOT-STARTED\tbudget\n' $i; return; fi
  read rep l1 Z < <(python3 -c "import itertools; i=$i; g, z = divmod(i, 220); r, j = divmod(g, 3); print(r + 1, (2,3,4)[j], ','.join(map(str, list(itertools.combinations(range(1, 13), 3))[z])))")
  read M Tn B2 B3 < <(sed -n "${rep}p" $D/reps.txt)
  w=$TMP/w_$i; mkdir -p $w
  python3 $H/genh.py 13 $K $S --p0type $TYPE --l1 $l1 --l2 $Z --p0 $M --pencil "$M;$Tn;$B2;$B3" $FLAGS > $w/c.cnf
  hc=$(sha256sum $w/c.cnf | cut -c1-16)
  r=$(bash $H/cnc_item.sh $w/c.cnf $w/cnc | grep '^CNC ')
  cp $w/cnc/cubes.log $OUT/leaves_${K}_${S}_$i.tsv
  read _ verd lv uv rc cov so ch _ _ dg <<< "$r"
  printf 'ITEM\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $i $rep $l1 "$Z" $verd ${lv#leaves=} ${uv#unsat_verified=} ${rc#recubed=} ${cov#cover=} ${so#solve_ms=} ${ch#check_ms=} $hc ${dg#digest=}
  rm -rf $w
}
export -f one
xargs -P $PAR -I{} bash -c 'one {}' < $TMP/items.txt | tee $TMP/res.txt || true
echo "summary chunk $chunk: $(grep -c $'\tUNSAT-VERIFIED\t' $TMP/res.txt) unsat-verified, $(grep -c 'NOT-STARTED' $TMP/res.txt) not started, $(grep -c $'\tOPEN\t' $TMP/res.txt) open, of $(wc -l < $TMP/items.txt)"
rm -rf $TMP
