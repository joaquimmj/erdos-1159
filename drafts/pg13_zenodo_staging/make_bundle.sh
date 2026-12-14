#!/bin/bash
# Assemble the files of the Zenodo record for the paper c(PG(2,13)) = 5, deterministically, from the repository.
# Nothing is uploaded: the output is a local directory.
#
# usage (repository root):  bash compute/pg13_final/zenodo/make_bundle.sh [COMMIT]
#   COMMIT      commit whose tracked files go into the source and paper bundles (default: HEAD)
#   env OUT     output directory (default: compute/pg13_final/zenodo/staging/upload)
#   env SKIP_PROOFS=1   do not build the three proof bundles (they total about 7.5 GB)
#
# Output files (all names fixed):
#   pg13-paper.pdf                  paper/pg13/main.pdf at COMMIT
#   pg13-paper-src.tar.gz           paper/pg13 at COMMIT (git archive)
#   erdos-1159-src.tar.gz           every program, table, certificate and log the paper cites, at COMMIT (git archive)
#   pg13-hardening.tar.gz           compute/pg13_final/{c724_t38,c627_t40,proof_archive} (working tree, see below)
#   pg13-proofs-B825P.tar           stored DRAT proofs: the 30 covers of 8-25
#   pg13-proofs-T4.tar              stored DRAT proofs: the 7,259 items of T4 (second derivation, not used)
#   pg13-proofs-SAMPLE.tar          stored LRAT proofs: stratified sample, 47 items
#   pg13-proof-c627t40-F0c0.lrat.gz LRAT proof of one cube of 6-27 with t4 = 40 (copied, see README_ARCHIVE.md)
#   README_ARCHIVE.md, make_bundle.sh, manifest.py, MANIFEST.tsv, CITED_PATHS.tsv, SHA256SUMS
#
# Determinism: git archive output depends only on COMMIT; the working-tree bundles are written by GNU tar with sorted
# names, fixed owner, fixed mtime (the commit time of COMMIT) and no atime/ctime; gzip runs with -n.  Byte-identical
# output therefore needs the same file contents and the same gzip and tar versions (recorded in BUILD.txt);
# MANIFEST.tsv (per-file sha256 inside every bundle) does not depend on tar or gzip.
set -euo pipefail
[ -d .git ] && [ -f paper/pg13/main.tex ] || { echo "run from the repository root" >&2; exit 2; }
Z=compute/pg13_final/zenodo
H=compute/pg13_final
COMMIT=$(git rev-parse --verify "${1:-HEAD}^{commit}")
OUT=${OUT:-$Z/staging/upload}
EPOCH=$(git show -s --format=%ct "$COMMIT")
mkdir -p "$OUT"
export LC_ALL=C TZ=UTC

dtar() {  # deterministic tar of paths relative to directory $1, remaining args: paths
  local dir=$1; shift
  tar --sort=name --format=posix \
      --pax-option='exthdr.name=%d/PaxHeaders/%f,delete=atime,delete=ctime' \
      --mtime="@$EPOCH" --owner=0 --group=0 --numeric-owner --mode='u+rw,go+r,go-w' \
      --exclude='review.md' --exclude='work' --exclude='store' --exclude='__pycache__' --exclude='*.pyc' \
      -C "$dir" -cf - "$@"
}

# 1. paper (tracked files only: no build files, no internal notes; the paper directory's .gitignore excludes them)
git show "$COMMIT:paper/pg13/main.pdf" > "$OUT/pg13-paper.pdf"
git archive --format=tar --prefix=pg13-paper/ "$COMMIT" -- paper/pg13 | gzip -n -9 > "$OUT/pg13-paper-src.tar.gz"

# 2. sources, tables, certificates and logs cited by the paper (research notes are left out except the three the
#    paper cites; compute/pg13_final is excluded here and shipped as pg13-hardening.tar.gz)
git archive --format=tar --prefix=erdos-1159/ "$COMMIT" -- \
    README.md ENCODING.md PRIOR_ART.md .github compute src results paper/pg13 \
    notes/research/BARRIERS_INDEX.md \
    notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt \
    notes/research/2026-12-12_wave26_crossdomain/scripts/w26_checks.py \
    ':(exclude)compute/pg13_final' | gzip -n -9 > "$OUT/erdos-1159-src.tar.gz"

# 3. hardening material (not tracked by git at the time of writing; review notes, raw logs and stores excluded)
dtar "$H" c724_t38 c627_t40 proof_archive | gzip -n -9 > "$OUT/pg13-hardening.tar.gz"

# 4. stored proofs (already zstd-compressed; plain tar)
if [ "${SKIP_PROOFS:-0}" != 1 ]; then
  for c in B825P_0of1:B825P T4_0of1:T4 SAMPLE:SAMPLE; do
    dtar "$H/proof_archive/store" "${c%%:*}" > "$OUT/pg13-proofs-${c##*:}.tar"
  done
  F0=$Z/staging/proofs_extra/c627_t40_F0_c0.lrat.gz
  if [ -f "$F0" ]; then
    ln -f "$F0" "$OUT/pg13-proof-c627t40-F0c0.lrat.gz" 2>/dev/null || cp "$F0" "$OUT/pg13-proof-c627t40-F0c0.lrat.gz"
  else
    echo "WARNING $F0 missing: regenerate with run640.sh (see README_ARCHIVE.md, section 3.4)" >&2
  fi
fi

# 5. documentation, manifests, checksums
cp "$Z/README_ARCHIVE.md" "$Z/make_bundle.sh" "$Z/manifest.py" "$OUT/"
{ echo "commit $COMMIT"; echo "epoch $EPOCH"; tar --version | head -1; gzip --version | head -1; } > "$OUT/BUILD.txt"
python3 -I "$Z/manifest.py" "$OUT"
echo "BUNDLE-DONE $OUT commit $COMMIT"
