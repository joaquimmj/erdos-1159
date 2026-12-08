#!/usr/bin/env python3
"""Tests for compute/allt4.
(1) gen826all.py, pencilreps826.py are byte copies of ../c826_all.
(2) mkcase.py 8 26 and 9 29 give exactly the item lists of ../c826_all and ../c929_all (same order, type (5,1,0) / (4,1,0)),
    and the CNF of run_case.sh for sample items has the sha256 recorded in results/q13_826_all/items_done.txt (8-26).
(3) For each open case, item count = 660 x (number of pencil reps over all types), types satisfy the two point equations,
    and the CNF of a sample item is a proper clause prefix of the same CNF with --t4 T (relaxation of every t4 sub-case).
usage (repo root): python3 compute/allt4/test_allt4.py"""
import filecmp, hashlib, itertools, os, subprocess, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); A = os.path.join(R, 'compute/allt4')
ok = True
def check(n, c):
    global ok; ok &= bool(c); print(f'{n}: {bool(c)}', flush=True)
for f in ('gen826all.py', 'pencilreps826.py'):
    check(f'(1) {f} byte copy', filecmp.cmp(os.path.join(A, f), os.path.join(R, 'compute/c826_all', f), shallow=False))
def items(k, s):
    return [l.split('\t') for l in subprocess.run([sys.executable, os.path.join(A, 'mkcase.py'), str(k), str(s)], capture_output=True, text=True, check=True).stdout.split('\n') if l]
Zs = list(itertools.combinations(range(1, 13), 3))
for k, s, ty, d in ((8, 26, '5,1,0', 'c826_all'), (9, 29, '4,1,0', 'c929_all')):
    it = items(k, s); reps = [l.split() for l in open(os.path.join(R, 'compute', d, 'reps.txt')) if l.strip()]
    good = len(it) == len(reps) * 660
    for e in it:
        i = int(e[0]); g, z = divmod(i, 220); r, j = divmod(g, 3)
        good &= e[1:] == [ty] + reps[r] + [str((2, 3, 4)[j]), ','.join(map(str, Zs[z]))]
    check(f'(2) mkcase {k} {s} == compute/{d} item map ({len(it)} items)', good)
def cnf(k, s, e, extra=()):
    i, ty, M, T, B2, B3, t, Z = e
    return subprocess.run([sys.executable, os.path.join(A, 'gen826all.py'), '13', str(k), str(s), '--p0type', ty, '--l1', t, '--l2', Z,
                           '--p0', M, '--pencil', f'{M};{T};{B2};{B3}', *extra], capture_output=True, check=True).stdout
done = {l.split('\t')[1]: l.split('\t')[9] for l in open(os.path.join(R, 'results/q13_826_all/items_done.txt'))}
it = items(8, 26)
check('(2) 8-26 CNF sha of run_case.sh == evidence, items 0, 3333, 6599',
      all(hashlib.sha256(cnf(8, 26, it[i])).hexdigest()[:16] == done[str(i)] for i in (0, 3333, 6599)))
OPEN = [(6,25),(7,25),(7,26),(7,27),(8,27),(7,28),(8,28),(8,29),(8,30),(9,30),(8,31),(9,31),(9,32),(10,32),(10,33),(11,34)]
WIN = {}
for l in subprocess.run([sys.executable, os.path.join(R, 'src/gen_cube.py'), '13', '--list'], capture_output=True, text=True).stdout.split('\n'):
    if l.startswith('k='):
        a = l.replace('k=', '').replace('s=', '').replace('t4 in [', '').replace(']', '').replace(',', ' ').split()
        WIN[(int(a[0]), int(a[1]))] = (int(a[2]), int(a[3]))
for k, s in OPEN:
    it = items(k, s)
    tys = sorted({e[1] for e in it})
    eq = all(sum(map(int, t.split(','))) + k == 14 and int(t.split(',')[1]) + 2 * int(t.split(',')[2]) == s - 1 - 3 * k for t in tys)
    e = it[len(it) // 2]; T = WIN[(k, s)][1]
    a = [l for l in cnf(k, s, e).decode().split('\n')[2:] if l]; b = [l for l in cnf(k, s, e, ('--t4', str(T))).decode().split('\n')[2:] if l]
    check(f'(3) {k}-{s}: {len(it)} items, types {tys} satisfy the equations, mid item relaxes --t4 {T}', eq and len(it) % 660 == 0 and b[:len(a)] == a and len(b) > len(a))
print('ALL TESTS PASSED' if ok else 'TEST FAILED'); sys.exit(0 if ok else 1)
