#!/bin/bash
# compute/l2box2526: open s = 25, 26 items (items.py), each = level-1 enumeration with the root bound T4BOX (README.md) +
# level-2 LP certificates (l2bbC4.py, env TMAX, default 3) + exact verification (verify_l2bbC4.py). usage (repo root):
#   bash compute/l2box2526/run.sh <chunk> <chunks>   env: PAR (4), GL (gen s, 5000), VL (verify s, 17200), BUDGET (15500)
set -o pipefail
D=$(dirname "$0"); chunk=$1; chunks=$2   # = compute/l2box2526 when run as in the usage line
mkdir -p out
python3 -m venv ${VENV:-/tmp/venv} >/dev/null && ${VENV:-/tmp/venv}/bin/pip -q install --only-binary :all: numpy scipy highspy || { echo "pip failed"; exit 1; }
export PY=${VENV:-/tmp/venv}/bin/python PAR=${PAR:-4} GL=${GL:-5000} VL=${VL:-17200} BUDGET=${BUDGET:-15500} D
$PY $D/items.py $chunk $chunks > out/items_$chunk.txt
if [ -f $D/todo.txt ]; then grep -Fxf $D/todo.txt out/items_$chunk.txt > out/items_$chunk.tmp || true; mv out/items_$chunk.tmp out/items_$chunk.txt; fi
echo "chunk $chunk/$chunks: $(wc -l < out/items_$chunk.txt) items, PAR=$PAR, $($PY -c 'import sys,numpy,scipy,highspy;print(sys.version.split()[0],numpy.__version__,scipy.__version__)')"
start=$(date +%s); export start
xargs -P $PAR -I{} bash -c 'if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then echo "ITEM {} NOT-STARTED (budget)"; else $PY $D/item.py {} > out/r_{}.txt 2>&1; cat out/r_{}.txt; fi' < out/items_$chunk.txt | tee out/result_$chunk.txt || true
echo "summary chunk $chunk: $(grep -c '^ITEM .* IMPOSSIBLE-VERIFIED' out/result_$chunk.txt) impossible-verified, $(grep -c '^ITEM .* SURVIVORS' out/result_$chunk.txt) with survivors, $(grep -c '^ITEM .* \(TIMEOUT\|MAXX\|ERROR\|NOT-STARTED\|KILLED-UNVERIFIED\)' out/result_$chunk.txt) other"
