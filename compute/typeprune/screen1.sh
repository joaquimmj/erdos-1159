#!/bin/bash
# screening (not evidence): one line of screen_list.txt -> SCREEN FIRSTSURV=1 run of l2bbK.py
read k s U t4 <<< "$1"
tag=$(echo "$U" | tr ',;' '_-')
r=$(SCREEN=1 FIRSTSURV=1 KTYPES="$U" P=13 PROG=1000000 timeout ${TL:-3600} nice -n 19 python3 -u l2bbK.py $k $s $t4 out/s1_${k}_${s}_${tag}_$t4.json 3000000 2>&1 | tail -n 2 | tr '\n' ' ')
echo "SCR $k-$s U=$U t4=$t4: ${r:-TIMEOUT}"
