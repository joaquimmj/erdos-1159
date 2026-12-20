#!/bin/bash
# Builds the arXiv upload archive of the short version paper/pg13_short/main.tex, with the extended version
# paper/pg13/main.pdf as an ancillary file (anc/pg13_extended.pdf).
# Run from the repository root: bash paper/arxiv/make_arxiv.sh
set -e
src=paper/pg13_short; out=paper/arxiv/build; rm -rf "$out"; mkdir -p "$out/anc"
cp "$src"/main.tex "$src"/sec_*.tex "$out"/
cp paper/pg13/main.pdf "$out"/anc/pg13_extended.pdf
( cd "$out" && for i in 1 2 3; do pdflatex -interaction=nonstopmode main.tex >/dev/null || true; done )
grep -q '^!' "$out/main.log" && { echo "LaTeX errors, see $out/main.log"; exit 1; }
grep -E 'undefined|Overfull|may have changed' "$out/main.log" || true
( cd "$out" && tar -czf ../arxiv-upload.tar.gz main.tex sec_*.tex anc )
echo "OK: $out/main.pdf ($(pdfinfo "$out/main.pdf" | awk '/Pages/{print $2}') pages), paper/arxiv/arxiv-upload.tar.gz"
