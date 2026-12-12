#!/bin/sh
# Main sweep: hard-cap local search, 60 s per (p,K), seed 1, noise 0.3, nice 19, one core. Run from scripts/.
OUT=../data
for p in 53 101 151 199 251 307 353 401; do for K in 5 6 7; do
  nice -n 19 ./hk $p $K 60 1 $OUT/set_p${p}_K${K}.txt 0.3 > $OUT/hk_p${p}_K${K}.log 2>&1
done; done
for p in 101 199 307 401; do nice -n 19 ./vf $p 6 30 1 1 > $OUT/vf_p${p}_K6.log 2>&1; done
nice -n 19 ./hk 151 6 300 2 $OUT/set_long_p151_K6.txt 0.3 > $OUT/hk_long_p151_K6.log 2>&1
