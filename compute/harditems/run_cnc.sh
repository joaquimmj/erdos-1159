#!/bin/bash
# All-t4 pencil split (index map of ../c929_all) with --clsvec --drop pt (NOTE.md §2-§3); every item solved by
# cube-and-conquer (cnc_item.sh: look-ahead cubes from la.c, each leaf kissat + drat-trim, cover-pure drat-trim).
# usage (repo root): bash compute/harditems/<dir>/run.sh <chunk> <chunks>   (wrapper sets D K S TYPE; MODE=cnc)
#   env PAR (4), BUDGET s (12000: no item starts later), HARD s (20100: DEADLINE of cnc_item.sh = start + HARD, no solver
#   runs past it, items still running end OPEN and are printed before the 355-min job limit), FLAGS ("--clsvec --drop pt"),
#   DEPTH (8), DEPTH2 (4), CT (60), MONO_T (120), CSC (3600), CCC (7200), OUT (out: optional copies of the per-item leaf
#   logs for the artifact)
# $TOOLS/kissat and $TOOLS/drat-trim must run, otherwise nothing runs. Stderr of the items goes to a file that is printed
#   at the end with the prefix "stderr: ", so no unlocked write can split a block of the job log.
# Items: $D/todo.txt if present (indices or ranges a-b; deduplicated and sorted), else all; chunk = j % chunks.
# If $D/items.sha exists, the index map of this script (idx, type, M, T, B2, B3, l1, Z) must have that sha256/16, and so
# must `compute/allt4q/mkcaseq.py K S` (the c<k><s>_q item list); otherwise nothing runs.
# Everything needed for acceptance is PRINTED (only job logs are collectable, not artifacts). Per run one header line
#   CNCRUN case=K-S type=TYPE flags=FLAGS items=<sha16> reps=<sha16> la=<sha16 of the la binary> ... (tab separated)
# and per item one block, printed atomically (flock) so blocks of parallel items never interleave:
#   LEAF idx <row of cubes.log>                one line per leaf (CUBE j lits solver drat solve_ms check_ms sha256_leaf_cnf)
#   MODEL idx <points> / MODELCHECK idx <verify.py output>    only if the item is SAT (src/extract_model.py + src/verify.py)
#   ITEM idx K-S rep l1 Z verdict leaves verified recubed cover solve_ms check_ms wasted_ms sha_cnf digest cover_sha
#     (17 tab-separated fields; sha_cnf, digest (= sha256 of exactly the LEAF rows, each + "\n"), cover_sha are full
#     sha256; verdict UNSAT-VERIFIED iff the cover (or s_trivial) and every leaf are drat-trim s VERIFIED; SAT; OPEN)
#   or ITEM idx NOT-STARTED budget
chunk=$1; chunks=$2; H=compute/harditems
export PAR=${PAR:-4} BUDGET=${BUDGET:-12000} HARD=${HARD:-20100} FLAGS=${FLAGS:---clsvec --drop pt} DEPTH=${DEPTH:-8} DEPTH2=${DEPTH2:-4} CT=${CT:-60} MONO_T=${MONO_T:-120} CSC=${CSC:-3600} CCC=${CCC:-7200} OUT=${OUT:-out} D K S TYPE H
for t in kissat drat-trim; do [ -x "$TOOLS/$t" ] || { echo "$TOOLS/$t missing or not executable: abort"; exit 1; }; done
[ -n "$("$TOOLS/kissat" --version 2>/dev/null)" ] || { echo "$TOOLS/kissat does not run: abort"; exit 1; }
NREP=$(grep -c . $D/reps.txt); export NREP; mkdir -p $OUT
TMP=$(mktemp -d ${TMPDIR:-/tmp}/hc_${K}_${S}_XXXXXX); export TMP
gcc -O2 -o $TMP/la $H/la.c || { echo "la build failed: abort"; exit 1; }      # always rebuilt from the logged source
export LA=$TMP/la
python3 - > $TMP/map.txt <<'PY'
import itertools, os
reps = [l.split() for l in open(f"{os.environ['D']}/reps.txt") if l.strip()]; Zs = list(itertools.combinations(range(1, 13), 3))
for i in range(len(reps) * 3 * 220):
    g, z = divmod(i, 220); r, j = divmod(g, 3)
    print(i, os.environ['TYPE'], *reps[r], (2, 3, 4)[j], ','.join(map(str, Zs[z])), sep='\t')
PY
hmap=$(sha256sum $TMP/map.txt | cut -c1-16)
if [ -f $D/items.sha ]; then
  hq=$(python3 compute/allt4q/mkcaseq.py $K $S | sha256sum | cut -c1-16)
  echo "items $K-$S: $(wc -l < $TMP/map.txt) lines, sha $hmap, mkcaseq $hq (expected $(cat $D/items.sha))"
  { [ "$hmap" = "$(cat $D/items.sha)" ] && [ "$hq" = "$hmap" ]; } || { echo "ITEM-LIST MISMATCH: abort"; rm -rf $TMP; exit 1; }
fi
echo "repo $(git rev-parse HEAD 2>/dev/null) genh $(sha256sum $H/genh.py | cut -c1-16) gen826all $(sha256sum $H/gen826all.py | cut -c1-16) la.c $(sha256sum $H/la.c | cut -c1-16) cnc $(sha256sum $H/cnc_item.sh | cut -c1-16) run_cnc $(sha256sum $H/run_cnc.sh | cut -c1-16)"
for t in kissat drat-trim; do src=$(dirname "$(readlink -f $TOOLS/$t)"); echo "tool $t $(git -C "$src" rev-parse HEAD 2>/dev/null || echo '?') $(sha256sum $(readlink -f $TOOLS/$t) | cut -c1-16)"; done
printf 'CNCRUN\tcase=%s\ttype=%s\tflags=%s\titems=%s\treps=%s\tla=%s\tDEPTH=%s\tDEPTH2=%s\tCT=%s\tCSC=%s\tCCC=%s\tMONO_T=%s\n' \
  "$K-$S" "$TYPE" "$FLAGS" $hmap $(sha256sum $D/reps.txt | cut -c1-16) $(sha256sum $LA | cut -c1-16) $DEPTH $DEPTH2 $CT $CSC $CCC $MONO_T
python3 - $chunk $chunks > $TMP/items.txt <<'PY'
import sys, os
ch, n = map(int, sys.argv[1:3]); D = os.environ['D']; N = int(os.environ['NREP']) * 3 * 220
idx = range(N)
if os.path.exists(f'{D}/todo.txt'):
    s = set()
    for t in open(f'{D}/todo.txt').read().split():
        a, _, b = t.partition('-'); s.update(range(int(a), int(b or a) + 1))
    idx = sorted(i for i in s if 0 <= i < N)
for j, i in enumerate(idx):
    if j % n == ch: print(i)
PY
echo "chunk $chunk/$chunks: $(wc -l < $TMP/items.txt) items, PAR=$PAR BUDGET=$BUDGET HARD=$HARD"
start=$(date +%s); DEADLINE=$((start + HARD)); export start DEADLINE
one() {
  i=$1
  if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then flock $TMP/print.lock printf 'ITEM\t%s\tNOT-STARTED\tbudget\n' $i; return; fi
  IFS=$'\t' read -r _ ty M Tn B2 B3 l1 Z < <(sed -n "$((i + 1))p" $TMP/map.txt)
  rep=$(( i / 660 + 1 ))
  w=$(mktemp -d $TMP/w_$i.XXXXXX)
  python3 $H/genh.py 13 $K $S --p0type $ty --l1 $l1 --l2 $Z --p0 $M --pencil "$M;$Tn;$B2;$B3" $FLAGS > $w/c.cnf 2> $w/genh.err
  hc=$(sha256sum $w/c.cnf | cut -c1-64)
  r=$(bash $H/cnc_item.sh $w/c.cnf $w/cnc 2> $w/cnc.err | grep '^CNC ')
  read _ verd lv uv rc cov so ch wa _ dg cs <<< "$r"
  [ -n "$verd" ] || verd=OPEN
  { while IFS= read -r row; do printf 'LEAF\t%s\t%s\n' $i "$row"; done < $w/cnc/cubes.log
    if [ "$verd" = SAT ]; then
      python3 src/extract_model.py 13 $w/cnc/sat.out > $w/m.txt 2> $w/m.err
      printf 'MODEL\t%s\t%s\n' $i "$(tr '\n' ' ' < $w/m.txt)"
      printf 'MODELCHECK\t%s\t%s\n' $i "$(python3 src/verify.py $w/m.txt 13 4 2>&1 | tr '\n' ' ')"
    fi
    printf 'ITEM\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $i "$K-$S" $rep $l1 "$Z" $verd "${lv#leaves=}" "${uv#unsat_verified=}" \
      "${rc#recubed=}" "${cov#cover=}" "${so#solve_ms=}" "${ch#check_ms=}" "${wa#wasted_ms=}" $hc "${dg#digest=}" "${cs#cover_sha=}"
  } > $w/block
  flock $TMP/print.lock cat $w/block
  cp $w/cnc/cubes.log $OUT/.leaves_${K}_${S}_$i.tsv.tmp && mv $OUT/.leaves_${K}_${S}_$i.tsv.tmp $OUT/leaves_${K}_${S}_$i.tsv
  if [ "$verd" = SAT ]; then cp $w/cnc/sat.out $OUT/sat_${K}_${S}_$i.out; cp $w/c.cnf $OUT/sat_${K}_${S}_$i.cnf; fi
  rm -rf $w
}
export -f one
xargs -P $PAR -I{} bash -c 'one {}' < $TMP/items.txt 2> $TMP/err.log | tee $TMP/res.txt || true
[ -s $TMP/err.log ] && sed 's/^/stderr: /' $TMP/err.log | head -200
echo "summary chunk $chunk: $(grep -c $'^ITEM\t.*\tUNSAT-VERIFIED\t' $TMP/res.txt) unsat-verified, $(grep -c $'\tNOT-STARTED\t' $TMP/res.txt) not started, $(grep -c $'^ITEM\t.*\tOPEN\t' $TMP/res.txt) open, $(grep -c $'^MODEL\t' $TMP/res.txt) SAT, of $(wc -l < $TMP/items.txt)"
rm -rf $TMP
