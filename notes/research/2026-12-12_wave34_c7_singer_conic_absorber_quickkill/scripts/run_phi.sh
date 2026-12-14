#!/bin/sh
# all phi-maximisation runs of this memo (one core, nice 19); output: ../data/phi_runs.jsonl
O=../data/phi_runs.jsonl
nice -n 19 python3 phi_search.py 829 1087 13 1000000 30 1 one_orbit_829 >> $O
nice -n 19 python3 phi_search.py 823 903 22 300000 30 2 one_orbit_823 >> $O
nice -n 19 python3 phi_search.py 1543 1651 1 300000 20 3 one_orbit_1543 >> $O
nice -n 19 python3 phi_search.py 829 1087 13,64 300000 20 4 two_orbits_829 >> $O
nice -n 19 python3 phi_search.py 811 3007 57,171,207 30000 10 5 real_811_K8_z3 >> $O
nice -n 19 python3 phi_search.py 809 2653 9,44,64,76,79,119,121,166,185,215 10000 5 6 real_809_K7_z10 >> $O
