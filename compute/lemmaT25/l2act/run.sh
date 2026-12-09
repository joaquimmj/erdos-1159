#!/bin/bash
# Level 2 with TMAX = 2 (T3, compute/lemmaT25/RESULTS.md) on GitHub Actions (compute.yml, tools=no): one item per job.
# usage (repo root): bash compute/lemmaT25/l2act/run.sh <chunk> <chunks>   -> line chunk+1 of items.txt
# Output: the ITEM line of itemg.py (generator l2bbTg.py + exact verifier verify_l2bbTg.py, lemma-free, TMAX = 2).
chunk=$1; D=compute/lemmaT25; mkdir -p out
python3 -m venv ${VENV:-/tmp/venv} >/dev/null && ${VENV:-/tmp/venv}/bin/pip -q install --only-binary :all: numpy scipy highspy || { echo "pip failed"; exit 1; }
export PY=${VENV:-/tmp/venv}/bin/python
it=$(sed -n "$((chunk+1))p" $D/l2act/items.txt); [ -n "$it" ] || { echo "no item for chunk $chunk"; exit 0; }
echo "repo $(git rev-parse HEAD 2>/dev/null) itemg $(sha256sum $D/itemg.py | cut -c1-16) l2bbTg $(sha256sum $D/l2bbTg.py | cut -c1-16) verify $(sha256sum $D/verify_l2bbTg.py | cut -c1-16) python $($PY -c 'import sys,numpy,scipy;print(sys.version.split()[0],numpy.__version__,scipy.__version__)')"
TMAX=2 GL=${GL:-10000} VL=${VL:-11000} MAXX=${MAXX:-3000000} $PY $D/itemg.py $it
echo "done chunk $chunk item $it"
