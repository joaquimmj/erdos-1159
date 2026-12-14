#!/bin/sh
# orbit-level least violation grid, torus points + vertices only (run from scripts/); controls first
python3 orbit_violation.py 9 "1,3;1,2" "1,2" "4" 6
python3 orbit_violation.py 27 "1,3;1,4;1,5;1,8" "1" "4" 6
python3 orbit_violation.py 243 "1,3;1,5;1,8" "1" "4" 20
for p in 31 61 101 151; do
  python3 orbit_violation.py $p "1,3;1,4;1,5" "1,2,5" "4,6" 6
done
