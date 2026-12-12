#!/bin/sh
# fixed-cap comparison: family seed truncated to cap K (deletion phase), then random capped fill;
# output: uncovered fraction. Baseline 'rand 0' = pure random capped fill (nibble-type process).
for p in 113 211 331 503 701 997; do
  r3=$(python3 -c "import math;print(round(math.log(6*$p,3)))")
  k=$(python3 -c "import math;print(int(math.isqrt($p)))")
  for spec in "rand 0" "tern $r3" "terntheta $r3" "mono $k 3" "dgraph 3" "polar 3" "polar 4"; do
    set -- $spec; fam=$1; shift
    python3 gen.py $fam $p 1 "$@" > pts.b2
    n=$(wc -l < pts.b2)
    for K in 6 8; do for s in 1 2 3; do
      { echo "$p $K $s $n"; cat pts.b2; } | FILL=1 ./repair | sed "s/^FILL/$fam:$(echo $@ | tr ' ' ',')/"
    done; done
  done
done
rm -f pts.b2
