#!/bin/bash
# q=13 case 7-24, t4 = 39 only (NOTE.md). 18,480 items = 14 canonical P0-pencils (reps.txt; P0 of type (6,0,1,7))
#   x l1 in {2,3,4,5,6,12} (ENCODING.md §8) x Z = S-points of L2 besides P0, all 220 3-subsets of {1..12} (§9).
# Item idx = ((rep-1)*6 + position of l1)*220 + index of Z in itertools.combinations(range(1,13),3).
# Each item: gen724.py -> kissat (SOLVER=cadical possible) -> drat-trim.
# usage (repo root): bash compute/c724_t39/run.sh <chunk> <chunks>
#   env PAR (4), SC solve s (1800), CC check s (1800), BUDGET s (17000: no item starts later; +SC+CC stays under the 355-min job limit), SOLVER (kissat)
# Items: compute/c724_t39/todo.txt if present (whitespace-separated indices or ranges a-b), else all; chunk = j % chunks.
# One printed line per item (tab separated):
#   ITEM idx rep l1 Z verdict drat solve_s check_s sha_cnf sha_proof    (or ITEM idx NOT-STARTED budget)
D=compute/c724_t39; chunk=$1; chunks=$2
export PAR=${PAR:-4} SC=${SC:-1800} CC=${CC:-1800} BUDGET=${BUDGET:-17000} SOLVER=${SOLVER:-kissat} D
python3 - $chunk $chunks > /tmp/items.txt <<'PY'
import sys, os
ch, n = map(int, sys.argv[1:3]); D = os.environ['D']
idx = range(14 * 6 * 220)
if os.path.exists(f'{D}/todo.txt'):
    idx = []
    for t in open(f'{D}/todo.txt').read().split():
        a, _, b = t.partition('-'); idx += range(int(a), int(b or a) + 1)
for j, i in enumerate(idx):
    if j % n == ch: print(i)
PY
echo "chunk $chunk/$chunks: $(wc -l < /tmp/items.txt) items, PAR=$PAR SC=$SC CC=$CC BUDGET=$BUDGET SOLVER=$SOLVER"
start=$(date +%s); export start
one() {
  i=$1
  if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then printf 'ITEM\t%s\tNOT-STARTED\tbudget\n' $i; return; fi
  read rep l1 Z < <(python3 -c "import itertools; i=$i; g, z = divmod(i, 220); r, j = divmod(g, 6); print(r + 1, (2,3,4,5,6,12)[j], ','.join(map(str, list(itertools.combinations(range(1, 13), 3))[z])))")
  read M Tn B2 B3 < <(sed -n "${rep}p" $D/reps.txt)
  w=/tmp/w_$i; mkdir -p $w
  python3 $D/gen724.py 13 7 24 --t4 39 --t3 6 --v4min 5 --nov4 6 --outv4 2 --def 12 --n5max 6 --tan 3 --p0type 6,0,1 --out3 72-72 \
    --l1 $l1 --l2 $Z --p0 $M --pencil "$M;$Tn;$B2;$B3" > $w/c.cnf
  a=$(date +%s)
  if [ "$SOLVER" = kissat ]; then { timeout $SC $TOOLS/kissat -q $w/c.cnf $w/p.drat > $w/s.out 2>&1 || true; }
  else { timeout $SC $TOOLS/cadical -q $w/c.cnf $w/p.drat > $w/s.out 2>&1 || true; }; fi
  b=$(date +%s)
  st=$(grep '^s ' $w/s.out | head -1); ver=-
  if [ "$st" = "s UNSATISFIABLE" ]; then
    ver=$({ timeout $CC $TOOLS/drat-trim $w/c.cnf $w/p.drat -t $CC 2>&1 || true; } | tr -d '\r' | grep -E '^s (VERIFIED|NOT VERIFIED)' | head -1)
  elif [ "$st" = "s SATISFIABLE" ]; then
    python3 src/extract_model.py 13 $w/s.out > $w/m.txt; ver="verify: $(python3 src/verify.py $w/m.txt 13 4 | tr '\n' ' ')"; echo "MODEL $i $(tr '\n' ' ' < $w/m.txt)"
  fi
  c=$(date +%s); hc=$(sha256sum $w/c.cnf | cut -c1-16); hp=$([ -s $w/p.drat ] && sha256sum $w/p.drat | cut -c1-16 || echo -)
  printf 'ITEM\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $i $rep $l1 "$Z" "${st:-s NO VERDICT}" "${ver:--}" $((b-a)) $((c-b)) $hc $hp
  rm -rf $w
}
export -f one
xargs -P $PAR -I{} bash -c 'one {}' < /tmp/items.txt | tee /tmp/res_$chunk.txt || true
echo "summary chunk $chunk: $(grep -c $'\ts UNSATISFIABLE\ts VERIFIED\t' /tmp/res_$chunk.txt) unsat-verified, $(grep -c 'NOT-STARTED' /tmp/res_$chunk.txt) not started, $(grep -c '^MODEL' /tmp/res_$chunk.txt) models, of $(wc -l < /tmp/items.txt)"
