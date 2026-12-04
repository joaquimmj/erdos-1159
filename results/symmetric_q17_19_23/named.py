#!/usr/bin/env python3
"""Named small subgroups of the monomial group of PGL(3,q) -> gsat. usage: named.py q timeout outdir"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gsat
q, T, od = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
m = q - 1
def D(a, b, c): return ((a % q, 0, 0), (0, b % q, 0), (0, 0, c % q))
P3 = ((0, 0, 1), (1, 0, 0), (0, 1, 0)); P2 = ((0, 1, 0), (1, 0, 0), (0, 0, 1))
groups = {'V4': [D(-1, 1, 1), D(1, -1, 1)], 'S3perm': [P3, P2], 'C3perm': [P3], 'D4': [D(-1, 1, 1), P2],
          'A4': [D(-1, -1, 1), D(-1, 1, -1), P3], 'S4': [D(-1, 1, 1), P3, P2], 'S3xC2': [P3, P2, D(1, 1, -1)],
          'V4xS3?': [D(-1, 1, 1), D(1, -1, 1), P3, P2]}
w = next(x for x in range(2, q) if all(pow(x, (q - 1) // r, q) != 1 for r in range(2, q) if (q - 1) % r == 0 and all(r % s for s in range(2, r))))
if (q - 1) % 4 == 0:
    i = pow(w, (q - 1) // 4, q); groups['C4diag'] = [D(i, 1, 1)]; groups['C4xC4diag'] = [D(i, 1, 1), D(1, i, 1)]; groups['C4wrS3'] = [D(i, 1, 1), P3, P2]
if (q - 1) % 3 == 0:
    o = pow(w, (q - 1) // 3, q); groups['C3xC3'] = [D(o, 1, 1), D(1, o, 1)]; groups['Hessian9'] = [D(1, o, o * o), P3]; groups['C3wrS3'] = [D(o, 1, 1), P3, P2]
for name, g in groups.items():
    r = gsat.solve(q, 4, g, T, tag=f'named_q{q}_{name}', outdir=od); r['name'] = name
    print(json.dumps(r), flush=True)
