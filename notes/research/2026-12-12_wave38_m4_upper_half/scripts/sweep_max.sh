#!/bin/sh
# group-invariant max (k,4)-arc sweep; run from scripts/
for p in 17 19 23 29 31 37 41 43 47 53 59 61; do
  for m in 3 4 5 6; do
    if [ $(( (p-1) % m )) -eq 0 ]; then
      nice -n 19 python3 orbit_arc.py $p $m 1 2 30 max > ../out/max_p${p}_m${m}.txt
      nice -n 19 python3 check.py $p ../out/max_p${p}_m${m}.txt >> ../out/max_p${p}_m${m}.txt
    fi
  done
done
for pm in 23:11 47:23 59:29 23:2 17:8; do p=${pm%:*}; m=${pm#*:}
  nice -n 19 python3 orbit_arc.py $p $m 1 2 30 max > ../out/max_p${p}_m${m}.txt
  nice -n 19 python3 check.py $p ../out/max_p${p}_m${m}.txt >> ../out/max_p${p}_m${m}.txt
done
