#!/bin/bash
# All-t4 split, kept P0 types, --clsvec --drop pt (compute/allt4q/NOTE.md). Called by compute/c<k><s>_q/run.sh.
# usage (repo root): bash compute/allt4q/run_case.sh K S DIR <chunk> <chunks>
#   DIR/items.sha: sha256/16 of `mkcaseq.py K S` (checked before running). DIR/todo.txt optional (indices or ranges a-b).
#   env PAR (4), SC solve s, CC check s, BUDGET s (no item starts later), SOLVER (kissat)
# One printed line per item (tab separated):
#   ITEM idx type M T B2 B3 t Z verdict drat solve_s check_s sha_cnf sha_proof   (or ITEM idx NOT-STARTED budget)
K=$1; S=$2; DIR=$3; chunk=$4; chunks=$5; A=compute/allt4q; G=compute/harditems/genh.py
export PAR=${PAR:-4} SC=${SC:-3600} CC=${CC:-7200} BUDGET=${BUDGET:-9000} SOLVER=${SOLVER:-kissat} A G K S
echo "repo $(git rev-parse HEAD 2>/dev/null) genh $(sha256sum $G | cut -c1-16) gen826all $(sha256sum compute/harditems/gen826all.py | cut -c1-16) pencilreps $(sha256sum compute/allt4/pencilreps826.py | cut -c1-16) plan $(sha256sum compute/typeprune/plan_t4.txt | cut -c1-16)"
for t in kissat drat-trim; do src=$(dirname "$(readlink -f $TOOLS/$t)"); echo "tool $t $(git -C "$src" rev-parse HEAD 2>/dev/null || echo '?')"; done
python3 $A/mkcaseq.py $K $S > /tmp/all_items.txt
h=$(sha256sum /tmp/all_items.txt | cut -c1-16); echo "items $K-$S: $(wc -l < /tmp/all_items.txt) lines, sha $h (expected $(cat $DIR/items.sha))"
[ "$h" = "$(cat $DIR/items.sha)" ] || { echo "ITEM-LIST MISMATCH: abort"; exit 1; }
python3 - $chunk $chunks $DIR > /tmp/items.txt <<'PY'
import sys, os
ch, n, d = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
lines = open('/tmp/all_items.txt').read().split('\n')[:-1]
idx = range(len(lines))
if os.path.exists(f'{d}/todo.txt'):
    idx = []
    for t in open(f'{d}/todo.txt').read().split():
        a, _, b = t.partition('-'); idx += range(int(a), int(b or a) + 1)
for j, i in enumerate(idx):
    if j % n == ch: print(lines[i])
PY
echo "chunk $chunk/$chunks: $(wc -l < /tmp/items.txt) items, PAR=$PAR SC=$SC CC=$CC BUDGET=$BUDGET SOLVER=$SOLVER"
start=$(date +%s); export start
one() {
  IFS=$'\t' read -r i ty M T B2 B3 t Z <<< "$1"
  if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then printf 'ITEM\t%s\tNOT-STARTED\tbudget\n' $i; return; fi
  w=/tmp/w_$i; mkdir -p $w
  python3 $G 13 $K $S --p0type $ty --l1 $t --l2 $Z --p0 $M --pencil "$M;$T;$B2;$B3" --clsvec --drop pt > $w/c.cnf
  a=$(date +%s)
  { timeout $SC $TOOLS/$SOLVER -q $w/c.cnf $w/p.drat > $w/s.out 2>&1 || true; }
  b=$(date +%s)
  st=$(grep '^s ' $w/s.out | head -1); ver=-
  if [ "$st" = "s UNSATISFIABLE" ]; then
    ver=$({ timeout $CC $TOOLS/drat-trim $w/c.cnf $w/p.drat -t $CC 2>&1 || true; } | tr -d '\r' | grep -E '^s (VERIFIED|NOT VERIFIED)' | head -1)
  elif [ "$st" = "s SATISFIABLE" ]; then
    python3 src/extract_model.py 13 $w/s.out > $w/m.txt; ver="verify: $(python3 src/verify.py $w/m.txt 13 4 | tr '\n' ' ')"; echo "MODEL $i $(tr '\n' ' ' < $w/m.txt)"
  fi
  c=$(date +%s); hc=$(sha256sum $w/c.cnf | cut -c1-16); hp=$([ -s $w/p.drat ] && sha256sum $w/p.drat | cut -c1-16 || echo -)
  printf 'ITEM\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $i $ty $M $T $B2 $B3 $t $Z "${st:-s NO VERDICT}" "${ver:--}" $((b-a)) $((c-b)) $hc $hp
  rm -rf $w
}
export -f one
tr '\n' '\0' < /tmp/items.txt | xargs -0 -P $PAR -I{} bash -c 'one "{}"' | tee /tmp/res_$chunk.txt || true
echo "summary chunk $chunk: $(grep -c $'\ts UNSATISFIABLE\ts VERIFIED\t' /tmp/res_$chunk.txt) unsat-verified, $(grep -c 'NOT-STARTED' /tmp/res_$chunk.txt) not started, $(grep -c '^MODEL' /tmp/res_$chunk.txt) models, of $(wc -l < /tmp/items.txt)"
