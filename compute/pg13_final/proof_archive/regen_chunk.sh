#!/bin/bash
# Regenerate, check, compress and keep the proofs of one chunk of a family (items.py), PAR items at a time.
# usage (repo root): bash compute/pg13_final/proof_archive/regen_chunk.sh FAMILY CHUNK CHUNKS [OUTDIR]
# env: BIN (tools: xccl lrat-check-strict lrat-trim drat-trim cadical kissat), PAR (4), STORE (drat|lrat|both, default
#      drat), ZL (zstd level, default 19), KEEP (1 = keep the compressed proofs, 0 = only hashes and verdicts),
#      BUDGET (s after which no item is started, default 19000), TO (per-tool limit, s, default 7200).
# Writes OUTDIR/<FAMILY>_<CHUNK>of<CHUNKS>/: manifest.tsv (one regen_item.sh line per item), proofs/*.zst (KEEP=1),
# SHA256SUMS (of every file in proofs/ and of manifest.tsv), tools.txt; prints a summary line.
# An item counts only with verdict OK in its manifest line: CNF hash equal to the logged hash (where one was logged),
# drat-trim 's VERIFIED' (DRAT families), lrat-check-strict 'c VERIFIED' and lrat-trim 's VERIFIED' on the LRAT proof;
# OK-DRAT = drat-trim 's VERIFIED' only (the core has RAT lemmas, which the two RUP-only LRAT checkers do not accept).
set -u
fam=$1; ch=$2; n=$3; O=${4:-out}/${fam/:/_}_${ch}of${n}
D=compute/pg13_final/proof_archive
export BIN=${BIN:?} STORE=${STORE:-drat} ZL=${ZL:-19} TO=${TO:-7200} TMPDIR=${TMPDIR:-/tmp}
PAR=${PAR:-4}; BUDGET=${BUDGET:-19000}; KEEP=${KEEP:-1}
mkdir -p $O; O=$(cd $O && pwd); [ "$KEEP" = 1 ] && export OUT=$O/proofs || export OUT=
{
  echo "repo $(git rev-parse HEAD 2>/dev/null || echo -)"
  for f in $D/items.py $D/mkcnf.py $D/regen_item.sh $D/regen_chunk.sh; do echo "file $f $(sha256sum $f | cut -d' ' -f1)"; done
  for t in xccl lrat-check-strict lrat-trim drat-trim cadical kissat; do [ -x $BIN/$t ] && echo "bin $t $(sha256sum $(readlink -f $BIN/$t) | cut -d' ' -f1)"; done
  echo "env STORE=$STORE ZL=$ZL KEEP=$KEEP PAR=$PAR TO=$TO"
} > $O/tools.txt
python3 $D/items.py $fam $ch $n > $O/items.tsv
bash $D/regen_item.sh --header > $O/manifest.tsv
start=$(date +%s); export start BUDGET D
xargs -P $PAR -d '\n' -I{} bash -c '
  IFS=$'"'"'\t'"'"' read -r f s a <<< "{}"
  if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then echo -e "$f\t$a\tNOT-STARTED"; exit 0; fi
  bash $D/regen_item.sh $f $s $a' < $O/items.tsv >> $O/manifest.tsv
(cd $O && { [ -d proofs ] && find proofs -type f | sort | xargs -r sha256sum; sha256sum manifest.tsv items.tsv tools.txt; } > SHA256SUMS)
ok=$(awk -F'\t' 'NR>1 && $NF=="OK"' $O/manifest.tsv | wc -l); od=$(awk -F'\t' 'NR>1 && $NF=="OK-DRAT"' $O/manifest.tsv | wc -l); tot=$(wc -l < $O/items.tsv)
echo "summary $fam chunk $ch/$n: $ok OK (three checkers) + $od OK-DRAT (drat-trim only, RAT lemmas) of $tot items; not started $(grep -c NOT-STARTED $O/manifest.tsv); other $((tot - ok - od - $(grep -c NOT-STARTED $O/manifest.tsv))); kept $(du -sb $O/proofs 2>/dev/null | cut -f1 || echo 0) bytes"
