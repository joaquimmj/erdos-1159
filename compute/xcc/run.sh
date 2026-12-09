#!/bin/bash
# xcc route for one case (compute/xcc/NOTE.md), for compute.yml.  usage (repo root): bash compute/xcc/run.sh <chunk> <chunks>
# env: CASE=K-S (or K and S); DIR (default compute/x<K><S>): DIR/items.sha = sha256/16 of `mkcaseq.py K S` (checked
#      before running), DIR/todo.txt optional (indices or ranges a-b, whitespace separated);
#      PAR parallel items (4; each item = xccl piped into lrat-check-strict and lrat-trim), XC per-item cap in s (3600),
#      BUDGET s after the start of the item loop when no further item starts (16800 = 280 min; job limit 355 min).
# Prints the TOOLS lines (tools.sh), one XITEM line per item of this chunk (run_item.sh; 'XITEM case idx NOT-STARTED budget'
# for items not started in time), and a summary line.  Item idx = row idx of compute/allt4q/mkcaseq.py K S.
if [ -n "$CASE" ]; then K=${CASE%-*}; S=${CASE#*-}; fi
: "${K:?set CASE=K-S}" "${S:?set CASE=K-S}"
chunk=$1; chunks=$2; DIR=${DIR:-compute/x$K$S}
export PAR=${PAR:-4} XC=${XC:-3600} BUDGET=${BUDGET:-16800} K S
echo "repo $(git rev-parse HEAD 2>/dev/null) case $K-$S chunk $chunk/$chunks DIR $DIR PAR=$PAR XC=$XC BUDGET=$BUDGET nproc $(nproc)"
source compute/xcc/tools.sh || { echo "TOOLS FAILED: abort"; exit 1; }
[ -s $DIR/items.sha ] || { echo "no $DIR/items.sha: abort"; exit 1; }
L=$(mktemp -d /tmp/xrun_XXXXXX)
python3 compute/allt4q/mkcaseq.py $K $S > $L/all.txt
h=$(sha256sum $L/all.txt | cut -c1-16); echo "items $K-$S: $(wc -l < $L/all.txt) lines, sha $h (expected $(cat $DIR/items.sha))"
[ "$h" = "$(cat $DIR/items.sha)" ] || { echo "ITEM-LIST MISMATCH: abort"; exit 1; }
python3 - $chunk $chunks $DIR $L > $L/items.txt <<'PY'
import sys, os
ch, n, d, L = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
lines = open(f'{L}/all.txt').read().split('\n')[:-1]
idx = range(len(lines))
if os.path.exists(f'{d}/todo.txt'):
    idx = []
    for t in open(f'{d}/todo.txt').read().split():
        a, _, b = t.partition('-'); idx += range(int(a), int(b or a) + 1)
for j, i in enumerate(idx):
    if j % n == ch: print(lines[i])
PY
echo "chunk $chunk/$chunks: $(wc -l < $L/items.txt) items$( [ -f $DIR/todo.txt ] && echo ' (todo.txt)')"
start=$(date +%s); export start
one() {
  IFS=$'\t' read -r i ty M T B2 B3 t Z <<< "$1"
  if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then printf 'XITEM\t%s\t%s\tNOT-STARTED\tbudget\n' "$K-$S" $i; return; fi
  bash compute/xcc/run_item.sh $K $S $i $ty $M $T $B2 $B3 $t $Z
}
export -f one
tr '\n' '\0' < $L/items.txt | xargs -0 -P $PAR -I{} bash -c 'one "{}"' | tee $L/res.txt || true
echo "summary $K-$S chunk $chunk: $(grep -c $'\tUNSAT\t.*\tc VERIFIED\ts VERIFIED\t' $L/res.txt) unsat-verified, $(grep -c $'\tTIMEOUT\t' $L/res.txt) timeout, $(grep -c 'NOT-STARTED' $L/res.txt) not started, $(grep -c $'\tRELAXED-SAT\t' $L/res.txt) relaxed-sat, $(grep -c '^MODEL' $L/res.txt) models, $(grep -cE $'^XITEM\t.*\t(ERROR|ANOMALY|CHECK-FAIL)' $L/res.txt) errors, of $(wc -l < $L/items.txt), $(( $(date +%s) - start )) s"
rm -rf $L
