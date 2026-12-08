#!/usr/bin/env python3
"""Tests of compute/allt4p (run from anywhere; about 2 min).
(1) For every open case, the first 8 columns of mkcasep.py are exactly the rows of compute/allt4/mkcase.py whose type is
    kept, in the same order; R is non-empty, inside the spectral t4 set, and equal to the plan (plan cases) or to the
    spectral set (other cases); dropped types are exactly those with an empty plan set.
(2) gen826allR.py without --t4set is byte-identical to compute/allt4/gen826all.py on sample items; with --t4set equal to
    the full spectral set it only adds clauses (the clause list of the plain CNF is a prefix, header aside).
(3) accept.py: a fabricated complete log of 11-34 is ACCEPTED; a wrong R, a missing item, a NOT VERIFIED line and a
    conflicting duplicate are each NOT ACCEPTED."""
import os, subprocess, sys, tempfile, random
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, '..', 'allt4'); G = os.path.join(D, '..', 'typeprune', 'gen826allR.py')
sys.path.insert(0, D); from mkcasep import plan, spectral_t4, types, rng
CASES = [(6, 25), (7, 25), (7, 26), (7, 27), (8, 27), (7, 28), (8, 28), (8, 29), (8, 30), (9, 30), (8, 31), (9, 31), (9, 32),
         (10, 32), (10, 33), (11, 34), (8, 26), (9, 29), (10, 31)]
run = lambda *a: subprocess.run([sys.executable, *a], capture_output=True, text=True, check=True).stdout
fails = 0
def check(c, msg):
    global fails
    if not c: fails += 1; print('FAIL', msg)
for k, s in CASES:
    full = [l.split('\t') for l in run(os.path.join(A, 'mkcase.py'), str(k), str(s)).split('\n') if l]
    pr = [l.split('\t') for l in run(os.path.join(D, 'mkcasep.py'), str(k), str(s)).split('\n') if l]
    P, src = plan(k, s); spec = set(spectral_t4(k, s))
    kept = {f'{a},{b},{c}' for (a, b, c), R in P.items() if R}
    check([r[1:8] for r in full if r[1] in kept] == [r[1:8] for r in pr], f'{k}-{s} rows')
    check([int(r[0]) for r in pr] == list(range(len(pr))), f'{k}-{s} idx')
    for r in pr:
        R = rng(r[8]); ty = tuple(map(int, r[1].split(',')))
        if not (R and R <= spec and R == set(P[ty]) and (src == 'plan' or R == spec)): check(False, f'{k}-{s} R {r}'); break
    print(f'{k}-{s}: {len(full)} -> {len(pr)} items ({src}); kept {sorted(kept)}', flush=True)
# (2)
random.seed(1)
for k, s in [(6, 25), (8, 31), (11, 34), (9, 30)]:
    pr = [l.split('\t') for l in run(os.path.join(D, 'mkcasep.py'), str(k), str(s)).split('\n') if l]
    for r in random.sample(pr, 2):
        i, ty, M, T, B2, B3, t, Z, R = r
        a = ['13', str(k), str(s), '--p0type', ty, '--l1', t, '--l2', Z, '--p0', M, '--pencil', f'{M};{T};{B2};{B3}']
        x = run(os.path.join(A, 'gen826all.py'), *a); y = run(G, *a)
        check(x == y, f'{k}-{s} byte-identical {i}')
        spec = ','.join(map(str, spectral_t4(k, s)))
        z = run(G, *a, '--t4set', spec)
        xc = [l for l in x.split('\n') if l and not l.startswith(('p ', 'c '))]; zc = [l for l in z.split('\n') if l and not l.startswith(('p ', 'c '))]
        check(zc[:len(xc)] == xc and len(zc) > len(xc), f'{k}-{s} t4set adds clauses only {i}')
print('gen checks done', flush=True)
# (3)
pr = [l.split('\t') for l in run(os.path.join(D, 'mkcasep.py'), '11', '34').split('\n') if l]
def log(rows):
    f = tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False)
    for r in rows: f.write('ITEM\t' + '\t'.join(r) + '\n')
    f.close(); return f.name
good = [r + ['s UNSATISFIABLE', 's VERIFIED', '1', '1', 'h%d' % int(r[0]), 'p'] for r in pr]
acc = lambda rows: subprocess.run([sys.executable, os.path.join(D, 'accept.py'), '11', '34', log(rows)], capture_output=True, text=True).returncode
check(acc(good) == 0, 'accept good')
b = [list(r) for r in good]; b[5][8] = '81-88'; check(acc(b) != 0, 'accept wrong R')
check(acc(good[1:]) != 0, 'accept missing')
b = [list(r) for r in good]; b[7][10] = 's NOT VERIFIED'; check(acc(b) != 0, 'accept not verified')
b = good + [good[3][:13] + ['hX', 'p']]; check(acc(b) != 0, 'accept duplicate')
print('ALL TESTS PASSED' if not fails else f'{fails} FAILURES')
sys.exit(1 if fails else 0)
