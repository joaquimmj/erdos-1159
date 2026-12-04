#!/bin/bash
# Case 11-34, t4 = 82 of PG(2,13): typed CNF in the triangle frame, 1386 exhaustive items (see items.py, NOTE.md).
# usage (repo root): bash compute/u_t1134_82/run.sh <chunk> <chunks>   ; env: PAR (parallel items, default 4),
# KL (kissat seconds per item, 2400), DL (drat-trim seconds, 2400), BUDGET (seconds before no new item starts, 16000).
# Optional compute/u_t1134_82/todo.txt: only these items (one 'a,b,c,d' per line), e.g. for reruns.
D=compute/u_t1134_82; chunk=$1; chunks=$2
mkdir -p out
export PAR=${PAR:-4} KL BUDGET=${BUDGET:-16000} DL
python3 $D/items.py $chunk $chunks > out/items_$chunk.txt
if [ -f $D/todo.txt ]; then grep -Fxf $D/todo.txt out/items_$chunk.txt > out/items_$chunk.tmp || true; mv out/items_$chunk.tmp out/items_$chunk.txt; fi
echo "chunk $chunk/$chunks: $(wc -l < out/items_$chunk.txt) items, PAR=$PAR"
start=$(date +%s); export start
cp out/items_$chunk.txt out/run_$chunk.txt
xargs -P $PAR -I{} bash -c 'if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then echo "ITEM {} NOT-STARTED (budget)"; else bash '$D'/item.sh {}; fi' < out/run_$chunk.txt | tee out/result_$chunk.txt
echo "summary chunk $chunk: $(grep -c UNSAT-VERIFIED out/result_$chunk.txt) UNSAT-VERIFIED, $(grep -c ' SAT ' out/result_$chunk.txt) SAT, $(grep -c NO-VERDICT out/result_$chunk.txt) no verdict, $(grep -c NOT-STARTED out/result_$chunk.txt) not started, $(grep -c UNCHECKED out/result_$chunk.txt) unchecked"
