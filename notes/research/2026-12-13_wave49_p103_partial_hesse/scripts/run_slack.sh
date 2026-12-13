#!/bin/bash
# core with cap K-1, free remainder with cap K. usage: run_slack.sh K group ls cp outdir primes...
K=$1; G=$2; LS=$3; CP=$4; OD=$5; shift 5
for p in "$@"; do KCORE=$((K-1)) nice -n 19 python3 hybrid.py $p $K $G $LS $CP 1 $OD/p${p}_K${K}_${G}_slack.txt; done
