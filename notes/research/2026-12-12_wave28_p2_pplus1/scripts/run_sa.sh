#!/bin/sh
# SA campaign (1 core, nice 19). B r = 'no load divisible by r' (r | p+1); C c = cap-c blocking set.
cd "$(dirname "$0")"
W=../witnesses
run(){ nice -n 19 ./sa_modr $1 $2 $3 $4 1 $W/p$1_$2$3.txt; }
run 7 B 4 20;  run 11 B 4 20; run 19 B 4 30; run 19 B 5 30; run 19 C 4 30
run 23 B 4 30; run 29 B 5 30; run 29 C 5 30
run 59 B 5 40; run 59 B 6 40; run 59 C 5 40; run 59 C 6 40
run 79 B 5 40; run 79 C 6 40
run 109 B 5 50; run 139 B 5 50; run 139 B 7 50; run 139 C 7 50
run 199 B 5 60; run 199 B 4 60; run 199 C 7 60
