#!/bin/sh
# census of genuinely non-K_r diagonal families H_{s,t} (s, t, t-s all non-units mod p-1), generic 1-D search
# followed by the vertex check; usage: sh run_census.sh "p1 p2 ..." s t C
for p in $1; do
  for k in $(seq 1 $4); do
    r=$(timeout 600 nice -n 19 ./hst1d_search $p $2 $3 $4 $k 2>/dev/null | nice -n 19 python3 hst_vcheck.py $p $2 $3 $4 | tail -1)
    echo "p=$p (s,t)=($2,$3) C=$4 k=$k: $r"
  done
done
