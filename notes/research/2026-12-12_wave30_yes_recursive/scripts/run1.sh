#!/bin/sh
# usage: run1.sh K seed family p genseed params...   -> one result line of repair
K=$1; S=$2; shift 2
F=$1; P=$2; G=$3; shift 3
python3 gen.py $F $P $G "$@" > pts.$$ || exit 1
n=$(wc -l < pts.$$)
{ echo "$P $K $S $n"; cat pts.$$; } | ./repair
rm -f pts.$$
