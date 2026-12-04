#!/bin/bash
# q=13 case(s) of cases.txt, split (t,K) x Z x Zm (NOTE.md, one item = one Z-item of 220 leaves); usage (repo root): bash compute/<name>/run.sh <chunk> <chunks>
# env: PAR (parallel items, default 4), SL (cadical s/leaf, 300), DL (drat-trim s/leaf, 600),
#      BUDGET (s after which no item starts, 17000).
# Optional todo.txt in the experiment dir: run only these items (one per line); same <chunks> as the first run.
export D=$(dirname "$0"); chunk=$1; chunks=$2
mkdir -p out
export PAR=${PAR:-4} SL DL BUDGET=${BUDGET:-17000}
echo "gen_cube sha256 $(sha256sum src/gen_cube.py | cut -c1-16) (expected df71d9b2c88e2ca0), gen2 $(sha256sum $D/gen2.py | cut -c1-16)"
PYTHONPATH=src python3 $D/items.py $chunk $chunks > out/items_$chunk.txt
if [ -f $D/todo.txt ]; then grep -Fxf $D/todo.txt out/items_$chunk.txt > out/items_$chunk.tmp || true; mv out/items_$chunk.tmp out/items_$chunk.txt; fi
echo "chunk $chunk/$chunks: $(wc -l < out/items_$chunk.txt) items, PAR=$PAR"
start=$(date +%s); export start
xargs -P $PAR -I{} bash -c 'if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then echo "ITEM {} NOT-STARTED (budget)"; else bash $D/item.sh {}; fi' < out/items_$chunk.txt | tee out/result_$chunk.txt
r=out/result_$chunk.txt
echo "summary chunk $chunk: $(grep -c "^ITEM .* UNSAT-VERIFIED" $r) Z-items UNSAT-VERIFIED (all 220 leaves), $(grep -c "^ITEM .* OPEN" $r) open, $(grep -c " SAT " $r) SAT leaves, $(grep -c NOT-STARTED $r) not started, of $(wc -l < out/items_$chunk.txt)"
