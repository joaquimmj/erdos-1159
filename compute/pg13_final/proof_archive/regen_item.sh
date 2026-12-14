#!/bin/bash
# Regenerate the proof of ONE item, check it with every available checker, compress it, keep it, print one TSV line.
# (Production version of sample_item.sh: same steps, plus STORE and the hash of the kept DRAT file.)
# usage (repo root): bash compute/pg13_final/proof_archive/regen_item.sh FAMILY LOGGED_SHA[/LOGGED_PROOF_SHA] ARGS...
#   (ARGS as mkcnf.py; the hashes may be prefixes; '-' = not logged).  proof_match = yes if the regenerated DRAT file
#   has the hash logged for the proof that drat-trim checked in the original run (same solver build => same proof).
# env: BIN (dir with xccl, lrat-check-strict, lrat-trim, drat-trim, cadical, kissat), OUT (dir for kept proofs; empty =
#      do not keep; files above KEEPMAX bytes, default 4e9, are not kept), STORE (drat|lrat|both, default drat: what is
#      kept for the DRAT families; route C always keeps its LRAT proof), ZL (zstd level of the kept file, default 9), TO (time limit per tool, s, default 7200).
# Route C (FAMILY C): xccl writes the LRAT proof itself.  DRAT families: the original solver writes the DRAT proof
# (same solver and proof format as the original run script), drat-trim checks it and writes the core LRAT proof (-L);
# the LRAT proof is then checked by lrat-check-strict and by lrat-trim.  Kept files: <tag>.drat.zst and/or <tag>.lrat.zst.
# FAMILY is the mkcnf.py family (BLX928 and BLX1031 are passed as BLX).
# Output columns: see HDR below.  Verdict OK iff every checker run gave its verifying verdict; OK-DRAT iff drat-trim
# verified and the LRAT checkers could not be applied because the core has RAT lemmas (kissat proofs).
HDR="family\titem\tcnf_sha256\tsha_match\tcnf_bytes\tsolver\tsolve_s\tdrat_bytes\tdrat_zst_bytes\tdrattrim\tdrattrim_s\tlrat_lemmas\tlrat_bytes\tlrat_sha256\tstrict\tstrict_s\tlrattrim\tlrattrim_s\tzst_level\tlrat_zst_bytes\tzst_s\tlrat_zst_sha256\tdrat_zst_sha256\tdrat_sha256\tproof_match\trat_lemmas\tverdict"
[ "$1" = --header ] && { echo -e "$HDR"; exit 0; }
fam=$1; lsha=${2%%/*}; lpsha=-; case $2 in */*) lpsha=${2#*/};; esac; shift 2; case $fam in BLX*) fam=BLX;; C:*) fam=C;; esac; STORE=${STORE:-drat}; LZL=${LZL:-$ZL}   # LZL: zstd level of the LRAT file (only its size is recorded when STORE=drat)
D=compute/pg13_final/proof_archive; B=${BIN:?}; ZL=${ZL:-9}; TO=${TO:-7200}
tag=$(echo "$fam $*" | tr ' :,;' '____' | tr -cd 'A-Za-z0-9_.-' | cut -c1-120)
w=$(mktemp -d "${TMPDIR:-/tmp}/pa_XXXXXX")
now() { date +%s.%N; }; dt() { awk -v a=$1 -v b=$2 'BEGIN{printf "%.2f", b-a}'; }
python3 $D/mkcnf.py $fam "$@" > $w/c.cnf || { echo -e "$fam\t$*\tERROR-mkcnf"; rm -rf $w; exit 1; }
hc=$(sha256sum $w/c.cnf | cut -d' ' -f1); [ "${hc:0:${#lsha}}" = "$lsha" ] && m=yes || m=no; [ "$lsha" = - ] && m=n/a
solver=-; ss=-; db=-; dz=-; dv=-; ds=-; hd=-; hr=-; pm=n/a; nr=-
if [ $fam = C ]; then
  # streamed like compute/xcc/run_item.sh (route-C proofs reach tens of GB): xccl | tee -> lrat-check-strict (stdin),
  # lrat-trim (fifo), zstd (fifo), sha256 + byte count (fifo); nothing uncompressed is written to disk
  solver=xccl; mkfifo $w/f1 $w/f2 $w/f3
  a=$(now)
  { $B/lrat-trim --rup -S --no-trim -q $w/c.cnf $w/f1 > $w/t.out 2>&1; echo $? > $w/t.rc; now > $w/t.end; } &
  if [ -n "$OUT" ]; then { zstd -q -$ZL -T1 -c < $w/f2 > $w/p.lrat.zst; now > $w/z.end; } &
  else { cat $w/f2 > /dev/null; : > $w/p.lrat.zst; now > $w/z.end; } & fi   # hash-only mode: nothing compressed
  { tee >(sha256sum | cut -d' ' -f1 > $w/h.txt) < $w/f3 | awk '!/ d /{n++} END{print n}' > $w/n.txt; } &
  { timeout $TO $B/xccl $w/c.cnf 2> $w/x.err; echo $? > $w/x.rc; now > $w/x.end; } | tee $w/f1 $w/f2 $w/f3 | tee >(wc -c > $w/b.txt) |
    { $B/lrat-check-strict $w/c.cnf > $w/l.out 2>&1; echo $? > $w/l.rc; now > $w/l.end; }
  wait; sleep 1
  ss=$(dt $a $(cat $w/x.end)); ls_=$(dt $a $(cat $w/l.end)); ts=$(dt $a $(cat $w/t.end)); zs=$(dt $a $(cat $w/z.end))
  lrc=$(cat $w/l.rc); trc=$(cat $w/t.rc); lb=$(cat $w/b.txt); hl=$(cat $w/h.txt); nl=$(cat $w/n.txt)
  grep -q 'refuted (empty clause emitted)' $w/x.err && [ "$(cat $w/x.rc)" = 0 ] || { echo -e "$fam\t$*\t$hc\t$m\tERROR-xccl"; rm -rf $w; exit 1; }
else
  case $fam in T3|B825|B825C|B825P|BLX) solver=cadical; opt="";; T4) solver=cadical; opt="--sat --inprocessing=0";; B627) solver=cadical; opt=--no-binary;; B739|B826) solver=kissat; opt="";; esac
  a=$(now); timeout $TO $B/$solver -q $opt $w/c.cnf $w/p.drat > $w/s.out 2>&1; ss=$(dt $a $(now))
  grep -q '^s UNSATISFIABLE' $w/s.out || { echo -e "$fam\t$*\t$hc\t$m\t-\t$solver\t$ss\tNOT-UNSAT"; rm -rf $w; exit 1; }
  db=$(stat -c %s $w/p.drat); hr=$(sha256sum $w/p.drat | cut -d' ' -f1)
  if [ "$lpsha" != - ]; then [ "${hr:0:${#lpsha}}" = "$lpsha" ] && pm=yes || pm=no; fi
  zstd -q -$ZL -T1 -c $w/p.drat > $w/p.drat.zst; dz=$(stat -c %s $w/p.drat.zst); hd=$(sha256sum $w/p.drat.zst | cut -d' ' -f1)
  a=$(now); $B/drat-trim $w/c.cnf $w/p.drat -L $w/p.lrat -t $TO > $w/d.out 2>&1; ds=$(dt $a $(now))
  dv=$(tr -d '\r' < $w/d.out | grep -m1 -E '^s (VERIFIED|NOT VERIFIED)' | tr ' ' _); dv=${dv:-none}
  nr=$(tr -d '\r' < $w/d.out | grep -oE '^c [0-9]+ RAT lemmas in core' | grep -oE '[0-9]+'); nr=${nr:--}
  rm -f $w/p.drat
fi
if [ $fam != C ]; then
lb=$(stat -c %s $w/p.lrat); hl=$(sha256sum $w/p.lrat | cut -d' ' -f1)
nl=$(grep -vc ' d ' $w/p.lrat)
a=$(now); $B/lrat-check-strict $w/c.cnf $w/p.lrat > $w/l.out 2>&1; lrc=$?; ls_=$(dt $a $(now))
a=$(now); $B/lrat-trim --rup -S --no-trim -q $w/c.cnf $w/p.lrat > $w/t.out 2>&1; trc=$?; ts=$(dt $a $(now))
a=$(now); zstd -q -$LZL -T1 -c $w/p.lrat > $w/p.lrat.zst; zs=$(dt $a $(now))
fi
sv=$(grep -m1 -xE 'c (NOT )?VERIFIED' $w/l.out | tr ' ' _); bad=$(grep -ciE 'NOT VERIFIED|FAILED|ERROR|WARNING|STRICT|failed' $w/l.out)
[ "$lrc" = 0 ] && [ "$sv" = c_VERIFIED ] && [ "$bad" = 0 ] || sv="FAIL(rc=$lrc,${sv:-none},bad=$bad)"
tv=$(grep -m1 -xE 's (NOT )?VERIFIED' $w/t.out | tr ' ' _); [ "$trc" = 20 ] && [ "$tv" = s_VERIFIED ] || tv="FAIL(rc=$trc,${tv:-none})"
zb=$(stat -c %s $w/p.lrat.zst)
hz=$(sha256sum $w/p.lrat.zst | cut -d' ' -f1)
v=OK; [ "$sv" != c_VERIFIED ] && v=FAIL; [ "$tv" != s_VERIFIED ] && v=FAIL
# drat-trim's LRAT output keeps RAT steps (negative hints), which both LRAT checkers here reject (RUP only); a DRAT proof
# with RAT lemmas in its core is then accepted on drat-trim's verdict alone, as in the original run: OK-DRAT
if [ $fam != C ]; then
  if [ "$dv" != s_VERIFIED ]; then v=FAIL; elif [ $v = FAIL ] && [ "$nr" != - ] && [ "$nr" -gt 0 ]; then v=OK-DRAT; fi
fi
[ $m = no ] && v=FAIL-cnf-hash
if [ -n "$OUT" ] && { [ $v = OK ] || [ $v = OK-DRAT ]; }; then
  mkdir -p $OUT
  if [ $fam = C ] || { [ $STORE != drat ] && [ $v = OK ]; }; then [ $zb -le ${KEEPMAX:-4000000000} ] && mv $w/p.lrat.zst $OUT/$tag.lrat.zst; fi
  if [ $fam != C ] && [ $STORE != lrat ]; then [ $dz -le ${KEEPMAX:-4000000000} ] && mv $w/p.drat.zst $OUT/$tag.drat.zst; fi
fi
echo -e "$fam\t$*\t$hc\t$m\t$(stat -c %s $w/c.cnf)\t$solver\t$ss\t$db\t$dz\t$dv\t$ds\t$nl\t$lb\t$hl\t$sv\t$ls_\t$tv\t$ts\t$ZL/$LZL\t$zb\t$zs\t$hz\t$hd\t$hr\t$pm\t$nr\t$v"
rm -rf $w
