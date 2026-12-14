#!/bin/bash
# usage: run_sweep.sh K group ls_secs cp_secs outdir   (one core, nice 19)
K=$1; G=$2; LS=$3; CP=$4; OD=$5
for p in 61 67 73 79 97 103 109 127 139 151 157 163 181 193 199 211; do
  nice -n 19 python3 hybrid.py $p $K $G $LS $CP 1 $OD/p${p}_K${K}_${G}.txt
done
