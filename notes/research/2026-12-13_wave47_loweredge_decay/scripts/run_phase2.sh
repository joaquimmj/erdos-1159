#!/bin/sh
# phase 2 of the scan (see memo): mid-size groups with 60 < #orbits <= 140, then long probes for S4 and A5.
export MAXORB=140
for job in "61 hesse_sub,singer:13:1,torus:3,toruscyc:4,toruscyc:5" "67 singer:21:1,torus:3" "71 toruscyc:5" \
           "73 torus:3,torus:4,toruscyc:4,toruscyc:6" "79 singer:21:1,toruscyc:6" "83 singer:19:1" "89 torus:4" \
           "97 hesse,torus:4,torus:6,toruscyc:6,toruscyc:8" "101 torus:4,torus:5"; do
  set -- $job; ONLY=$2 nice -n 19 python3 scan.py 60 6 12 $1
done
for p in 47 53 59 61 67 73; do ONLY=octa nice -n 19 python3 scan.py 60 45 45 $p; done
for p in 79 89 101; do ONLY=icosa nice -n 19 python3 scan.py 60 45 45 $p; done
