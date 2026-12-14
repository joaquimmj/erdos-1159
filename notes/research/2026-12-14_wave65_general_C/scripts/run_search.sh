#!/bin/sh
rm -f out/few_tangents_search.jsonl
for a in "7 1 10" "7 1 12" "7 1 13" "7 1 15" "7 1 17" "7 1 18" "7 1 19" "3 2 21" "3 2 22" "3 2 24" "11 1 20" "11 1 27" "11 1 29" "11 1 30" "2 3 20"; do python3 -B few_tangents_search.py $a 60000 1 1; done
for a in "7 1 21" "7 1 23" "7 1 25" "7 1 26" "3 2 30" "5 1 16" "5 1 18"; do python3 -B few_tangents_search.py $a 60000 1 2; done
python3 -B few_tangents_search.py 5 1 22 60000 1 3
python3 -B few_tangents_search.py 7 1 9 30000 1 0
python3 -B few_tangents_search.py 7 1 12 30000 1 0
