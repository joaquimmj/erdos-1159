#!/bin/sh
# Generate cap-C blocking sets with NO imposed symmetry (plain weighted local search, src/ls.c).
# Run from this directory. Binary goes to build/ (local scratch (not committed)).
set -e
mkdir -p build data
gcc -O2 -o build/ls ../../../src/ls.c
run() { # q C secs seed
  nice -n 19 build/ls $1 $2 $3 $4 -o data/ls_q$1_C$2_s$4.txt > data/ls_q$1_C$2_s$4.log 2>&1 || true
}
for s in 1 2 3; do run 9 4 20 $s; done
for s in 1 2 3; do run 13 5 20 $s; done
for s in 1 2; do run 17 5 40 $s; done
for s in 1 2; do run 19 6 30 $s; done
for s in 1 2; do run 23 6 40 $s; done
for s in 1 2; do run 27 5 60 $s; done
for s in 1 2; do run 29 6 60 $s; done
for s in 1 2; do run 31 6 60 $s; done
# q = 27 at cap 6 (cap 5 not reached by plain local search in 60 s)
for s in 1 2; do run 27 6 60 $s; done
