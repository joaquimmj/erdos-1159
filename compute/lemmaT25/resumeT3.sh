#!/bin/bash
# resume T3: collect finished items from all out/t3*_*.txt parts, run the rest (NCH chunks) into out/t3r_<timestamp>_*.txt
D=$(cd "$(dirname "$0")" && pwd); cd $D
mkdir -p out/t3parts; for f in out/t3r_*of*.txt; do [ -f "$f" ] && mv "$f" out/t3parts/$(date +%s)_$(basename $f); done
cat out/t3parts/* | awk '$1=="ITEM" && NF==10 && $8=="VERIFIED"' > out/done_t3.txt
echo "done: $(wc -l < out/done_t3.txt)"
TAG=_$(date +%s) SKIP=$D/out/done_t3.txt NCH=${NCH:-3} ./runT3r.sh
