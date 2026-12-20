#!/bin/bash
# Builds the arXiv upload archive of paper/pg13/main.tex (main file, its section files, no other change).
# Run from the repository root: bash paper/arxiv/make_arxiv.sh
set -e
src=paper/pg13; out=paper/arxiv/build; rm -rf "$out"; mkdir -p "$out"
cp "$src"/main.tex "$src"/sec_*.tex "$src"/app_*.tex "$out"/
( cd "$out" && for i in 1 2 3; do pdflatex -interaction=nonstopmode main.tex >/dev/null || true; done )
grep -q '^!' "$out/main.log" && { echo "LaTeX errors, see $out/main.log"; exit 1; }
grep -E 'undefined|Overfull|may have changed' "$out/main.log" || true
( cd "$out" && tar -czf ../arxiv-upload.tar.gz main.tex sec_*.tex app_*.tex )
echo "OK: $out/main.pdf ($(pdfinfo "$out/main.pdf" | awk '/Pages/{print $2}') pages), paper/arxiv/arxiv-upload.tar.gz"
