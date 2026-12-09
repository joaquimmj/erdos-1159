#!/usr/bin/env python3
"""Tests of compute/allt4q (about 2 min).
(1) For every open case and 8-26, 9-29, 10-31: mkcaseq.py rows = the first 8 columns of ../allt4p/mkcasep.py (same kept
    types, order, idx) and = the rows of ../allt4/mkcase.py with a kept type.
(2) genh.py without options = ../allt4/gen826all.py except its comment line; with --clsvec --drop pt its clause list (header aside)
    is a subsequence of the base clauses followed by appended clauses (test_genh.py checks the dropped block exactly).
(3) accept.py: fabricated complete logs of 11-34 (no plan) and 10-33 (plan: check_ranges PLAN VERIFIED) are ACCEPTED;
    a wrong t, a missing item, a NOT VERIFIED line and a conflicting duplicate are NOT ACCEPTED."""
import os, random, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, '..', 'allt4'); H = os.path.join(D, '..', 'harditems', 'genh.py')
CASES = [(6, 25), (7, 25), (7, 26), (7, 27), (8, 27), (7, 28), (8, 28), (8, 29), (8, 30), (9, 30), (8, 31), (9, 31), (9, 32),
         (10, 32), (10, 33), (11, 34), (8, 26), (9, 29), (10, 31)]
run = lambda *a: subprocess.run([sys.executable, *a], capture_output=True, text=True, check=True).stdout
fails = 0
def check(c, msg):
    global fails
    if not c: fails += 1; print('FAIL', msg)
for k, s in CASES:
    q = [l.split('\t') for l in run(os.path.join(D, 'mkcaseq.py'), str(k), str(s)).split('\n') if l]
    p = [l.split('\t')[:8] for l in run(os.path.join(D, '..', 'allt4p', 'mkcasep.py'), str(k), str(s)).split('\n') if l]
    full = [l.split('\t') for l in run(os.path.join(A, 'mkcase.py'), str(k), str(s)).split('\n') if l]
    kept = {r[1] for r in q}
    check(q == p, f'{k}-{s} = mkcasep'); check([r[1:] for r in full if r[1] in kept] == [r[1:] for r in q], f'{k}-{s} rows')
    print(f'{k}-{s}: {len(q)} items, types {sorted(kept)}', flush=True)
random.seed(3)
for k, s in [(6, 25), (7, 26), (8, 29), (11, 34)]:
    q = [l.split('\t') for l in run(os.path.join(D, 'mkcaseq.py'), str(k), str(s)).split('\n') if l]
    for r in random.sample(q, 2):
        i, ty, M, T, B2, B3, t, Z = r
        a = ['13', str(k), str(s), '--p0type', ty, '--l1', t, '--l2', Z, '--p0', M, '--pencil', f'{M};{T};{B2};{B3}']
        x = run(os.path.join(A, 'gen826all.py'), *a); nc = lambda u: [l for l in u.split('\n') if not l.startswith('c ')]
        check(nc(x) == nc(run(H, *a)), f'{k}-{s} identity {i}')
        y = run(H, *a, '--clsvec', '--drop', 'pt')
        xc = [l for l in x.split('\n') if l and l[0] not in 'pc']; yc = [l for l in y.split('\n') if l and l[0] not in 'pc']
        it = iter(xc); j = 0
        for c in yc:   # greedy: longest prefix of yc that is a subsequence of xc
            for d in it:
                if d == c: j += 1; break
            else: break
        check(j > 0, f'{k}-{s} structure {i}')   # exact block check: ../harditems/test_genh.py
print('gen checks done', flush=True)
def log(rows):
    f = tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False)
    for r in rows: f.write('ITEM\t' + '\t'.join(r) + '\n')
    f.close(); return f.name
for k, s in [(11, 34), (10, 33)]:
    q = [l.split('\t') for l in run(os.path.join(D, 'mkcaseq.py'), str(k), str(s)).split('\n') if l]
    good = [r + ['s UNSATISFIABLE', 's VERIFIED', '1', '1', 'h%d' % int(r[0]), 'p'] for r in q]
    acc = lambda rows: subprocess.run([sys.executable, os.path.join(D, 'accept.py'), str(k), str(s), log(rows)], capture_output=True, text=True)
    g = acc(good); check(g.returncode == 0, f'{k}-{s} accept good'); print(g.stdout.strip().splitlines()[0])
    b = [list(r) for r in good]; b[5][6] = '9'; check(acc(b).returncode != 0, 'wrong t')
    check(acc(good[1:]).returncode != 0, 'missing')
    b = [list(r) for r in good]; b[7][9] = 's NOT VERIFIED'; check(acc(b).returncode != 0, 'not verified')
    check(acc(good + [good[3][:12] + ['hX', 'p']]).returncode != 0, 'duplicate')
print('ALL TESTS PASSED' if not fails else f'{fails} FAILURES'); sys.exit(1 if fails else 0)
