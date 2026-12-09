#!/usr/bin/env python3
"""Make the item list of the all-t4 pencil split for case (k, s) of q = 13 (ENCODING.md §20, generalised to several P0 types).
P0 in S with v4(P0) = k; type (v1, v2, v3, k) with v1 + v2 + v3 + k = 14, v2 + 2 v3 = s - 1 - 3k, v1 >= 1 (minimality: a tangent at P0).
Per type: lex-min pencils `pencilreps826.py (k-2) (v1-1) v2 v3` (slopes 2..12 of the pencil at P0: 4-secants M, tangents T,
2-secants B2, 3-secants B3); t in {2,3,4} (R4, §12.4); Z = the three S-points of L2 = {y = x} besides P0 (§9), 220 sets.
usage: python3 compute/allt4/mkcase.py k s > items.txt   lines: idx<TAB>v1,v2,v3<TAB>M<TAB>T<TAB>B2<TAB>B3<TAB>t<TAB>Z"""
import itertools, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
k, s = int(sys.argv[1]), int(sys.argv[2])
Zs = list(itertools.combinations(range(1, 13), 3))
idx = 0
for v3 in range(15):
    for v2 in range(15):
        v1 = 14 - k - v2 - v3
        if v2 + 2 * v3 != s - 1 - 3 * k or v1 < 1: continue
        reps = subprocess.run([sys.executable, os.path.join(D, 'pencilreps826.py'), str(k - 2), str(v1 - 1), str(v2), str(v3)],
                              capture_output=True, text=True, check=True).stdout.split('\n')
        for r in (r.split() for r in reps if r.strip()):
            for t in (2, 3, 4):
                for Z in Zs:
                    print(idx, f'{v1},{v2},{v3}', *r, t, ','.join(map(str, Z)), sep='\t'); idx += 1
