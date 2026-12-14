#!/bin/sh
# three-graph search at q = 47, 49, 53 on a fixed exponent subset (run from the memo directory)
for q in 49 47 53; do
  ks=$(python3 -c "q=$q; s=sorted(set(k for k in [2,3,4,5,6,7,8,9,10,12,14,(q-1)//2,(q+1)//2,q-2,q-3,q-4,q-8,42] if 2<=k<=q-2)); print(','.join(map(str,s)))")
  nice -19 scripts/threegraph tables/gf$q.bin $ks 7 > out/threegraph_q${q}_aff.txt
done
