#!/bin/bash
# q=13 case 6-24, t4=36 (lemma-free): 1416 items = 236 canonical P0-pencils (reps.txt) x l1 in {2,3,4,5,6,12}.
# Item idx = 6*(rep-1) + position of l1. Each: gen624.py --def 0 --tan 3 --pencil ... -> cadical -> drat-trim.
# usage (repo root): bash compute/c624_t36/run.sh <chunk> <chunks>   env PAR (4), SC solve s (3600), CC check s (3000)
# If compute/c624_t36/todo.txt exists, only its indices are run. One printed line per item:
# ITEM idx rep l1 pencil verdict drat solve_s check_s sha_cnf sha_proof
D=compute/c624_t36; chunk=$1; chunks=$2
export PAR=${PAR:-4} SC=${SC:-3600} CC=${CC:-3000} D
python3 - $chunk $chunks > /tmp/items.txt <<'PY'
import sys, os
ch, n = map(int, sys.argv[1:3]); D = os.environ['D']
idx = range(236 * 6)
if os.path.exists(f'{D}/todo.txt'): idx = [int(x) for x in open(f'{D}/todo.txt').read().split()]
for j, i in enumerate(idx):
    if j % n == ch: print(i)
PY
echo "chunk $chunk/$chunks: $(wc -l < /tmp/items.txt) items, PAR=$PAR SC=$SC CC=$CC"
one() {
  i=$1; L1S=(2 3 4 5 6 12); rep=$((i/6+1)); l1=${L1S[$((i%6))]}
  read M Tn B2 B3 < <(sed -n "${rep}p" $D/reps.txt)
  w=/tmp/w_$i; mkdir -p $w
  python3 $D/gen624.py 13 6 24 --def 0 --tan 3 --l1 $l1 --p0 $M --pencil "$M;$Tn;$B2;$B3" > $w/c.cnf
  a=$(date +%s); { timeout $SC $TOOLS/cadical -q $w/c.cnf $w/p.drat > $w/s.out 2>&1 || true; }; b=$(date +%s)
  st=$(grep '^s ' $w/s.out | head -1); ver=-
  if [ "$st" = "s UNSATISFIABLE" ]; then
    ver=$({ timeout $CC $TOOLS/drat-trim $w/c.cnf $w/p.drat -t $CC 2>&1 || true; } | tr -d '\r' | grep -E '^s (VERIFIED|NOT VERIFIED)' | head -1)
  elif [ "$st" = "s SATISFIABLE" ]; then
    python3 src/extract_model.py 13 $w/s.out > $w/m.txt; ver="verify: $(python3 src/verify.py $w/m.txt 13 4 | tr '\n' ' ')"; echo "MODEL $i $(tr '\n' ' ' < $w/m.txt)"
  fi
  c=$(date +%s); hc=$(sha256sum $w/c.cnf | cut -c1-16); hp=$([ -s $w/p.drat ] && sha256sum $w/p.drat | cut -c1-16 || echo -)
  printf 'ITEM\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $i $rep $l1 "$M;$Tn;$B2;$B3" "${st:-s NO VERDICT}" "${ver:--}" $((b-a)) $((c-b)) $hc $hp
  rm -rf $w
}
export -f one
xargs -P $PAR -I{} bash -c 'one {}' < /tmp/items.txt || true
