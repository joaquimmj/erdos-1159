#!/bin/bash
# Acceptance check of case 6-27, t4 = 39 (ENCODING.md 17.6, 18): rebuild the 3,346 cube CNFs exactly as
# compute/e627t39/cube39.py writes them and compare their sha256 with results/q13_627/6-27-t39.tsv (check627.py).
# Dispatch: compute.yml with name = chk627, tools = no. usage (from repo root): bash compute/chk627/run.sh <chunk> <chunks>
# Each job runs WORKERS (default 4) processes, stream w checks cubes n = (WORKERS*chunk + w) mod (WORKERS*chunks);
# ~0.6 GB RSS each. Accept iff every SUMMARY line says mismatch=0 table=OK sources=OK and the checked counts sum to 3346.
chunk=$1; chunks=$2; W=${WORKERS:-4}
mkdir -p out
for w in $(seq 0 $((W-1))); do
  python3 compute/e627t39/check627.py $((W*chunk+w)) $((W*chunks)) > out/chk_$w.txt 2>&1 &
done
wait
cat out/chk_*.txt
echo "DONE chk627 chunk $chunk of $chunks (workers $W): $(cat out/chk_*.txt | grep -c '^CHECK .* OK ') OK," \
     "$(cat out/chk_*.txt | grep -c '^CHECK .* MISMATCH') MISMATCH, $(grep -c '^SUMMARY .* mismatch=0 .*table=OK sources=OK' out/chk_*.txt | awk -F: '{s+=$2} END {print s}')/$W clean summaries"
