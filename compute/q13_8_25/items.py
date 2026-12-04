#!/usr/bin/env python3
"""Items of the experiment: for every case "k s" in cases.txt, every (t, M) of `gen2.py 13 --subsets k --X`
(R4 x R5, NOTE.md section 1) and every 3-subset Z of {1..12} (--l2 Z, ENCODING.md section 10).
usage: items.py <chunk> <chunks>  -> the items i with i % chunks == chunk, one 'k-s-t-M-Z' per line
       items.py all               -> every item"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen2 import canon_X, reps_t
D = os.path.dirname(os.path.abspath(__file__))
items = []
for line in open(os.path.join(D, 'cases.txt')):
    if not line.strip(): continue
    k, s = map(int, line.split())
    for t in reps_t(13):
        for M in canon_X(13, k):
            for Z in itertools.combinations(range(1, 13), 3):
                items.append(f"{k}-{s}-{t}-{'.'.join(map(str, M))}-{'.'.join(map(str, Z))}")
if sys.argv[1] == 'all': print('\n'.join(items))
else:
    c, n = int(sys.argv[1]), int(sys.argv[2])
    print('\n'.join(items[c::n]))
