#!/bin/bash
# Re-check stored proofs WITHOUT any solver: for every kept file of a chunk directory written by regen_chunk.sh,
#   1. the file's sha256 must be listed in SHA256SUMS;
#   2. the CNF is rebuilt by mkcnf.py from the manifest arguments and its sha256 must equal the manifest's cnf_sha256
#      (which regen_item.sh compared with the hash logged by the original run);
#   3. *.drat.zst: drat-trim must print 's VERIFIED' and write an LRAT proof (-L); *.lrat.zst: decompressed as is;
#   4. the LRAT proof must be accepted by lrat-check-strict ('c VERIFIED', exit 0, no error line) and by lrat-trim
#      (--rup -S --no-trim: exit 20, 's VERIFIED'); its sha256 is compared with the manifest (informative: equal for
#      route C and for drat-trim output of the same DRAT file).
# usage (repo root): bash compute/pg13_final/proof_archive/verify_stored.sh CHUNKDIR      env: BIN (checkers), TMPDIR
# Output: one 'VERIFY <family> <item> OK|FAIL ...' line per kept file and a final 'VERIFY-SUMMARY' line.
set -u
C=$1; D=compute/pg13_final/proof_archive; B=${BIN:?}
w=$(mktemp -d "${TMPDIR:-/tmp}/vs_XXXXXX"); ok=0; bad=0
(cd $C && sha256sum --quiet -c SHA256SUMS) || { echo "VERIFY-SUMMARY $C FAIL: SHA256SUMS does not match"; exit 1; }
tail -n +2 $C/manifest.tsv | while IFS=$'\t' read -r -a r; do
  fam=${r[0]}; item=${r[1]}; st=${r[-1]}; [ "$st" = OK ] || [ "$st" = OK-DRAT ] || continue
  tag=$(echo "$fam $item" | tr ' :,;' '____' | tr -cd 'A-Za-z0-9_.-' | cut -c1-120)
  for kind in drat lrat; do
    f=$C/proofs/$tag.$kind.zst; [ -f $f ] || continue
    v=OK; why=
    python3 $D/mkcnf.py $fam $item > $w/c.cnf
    [ "$(sha256sum < $w/c.cnf | cut -d' ' -f1)" = "${r[2]}" ] || { v=FAIL; why="$why cnf-hash"; }
    if [ $kind = drat ]; then
      zstd -q -d -c $f > $w/p.drat
      $B/drat-trim $w/c.cnf $w/p.drat -L $w/p.lrat > $w/d.out 2>&1
      tr -d '\r' < $w/d.out | grep -qx 's VERIFIED' || { v=FAIL; why="$why drat-trim"; }
      rm -f $w/p.drat
    else
      zstd -q -d -c $f > $w/p.lrat
    fi
    hl=$(sha256sum < $w/p.lrat | cut -d' ' -f1); [ "$hl" = "${r[13]}" ] && same=lrat-sha-equal || same=lrat-sha-differs
    if [ "$st" = OK-DRAT ]; then echo "VERIFY $fam $item $kind $v$why drat-trim-only(RAT)"; rm -f $w/p.lrat; continue; fi
    $B/lrat-check-strict $w/c.cnf $w/p.lrat > $w/l.out 2>&1; lrc=$?
    { [ $lrc = 0 ] && [ "$(grep -cx 'c VERIFIED' $w/l.out)" = 1 ] && ! grep -qiE 'NOT VERIFIED|FAILED|ERROR|WARNING|STRICT' $w/l.out; } || { v=FAIL; why="$why lrat-check-strict"; }
    $B/lrat-trim --rup -S --no-trim -q $w/c.cnf $w/p.lrat > $w/t.out 2>&1; trc=$?
    { [ $trc = 20 ] && grep -qx 's VERIFIED' $w/t.out; } || { v=FAIL; why="$why lrat-trim"; }
    echo "VERIFY $fam $item $kind $v$why $same"
    rm -f $w/p.lrat
  done
done | tee $w/all.txt
n=$(grep -c '^VERIFY ' $w/all.txt); nok=$(grep -c '^VERIFY .* OK ' $w/all.txt)
echo "VERIFY-SUMMARY $C: $nok of $n kept proofs re-checked OK (drat-trim on every DRAT; lrat-check-strict and lrat-trim on every LRAT except the $(grep -c 'drat-trim-only' $w/all.txt) OK-DRAT items)"
rm -rf $w
