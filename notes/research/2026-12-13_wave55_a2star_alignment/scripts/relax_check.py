"""Check the relax_sa outputs: on the line at infinity (V = (0,1,0)), list the clean directions, their v4 and
defect degrees, the largest equal-degree class, the exact cofactor-free aligned maximum and its A2* bound."""
import os, sys, glob, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import a2core as A

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'relax')
for f in sorted(glob.glob(os.path.join(OUT, 'relax_p*.txt'))):
    q = int(os.path.basename(f).split('_')[1][1:])
    F = A.Field(q); S = A.read_coords(f, F)
    Lv = np.array([0, 0, 1])
    D = A.pencils(F, S, Lv, 4)
    cl = np.nonzero(D['clean'])[0]
    v4 = [int((D['cnt'][i] == 4).sum()) for i in cl]
    r = A.analyse_line(F, S, Lv, 4, rng=random.Random(5))
    b = r['best'] or {}
    print(os.path.basename(f), 's', len(S), 'e', D['e'], 'clean', len(cl), 'v4 values', sorted(v4),
          '| max class', r['Nd_max'], 'aligned', b.get('size'), 'd0', b.get('d0'), 'B', b.get('B'), 'null', r['null'])
