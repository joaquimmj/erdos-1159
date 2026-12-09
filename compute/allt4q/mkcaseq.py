#!/usr/bin/env python3
"""Item list of the all-t4 split, kept P0 types, with the frame-class lex-leader (compute/allt4q/NOTE.md).
Rows: the rows of compute/allt4/mkcase.py k s whose P0 type has a non-empty t4 set in compute/allt4p/mkcasep.plan (the
t4 plan of compute/typeprune for plan cases, else every type), in the same order, re-indexed. No t4 column: the CNF of an
item is `compute/harditems/genh.py <allt4 item args> --clsvec --drop pt` (no t4 constraint).
usage: python3 compute/allt4q/mkcaseq.py k s   lines: idx<TAB>v1,v2,v3<TAB>M<TAB>T<TAB>B2<TAB>B3<TAB>t<TAB>Z"""
import itertools, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, '..', 'allt4')
sys.path.insert(0, os.path.join(D, '..', 'allt4p')); from mkcasep import plan, types
k, s = int(sys.argv[1]), int(sys.argv[2])
P, _ = plan(k, s)
Zs = list(itertools.combinations(range(1, 13), 3)); idx = 0
for (v1, v2, v3) in types(k, s):
    if not P[(v1, v2, v3)]: continue
    reps = subprocess.run([sys.executable, os.path.join(A, 'pencilreps826.py'), str(k - 2), str(v1 - 1), str(v2), str(v3)],
                          capture_output=True, text=True, check=True).stdout.split('\n')
    for r in (r.split() for r in reps if r.strip()):
        for t in (2, 3, 4):
            for Z in Zs:
                print(idx, f'{v1},{v2},{v3}', *r, t, ','.join(map(str, Z)), sep='\t'); idx += 1
