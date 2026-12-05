#!/usr/bin/env python3
"""Compare h5.c and h5py.py: the sets of (T, scalar-canonical root sets) with a tomography solution must coincide,
with the same number of solutions, and the solution sets must agree up to the scalar map.
usage: compare.py h5_out.txt py_out.txt [py_out2 ...]"""
import sys, ast
p = 13
def canon(R):
    return min((tuple(tuple(sorted(al * x % p for x in r)) for r in R), al) for al in range(1, p))
C = {}
for ln in open(sys.argv[1]):
    if ln.startswith('SOL'):
        f = ln.split(); T = tuple(map(int, f[1][2:].split(','))); R = [tuple(map(int, r.split(','))) for r in f[2][2:].split('/')]
        cR, al = canon(R)
        A = frozenset(((al * int(x.split(',')[0])) % p, (al * int(x.split(',')[1])) % p) for x in f[3].split(';') if x)
        C.setdefault((T, cR), set()).add(A)
Py = {}
for fn in sys.argv[2:]:
    cur = None
    for ln in open(fn):
        if ln.startswith('SATI'):
            body = ln[5:].rsplit(' ', 1)[0]; T, R = body.split(' ((')[0], '((' + body.split(' ((')[1]
            cur = (tuple(ast.literal_eval(T)), tuple(tuple(r) for r in ast.literal_eval(R)))
            assert canon(cur[1])[0] == cur[1]
        elif ln.startswith('SOL'):
            A = frozenset(tuple(map(int, x.split(','))) for x in ln.split()[-1].split(';') if x)
            Py.setdefault(cur, set()).add(A)
Ts = {k[0] for k in Py} | {T for T in set(k[0] for k in C)}
cov = set()
for fn in sys.argv[2:]:
    for ln in open(fn):
        if ln.startswith('CAND'): cov.add(tuple(ast.literal_eval(ln[5:].split(']')[0] + ']')))
Csub = {k: v for k, v in C.items() if k[0] in cov}
print(f'T-sets covered by the python run(s): {len(cov)}; instances with solutions: C {len(Csub)}, python {len(Py)}')
assert set(Csub) == set(Py), (set(Csub) ^ set(Py))
for k in Py: assert Csub[k] == Py[k], k
print('agree: same instances, same solution sets (up to the scalar normalisation)')
