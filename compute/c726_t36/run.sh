#!/bin/bash
# q=13 case 7-26, t4 = 36 only (NOTE.md). Frame D (NOTE.md §2): items = the canonical leaves (lam, Zinf, Z0, Z1) of
#   leaves726.py, one per line of leaves726.txt.gz (idx = line number - 1); D = (0,0,1) outside S of type (10,0,0,4).
# Each item: gen726.py -> kissat (SOLVER=cadical possible) -> drat-trim.
# usage (repo root): bash compute/c726_t36/run.sh <chunk> <chunks>
#   env PAR (4), SC solve s (1800), CC check s (1800), BUDGET s (17000: no item starts later; +SC+CC stays under the
#   355-min job limit), SOLVER (kissat), TOOLS (dir with kissat, cadical, drat-trim), WD (work dir, /tmp)
# Items: compute/c726_t36/todo.txt if present (whitespace-separated indices or ranges a-b), else all; chunk = j % chunks.
# One printed line per item (tab separated):
#   ITEM idx lam Zinf Z0 Z1 verdict drat solve_s check_s sha_cnf16 sha_proof16    (or ITEM idx NOT-STARTED budget)
D=compute/c726_t36; chunk=$1; chunks=$2
export PAR=${PAR:-4} SC=${SC:-1800} CC=${CC:-1800} BUDGET=${BUDGET:-17000} SOLVER=${SOLVER:-kissat} D
WD=${WD:-/tmp}; TODO=${TODO:-$D/todo.txt}; export WD TODO
python3 - $chunk $chunks > $WD/items.txt <<'PY'
import sys, os, gzip, hashlib
ch, n = map(int, sys.argv[1:3]); D = os.environ['D']
raw = gzip.open(f'{D}/leaves726.txt.gz', 'rb').read()
assert hashlib.sha256(raw).hexdigest()[:16] == '7445351fdd85004a', 'leaves726.txt.gz is not the reviewed file'
L = raw.decode().splitlines(); N = len(L); assert N == 332710, N
idx = range(N)
if os.path.exists(os.environ['TODO']):
    idx = []
    for t in open(os.environ['TODO']).read().split():
        a, _, b = t.partition('-'); idx += range(int(a), int(b or a) + 1)
for j, i in enumerate(idx):
    if j % n == ch: print(i, L[i])
PY
echo "chunk $chunk/$chunks: $(wc -l < $WD/items.txt) items, PAR=$PAR SC=$SC CC=$CC BUDGET=$BUDGET SOLVER=$SOLVER gen726 $(sha256sum $D/gen726.py | cut -c1-16)"
start=$(date +%s); export start
one() {
  i=$1; lam=$2; Zi=$3; Z0=$4; Z1=$5
  if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then printf 'ITEM\t%s\tNOT-STARTED\tbudget\n' $i; return; fi
  w=$WD/w726_$i; mkdir -p $w
  python3 $D/gen726.py 13 7 26 --t4 36 --t3 36 --t2 1 --v4min 2 --def 38 --tan 2 \
    --stypes "2,1,9,2;3,0,8,3;3,1,6,4;4,0,5,5;4,1,3,6;5,0,2,7" --notypes "8,0,6,0;8,1,4,1;9,0,3,2;9,1,1,3;10,0,0,4" \
    --frame4 "$lam;$Zi;$Z0;$Z1" > $w/c.cnf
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
  printf 'ITEM\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $i $lam $Zi $Z0 $Z1 "${st:-s NO VERDICT}" "${ver:--}" $((b-a)) $((c-b)) $hc $hp
  rm -rf $w
}
export -f one
xargs -P $PAR -L 1 bash -c 'one "$@"' _ < $WD/items.txt | tee $WD/res_$chunk.txt || true
echo "summary chunk $chunk: $(grep -c $'\ts UNSATISFIABLE\ts VERIFIED\t' $WD/res_$chunk.txt) unsat-verified, $(grep -c 'NOT-STARTED' $WD/res_$chunk.txt) not started, $(grep -c '^MODEL' $WD/res_$chunk.txt) models, of $(wc -l < $WD/items.txt)"
