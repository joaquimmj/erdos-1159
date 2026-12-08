#!/bin/bash
# Builds the arXiv version of paper/paper.tex (short abstract, no working notes) and the upload archive.
# Run from the repository root: bash paper/arxiv/make_arxiv.sh
set -e
out=paper/arxiv/build; rm -rf "$out"; mkdir -p "$out"
{ echo '\def\ARXIV{}'; cat paper/paper.tex; } > "$out/main.tex"
( cd "$out" && pdflatex -interaction=nonstopmode main.tex >/dev/null && pdflatex -interaction=nonstopmode main.tex >/dev/null )
grep -q '^!' "$out/main.log" && { echo "LaTeX errors, see $out/main.log"; exit 1; }
grep -E 'undefined|Overfull' "$out/main.log" || true
tar -C "$out" -czf paper/arxiv/arxiv-upload.tar.gz main.tex
echo "OK: $out/main.pdf ($(pdfinfo "$out/main.pdf" | awk '/Pages/{print $2}') pages), paper/arxiv/arxiv-upload.tar.gz"
