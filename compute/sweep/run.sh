#!/bin/bash
# W4 upper sweep: group-invariant SAT search for cap-K blocking sets of PG(2,p), one prime per chunk.
# usage (from repo root): bash compute/sweep/run.sh <chunk> <chunks>   (chunk i -> line i of params.txt; chunks ignored)
# needs tools=yes (kissat from $TOOLS). Evidence: a SAT witness counts only if src/verify.py prints OK AND
# compute/sweep/verify_pairs.py prints OK. Witness coordinates are printed on the WITNESS line (logs are what is collected).
chunk=$1; D=compute/sweep
python3 -c "import numpy" 2>/dev/null || python3 -m pip install --quiet numpy
export KISSAT=$TOOLS/kissat
mkdir -p out
line=$(sed -n "$((chunk+1))p" $D/params.txt)
[ -z "$line" ] && { echo "no params for chunk $chunk"; exit 0; }
set -- $line   # p Klist budget_seconds
echo "PARAMS chunk=$chunk p=$1 Ks=$2 budget=$3"
python3 $D/sweep.py $1 $2 $3 out/p$1 || true
for f in out/p$1/*.txt; do
  [ -f "$f" ] || continue
  K=$(basename $f | sed 's/.*_K\([0-9]*\)_.*/\1/')
  echo "VERIFY $f"
  python3 src/verify.py $f $1 $K | tail -2 | tr '\n' ' '; echo
  python3 $D/verify_pairs.py $f $1 $K || true
  echo "SHA $(sha256sum $f)"
done
