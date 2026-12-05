#!/usr/bin/env python3
"""Check (run from the repo root with PYTHONPATH=src): for sample leaves, base CNF (gen2 without --lx) + units.py
lines has the same clause multiset (and variable count) as gen2.py --lx m:Zm."""
import subprocess, sys, os, itertools, random
D = os.path.dirname(os.path.abspath(__file__)); env = dict(os.environ, PYTHONPATH='src')
def cnf(args): 
    out = subprocess.run(['python3', f'{D}/gen2.py'] + args, capture_output=True, text=True, env=env).stdout.split('\n')
    hd = [l for l in out if l.startswith('p cnf')][0]
    return hd.split(), sorted(tuple(sorted(map(int, l.split()))) for l in out if l.strip() and l[0] not in 'cp')
random.seed(3)
for k, s, t, M, Z in [(10, 31, 3, '2,3,4,5,6,7,8,10', '1,4,9'), (10, 31, 4, '2,3,4,5,6,7,9,10', '6,7,11'), (10, 31, 2, '2,3,4,5,6,7,8,9', '5,6,11')]:
    for Zm in random.sample(list(itertools.combinations(range(1, 13), 3)), 3):
        base = ['13', str(k), str(s), '--drop', 'pt,t4', '--l1', str(t), '--p0', M, '--size2', '--l2', Z, '--elz']
        m = M.split(',')[0]
        h1, c1 = cnf(base + ['--lx', m + ':' + ','.join(map(str, Zm))])
        h0, c0 = cnf(base)
        u = subprocess.run(['python3', f'{D}/units.py', m] + list(map(str, Zm)), capture_output=True, text=True, env=env).stdout.split('\n')
        c2 = sorted(c0 + [tuple(sorted(map(int, l.split()))) for l in u if l.strip()])
        assert h1[2] == h0[2] and int(h1[3]) == int(h0[3]) + 13 and c1 == c2, (k, s, t, M, Z, Zm)
print("units.py: 9 leaves, clause multisets identical to gen2 --lx")
