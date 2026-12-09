#!/usr/bin/env python3
"""Tests of dropd1.py (NOTE in dropd1.py §6; about 10-15 min under load).
(1) Counts: 9-29, 8-27, 7-25 (D1, D1 with --m1, D1 + R11d); kept rows = a subsequence of the mkcaseq.py rows, verbatim;
    --idx = the kept indices.
(2) R11d = first coordinate of --clsvec: sampled R11d-dropped items of 9-29 and 8-27 have an empty clause in
    `genh.py <item args> --clsvec --drop pt`; sampled kept items of pencils with 1 in Stab(tau).0 have none.
(3) Positive control on real sets (results/test_sets made minimal, results/q7_cap4.txt, Klein's results/q11_cap4.txt):
    for every P0 with v4 = k and every leader frame (canonical pencil, lexmin class vector), every normal form with
    t in reps and every tangent M1 (find_T); per (frame, t): the min-Z item is kept by D1 (m = max(1, 2p+1-s) and m = 1)
    and by R11d; the Z of the group = {sorted((Z* - e)/(r - q)) : (q, r) admissible, line (1,0,q)(1,1,e) a tangent}
    computed in the min-Z normal form (R8g exactly); every point has >= 2p+1-s tangents; D1 drops some non-min Z.
usage (repo root): python3 compute/allt4q/test_dropd1.py"""
import os, random, subprocess, sys, itertools
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(D, '..', '..'))
H = os.path.join(REPO, 'compute', 'harditems')
sys.path.insert(0, REPO + '/src'); sys.path.insert(0, H); sys.path.insert(0, D)
from gen_cube import plane
from test_cube import find_T, apply, load
from genh import class_rank, t_classes
import dropd1 as d1
fails = 0
def check(c, msg):
    global fails
    if not c: fails += 1; print('FAIL', msg, flush=True)
run = lambda *a: subprocess.run([sys.executable, *a], capture_output=True, text=True, check=True)

# (1) counts
EXP = {(9, 29): (4620, 4340, 4340, 4078), (8, 27): (25740, 24180, 24180, 23394), (7, 25): (84480, 71168, 79360, 70700)}
rowsof = {}
for (k, s), (n, kd1, km1, kboth) in EXP.items():
    rows = [l for l in run(os.path.join(D, 'mkcaseq.py'), str(k), str(s)).stdout.split('\n') if l]
    rowsof[(k, s)] = rows; check(len(rows) == n, f'{k}-{s} items')
    for opts, exp in (([], kd1), (['--m1'], km1), (['--r11d'], kboth)):
        kept = [l for l in run(os.path.join(D, 'dropd1.py'), str(k), str(s), *opts).stdout.split('\n') if l]
        check(len(kept) == exp, f'{k}-{s} {opts}: kept {len(kept)} expected {exp}')
        it = iter(rows); check(all(any(r == x for x in it) for r in kept), f'{k}-{s} {opts} subsequence')
        if (k, s) == (9, 29) and opts == ['--r11d']:
            ix = []
            for t in run(os.path.join(D, 'dropd1.py'), str(k), str(s), '--r11d', '--idx').stdout.split():
                a, _, b = t.partition('-'); ix += range(int(a), int(b or a) + 1)
            check(ix == [int(r.split('\t')[0]) for r in kept], '--idx')
    print(f'{k}-{s}: counts ok', flush=True)

# (2) R11d items are refuted by the empty clause of --clsvec
random.seed(5)
for k, s in [(9, 29), (8, 27)]:
    rows = [l.split('\t') for l in rowsof[(k, s)]]
    res = list(d1.keep_rows(rows, s, r11d=True))
    orb1 = {key for key in {tuple(r[2:6]) for r in rows} if 1 in d1.orbit0(d1.pencil(*key), 13)}
    drop = [r for r, a, b in res if b]; keep = [r for r, a, b in res if not b and tuple(r[2:6]) in orb1]
    check(drop and keep, f'{k}-{s} R11d samples exist')
    for want, sample in ((True, random.sample(drop, 8)), (False, random.sample(keep, 8))):
        for i, ty, M, T, B2, B3, t, Z in sample:
            cnf = run(os.path.join(H, 'genh.py'), '13', str(k), str(s), '--p0type', ty, '--l1', t, '--l2', Z, '--p0', M,
                      '--pencil', f'{M};{T};{B2};{B3}', '--clsvec', '--drop', 'pt').stdout
            empty = any(l.strip() == '0' for l in cnf.split('\n'))
            check(empty == want, f'{k}-{s} idx {i}: empty clause {empty}, R11d drop {want}')
    print(f'{k}-{s}: R11d = empty clause of --clsvec on {len(drop)} dropped / {len(keep)} candidates (8 + 8 sampled)', flush=True)

# (3) positive control on real sets
def cross(a, b, p): return ((a[1]*b[2] - a[2]*b[1]) % p, (a[2]*b[0] - a[0]*b[2]) % p, (a[0]*b[1] - a[1]*b[0]) % p)
def on(L, P, p): return sum(x * y for x, y in zip(L, P)) % p == 0

def minimalise(S, Lp):
    S = set(S)
    while True:
        free = sorted(P for P in S if all(len(L & S) >= 2 for L in Lp if P in L))
        if not free: return S
        S.remove(free[0])

def control(fname, p):
    pts, idx, lines = plane(p); Lp = [frozenset(pts[i] for i in L) for L in lines]
    S0 = set(load(fname, p)); S = minimalise(S0, Lp); s = len(S)
    sec = lambda L: len(L & S); v = lambda P, i: sum(1 for L in Lp if P in L and sec(L) == i)
    assert all(1 <= sec(L) <= 4 for L in Lp)
    f = {P: v(P, 4) for P in S}; k = max(f.values()); crank = class_rank(p); reps = [min(o) for o in t_classes(p)]
    check(min(v(P, 1) for P in S) >= 2 * p + 1 - s, f'{fname}: Blokhuis-Brouwer bound')
    groups = nonmin = nonmin_d1 = 0
    for P0 in sorted(P for P in S if f[P] == k):
        tans = [L for L in Lp if P0 in L and sec(L) == 1]; four = [L for L in Lp if P0 in L and sec(L) == 4]
        if len(four) < 2: continue
        T_ = lambda L0, Q1, R, M1, L2: find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1), next(P for P in L2 if P != P0))
        cand = []
        for L0 in tans:
            for L1, L2 in itertools.permutations(four, 2):
                Q1, R = sorted((L1 & S) - {P0})[:2]; M1 = next(L for L in Lp if Q1 in L and L != L1)
                TS = {apply(T_(L0, Q1, R, M1, L2), P, p) for P in S}
                pen = {m: sum(1 for P in TS if P[0] == 1 and P[1] == m) + 1 for m in range(p)}
                cv = []
                for m in [0, 1] + [m for m in range(2, p) if pen[m] == 4]:
                    Zm = sorted(P[2] for P in TS if P[0] == 1 and P[1] == m); cv.append(crank((Zm[2] - Zm[0]) * pow(Zm[1] - Zm[0], -1, p)))
                cand.append((tuple(pen[m] for m in range(2, p)), tuple(cv), L0, L1, L2, pen))
        mn = min(c[0] for c in cand); vm = min(c[1] for c in cand if c[0] == mn)
        for _, _, L0, L1, L2, pen in (c for c in cand if c[0] == mn and c[1] == vm):
            orb = d1.orbit0(pen, p); grp = {}
            for Q1, R in itertools.permutations(sorted((L1 & S) - {P0}), 2):
                for M1 in [L for L in Lp if Q1 in L and sec(L) == 1]:
                    TS = {apply(T_(L0, Q1, R, M1, L2), P, p) for P in S}
                    t = next(P[2] for P in TS if P[0] == 1 and P[1] == 0 and P[2] not in (0, 1))
                    if t not in reps: continue
                    Z = tuple(sorted(P[2] for P in TS if P[0] == 1 and P[1] == 1)); assert 0 not in Z
                    grp.setdefault(t, {}).setdefault(Z, TS)
            for t, zs in grp.items():
                groups += 1; Zs = min(zs); TS = zs[Zs]
                check(not d1.d1_drop(p, s, t, Zs) and not d1.d1_drop(p, s, t, Zs, bb=False), f'{fname} P0 {P0}: D1 drops the min-Z item {t} {Zs}')
                check(not d1.r11d_drop(p, t, Zs, orb), f'{fname} P0 {P0}: R11d drops the min-Z item {t} {Zs}')
                reach = {d1.zimg(Zs, e, q, r, p) for q, r in d1.orderings(t, p) for e in range(p)
                         if sum(1 for P in TS if on(cross((1, 0, q), (1, 1, e), p), P, p)) == 1}
                check(reach == set(zs), f'{fname} P0 {P0} t {t}: R8g reachable Z')
                for Z in zs:
                    if Z != Zs: nonmin += 1; nonmin_d1 += d1.d1_drop(p, s, t, Z)
    print(f'{os.path.basename(fname)} p={p} s={s}{" (minimal subset of " + str(len(S0)) + ")" if len(S) < len(S0) else ""} k={k} '
          f'm={d1.m_of(p, s)}: {groups} (frame, t) groups, min-Z item kept; D1 drops {nonmin_d1} of {nonmin} non-min Z', flush=True)
    return nonmin_d1

files = [(REPO + '/results/test_sets/' + fn, 7) for fn in sorted(os.listdir(REPO + '/results/test_sets'))]
files += [(REPO + '/results/q7_cap4.txt', 7), (REPO + '/results/q11_cap4.txt', 11)]
check(sum(control(fn, p) for fn, p in files) > 0, 'non-vacuity: D1 drops some non-min Z')
print('ALL TESTS PASSED' if not fails else f'{fails} FAILURES'); sys.exit(1 if fails else 0)
