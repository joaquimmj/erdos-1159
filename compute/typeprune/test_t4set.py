#!/usr/bin/env python3
"""Tests of gen826allR.py --t4set (compute/typeprune).
(1) without --t4set the output is byte-identical to compute/allt4/gen826all.py (sample q=13 items);
(2) on real cap-4 blocking sets (results/test_sets q=7, q7_cap4, Klein q=11): random normal forms (as in
compute/c929_all/testcli929.py) satisfy the CNF with --t4set containing the true t4 (also with gaps elsewhere), and are
rejected (unit propagation + clause check) when the set misses the true t4: a gap at t4, a set above, a set below.
usage: python3 compute/typeprune/test_t4set.py"""
import sys, os, random, subprocess
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(D + '/../..'); sys.path.insert(0, REPO + '/src')
sys.argv = sys.argv[:1]
from gen_cube import plane
from test_cube import find_T, apply, load
src = open(REPO + '/compute/c929_all/testcli929.py').read()
exec(src[src.index('def sat_dimacs'):src.index('def gen(')])   # the reviewed unit-propagation checker, unchanged
def gen(g, args): return subprocess.run([sys.executable, g] + list(map(str, args)), capture_output=True, text=True, check=True).stdout
NEW, OLD = D + '/gen826allR.py', REPO + '/compute/allt4/gen826all.py'
for args in ([13, 7, 25, '--p0type', '4,3,0', '--l1', 3, '--l2', '1,5,9', '--p0', '2,3,4,5,6', '--pencil', '2,3,4,5,6;7,8,9;10,11,12;-'],
             [13, 8, 29, '--p0type', '3,2,1', '--l1', 2, '--l2', '2,7,12', '--p0', '2,3,4,5,6,7', '--pencil', '2,3,4,5,6,7;8,9;10,11;12']):
    assert gen(NEW, args) == gen(OLD, args), args
print('(1) byte-identical without --t4set')
def run(fname, p, nsamp, seed=1):
    S = set(load(fname, p)); pts, idx, lines = plane(p); Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S); v = lambda P, i: sum(1 for L in Lp if P in L and sec(L) == i)
    f = {P: v(P, 4) for P in pts}; k = max(f[P] for P in S); s = len(S); t4 = sum(1 for L in Lp if sec(L) == 4)
    rnd = random.Random(seed); ok = rej = 0; P0s = [P for P in S if f[P] == k]
    for _ in range(nsamp):
        P0 = rnd.choice(P0s); typ = (v(P0, 1), v(P0, 2), v(P0, 3))
        tans = [L for L in Lp if P0 in L and sec(L) == 1]
        if not tans: continue
        L0 = rnd.choice(tans); four = [L for L in Lp if P0 in L and sec(L) == 4]; L1, L2 = rnd.sample(four, 2)
        Q1, R = rnd.sample(sorted((L1 & S) - {P0}), 2); M1s = [L for L in Lp if Q1 in L and sec(L) == 1]
        if not M1s: continue
        M1 = rnd.choice(M1s)
        T = find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1), next(P for P in L2 if P != P0))
        TS = {apply(T, P, p) for P in S}; xs = [P in TS for P in pts]
        t = next(P[2] for P in TS if P[1] == 0 and P[0] == 1 and P[2] not in (0, 1))
        Z = sorted(P[2] for P in TS if P[0] == 1 and P[1] == 1 and P[2] != 0)
        pen = {m: sum(1 for P in TS if P[0] == 1 and P[1] == m) + 1 for m in range(p)}
        part = lambda sz: ','.join(str(m) for m in range(2, p) if pen[m] == sz) or '-'
        args = [p, k, s, '--p0type', ','.join(map(str, typ)), '--l1', t, '--l2', ','.join(map(str, Z)), '--pencil', f'{part(4)};{part(1)};{part(2)};{part(3)}']
        if part(4) != '-': args += ['--p0', part(4)]
        for good in (f'{t4}', f'{t4-2},{t4},{t4+2}-{t4+4}', f'{t4-3}-{t4}', f'{t4}-{t4+5}'):
            assert sat_dimacs(gen(NEW, args + ['--t4set', good]), xs), (fname, good); ok += 1
        for bad in (f'{t4-1},{t4+1}', f'{t4-3}-{t4-1},{t4+1}-{t4+2}', f'{t4+1}-{t4+3}', f'{max(t4-3,0)}-{t4-1}'):
            assert not sat_dimacs(gen(NEW, args + ['--t4set', bad]), xs), (fname, bad); rej += 1
    print(f'  {os.path.basename(fname)} p={p} s={s} k={k} t4={t4}: accepted {ok}, rejected {rej}')
print('(2) real sets')
for fn in sorted(os.listdir(REPO + '/results/test_sets')): run(REPO + '/results/test_sets/' + fn, 7, 4)
run(REPO + '/results/q7_cap4.txt', 7, 4)
run(REPO + '/results/q11_cap4.txt', 11, 4)
print('ALL --t4set TESTS PASSED')
