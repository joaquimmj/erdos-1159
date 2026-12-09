#!/usr/bin/env python3
"""Tests for compute/c929_all (NOTE.md §3).
(1) gen826all.py and pencilreps826.py are byte copies of ../c826_all (the generator reviewed there).
(2) reps.txt is reproduced by `pencilreps826.py 7 3 1 0` (P0 of type (4,1,0,9): 9 four-secants, of which 2 are
    L1, L2 at slopes 0, 1; among the slopes 2..12: 7 of size 4, 3 tangents besides L0, 1 two-secant, 0 three-secants).
(3) Type of P0: for every (v1, v2, v3, v4) with v1+v2+v3+v4 = 14 and v2+2v3+3v4 = 28 and v4 = 9 the only solution is
    (4,1,0,9) (enumeration).
(4) Index map: run.sh, accept929all.py and rehash929all.py give the same (rep, t, Z) for every idx in 0..4619, and the
    map is a bijection onto reps x {2,3,4} x 3-subsets of {1..12}.
(5) The CNF of run.sh for a few items: header 'p cnf', and the clause list is a proper prefix of the CNF with
    --t4 T added, T in the case window [48, 61] (relaxation: dropping the t4 cardinality only enlarges the model set).
usage (repo root): python3 compute/c929_all/test929all.py"""
import sys, os, subprocess, itertools, filecmp, re
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
D = os.path.join(REPO, 'compute/c929_all')
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond); print(f'{name}: {bool(cond)}')

for f in ('gen826all.py', 'pencilreps826.py'):
    check(f'(1) {f} == ../c826_all/{f}', filecmp.cmp(os.path.join(D, f), os.path.join(REPO, 'compute/c826_all', f), shallow=False))

out = subprocess.run([sys.executable, os.path.join(D, 'pencilreps826.py'), '7', '3', '1', '0'], capture_output=True, text=True, check=True).stdout
check('(2) reps.txt == pencilreps826.py 7 3 1 0', out == open(os.path.join(D, 'reps.txt')).read())
orb = subprocess.run([sys.executable, os.path.join(D, 'pencilreps826.py'), '--orbits', '7', '3', '1', '0'], capture_output=True, text=True).stdout
check('(2) orbit check', 'orbit check ok' in orb and ' 7 reps ' in orb)

sols = [(a, b, c, d) for a in range(15) for b in range(15) for c in range(15) for d in (9,) if a + b + c + d == 14 and b + 2 * c + 3 * d == 28]
check('(3) unique P0 type (4,1,0,9)', sols == [(4, 1, 0, 9)])

reps = [l.split() for l in open(os.path.join(D, 'reps.txt'))]
Zs = list(itertools.combinations(range(1, 13), 3))
sys.path.insert(0, D)
import rehash929all
run_sh = open(os.path.join(D, 'run.sh')).read()
m = re.search(r'print\(r \+ 1, \(2,3,4\)\[j\], .*?\)\)"\)', run_sh)
check('(4) run.sh uses the index map g, z = divmod(i, 220); r, j = divmod(g, 3)', 'g, z = divmod(i, 220); r, j = divmod(g, 3)' in run_sh and m)
seen = set()
for i in range(7 * 3 * 220):
    g, z = divmod(i, 220); r, j = divmod(g, 3)
    a = (r + 1, (2, 3, 4)[j], ','.join(map(str, Zs[z])))
    seen.add(a)
    if rehash929all.params(i) != a: check(f'(4) rehash map at {i}', False); break
check('(4) bijection onto 7 x 3 x 220', len(seen) == 4620 and {x[0] for x in seen} == set(range(1, 8)))
acc = open(os.path.join(D, 'accept929all.py')).read()
check('(4) accept929all.py: N = 7*3*220 and same map', 'N, L1 = 7 * 3 * 220, (2, 3, 4)' in acc and 'g, z = divmod(i, 220); r, j = divmod(g, 3)' in acc)

def gen(i, extra):
    rep, t, Z = rehash929all.params(i); M, T, B2, B3 = reps[rep - 1]
    a = ['13', '9', '29', '--p0type', '4,1,0', '--l1', str(t), '--l2', Z, '--p0', M, '--pencil', f'{M};{T};{B2};{B3}'] + extra
    return subprocess.run([sys.executable, os.path.join(D, 'gen826all.py')] + a, capture_output=True, text=True, check=True).stdout.split('\n')
for i, T in ((0, 48), (2417, 55), (4000, 61), (4619, 50)):
    a, b = gen(i, []), gen(i, ['--t4', str(T)])
    ca, cb = [l for l in a[2:] if l], [l for l in b[2:] if l]
    check(f'(5) idx {i}: p cnf header and no-t4 clauses ({len(ca)}) a proper prefix of t4={T} ({len(cb)})',
          any(l.startswith('p cnf') for l in a[:2]) and cb[:len(ca)] == ca and len(cb) > len(ca))
print('ALL TESTS PASSED' if ok else 'TEST FAILED'); sys.exit(0 if ok else 1)
