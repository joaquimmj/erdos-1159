#!/usr/bin/env python3
"""Soundness test of the frame-class lex-leader (genh.py --clsvec, --clsfr; NOTE.md §2) and of the relaxation --drop pt
on real cap-4 blocking sets (the q = 7 test sets, results/q7_cap4.txt, Klein's q = 11 set).
For every P0 with v4(P0) = k: enumerate all frames (L0 tangent at P0, L1 != L2 4-secants through P0), normalise
(find_T of src/test_cube.py), keep the frames whose pencil string is lexmin (the canonical pencil), among them the frames
whose class vector (class of the 4-secant y = mu x, mu = 0, 1, M ascending) is lexmin; on L1 every ordering (Q1, R)
with t = min of its anharmonic class (R4), every tangent M1 at Q1. Each such normal form must satisfy the CNF of
`genh.py p k s --p0type .. --l1 t --l2 Z --p0 M --pencil .. --clsvec` (and --clsfr, and --clsvec --drop pt).
Non-vacuity: normal forms of canonical-pencil frames with a larger class vector must be rejected by --clsvec, and
are accepted without it.
usage (repo root): python3 compute/harditems/test_clsvec.py"""
import sys, os, itertools, subprocess
H = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(H, '../..'))
sys.path.insert(0, REPO + '/src'); sys.path.insert(0, H)
from gen_cube import plane
from test_cube import find_T, apply, load
from genh import class_rank, t_classes

def sat_dimacs(text, xs):  # same check as ../c929_all/testcli929.py: point values xs, unit propagation, all clauses
    cl = []; n = None
    for l in text.split('\n'):
        if not l or l[0] == 'c': continue
        if l.startswith('p cnf'): n = int(l.split()[2]); continue
        c = list(map(int, l.split())); assert c[-1] == 0; cl.append(c[:-1])
    val = {i + 1: b for i, b in enumerate(xs)}; ch = True
    while ch:
        ch = False
        for c in cl:
            if any(val.get(abs(x)) == (x > 0) for x in c): continue
            fr = [x for x in c if abs(x) not in val]
            if len(fr) == 1: val[abs(fr[0])] = fr[0] > 0; ch = True
    for v in range(1, n + 1): val.setdefault(v, False)
    return all(any(val[abs(x)] == (x > 0) for x in c) for c in cl)

def gen(args):
    return subprocess.run([sys.executable, H + '/genh.py'] + list(map(str, args)), capture_output=True, text=True, check=True).stdout

def run(fname, p, maxnf=40):
    S = set(load(fname, p)); pts, idx, lines = plane(p); Lp = [frozenset(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S); v = lambda P, i: sum(1 for L in Lp if P in L and sec(L) == i)
    f = {P: v(P, 4) for P in pts}; k = max(f[P] for P in S); s = len(S); minimal = all(v(P, 1) > 0 for P in S)
    crank = class_rank(p); reps = [min(o) for o in t_classes(p)]
    acc = rej = noaccept_bad = 0
    for P0 in sorted(P for P in S if f[P] == k):
        typ = (v(P0, 1), v(P0, 2), v(P0, 3))
        tans = [L for L in Lp if P0 in L and sec(L) == 1]; four = [L for L in Lp if P0 in L and sec(L) == 4]
        if not tans or len(four) < 2: continue
        cand = []
        for L0 in tans:
            for L1, L2 in itertools.permutations(four, 2):
                Q1, R = sorted((L1 & S) - {P0})[:2]
                M1 = next(L for L in Lp if Q1 in L and L != L1)   # any line: pencil and classes do not depend on M1
                T = find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1), next(P for P in L2 if P != P0))
                TS = {apply(T, P, p) for P in S}
                pen = {m: sum(1 for P in TS if P[0] == 1 and P[1] == m) + 1 for m in range(p)}
                cand.append((tuple(pen[m] for m in range(2, p)), L0, L1, L2, pen, TS))
        mn = min(c[0] for c in cand); canon = [c for c in cand if c[0] == mn]
        def cvec(c):
            pen, TS = c[4], c[5]; out = []
            for m in [0, 1] + [m for m in range(2, p) if pen[m] == 4]:
                Zm = sorted(P[2] for P in TS if P[0] == 1 and P[1] == m); assert len(Zm) == 3
                out.append(crank((Zm[2] - Zm[0]) * pow(Zm[1] - Zm[0], -1, p)))
            return tuple(out)
        vmin = min(cvec(c) for c in canon)
        nf = 0
        for c in canon:
            _, L0, L1, L2, pen, _ = c; leader = cvec(c) == vmin
            for Q1, R in itertools.permutations(sorted((L1 & S) - {P0}), 2):
                for M1 in [L for L in Lp if Q1 in L and sec(L) == 1]:
                    T = find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1), next(P for P in L2 if P != P0))
                    TS = {apply(T, P, p) for P in S}; xs = [P in TS for P in pts]
                    t = next(P[2] for P in TS if P[1] == 0 and P[0] == 1 and P[2] not in (0, 1))
                    if t not in reps: continue
                    Z = sorted(P[2] for P in TS if P[0] == 1 and P[1] == 1 and P[2] != 0)
                    part = lambda sz: ','.join(str(m) for m in range(2, p) if pen[m] == sz) or '-'
                    args = [p, k, s, '--p0type', ','.join(map(str, typ)), '--l1', t, '--l2', ','.join(map(str, Z)),
                            '--pencil', f'{part(4)};{part(1)};{part(2)};{part(3)}']
                    if part(4) != '-': args += ['--p0', part(4)]
                    assert sat_dimacs(gen(args), xs), ('base', fname, args)
                    if leader:
                        if nf >= maxnf: continue
                        for extra in (['--clsvec'], ['--clsfr'], ['--clsvec', '--drop', 'pt']):
                            assert sat_dimacs(gen(args + extra), xs), (extra, fname, args)
                        acc += 1; nf += 1
                    elif rej < 3 * maxnf:
                        assert not sat_dimacs(gen(args + ['--clsvec']), xs), ('not rejected', fname, args); rej += 1
        if minimal: assert nf > 0, ('no lex-leader normal form accepted', fname, P0)
    print(f'{os.path.basename(fname)} p={p} s={s} k={k} minimal={minimal}: accepted {acc} lex-leader normal forms (--clsvec, --clsfr, '
          f'--clsvec --drop pt); rejected {rej} non-leader normal forms with --clsvec', flush=True)
    return acc, rej

if __name__ == '__main__':
    tot = [0, 0]
    files = [(REPO + '/results/test_sets/' + fn, 7) for fn in sorted(os.listdir(REPO + '/results/test_sets'))]
    files += [(REPO + '/results/q7_cap4.txt', 7), (REPO + '/results/q11_cap4.txt', 11)]
    for fn, p in files:
        a, r = run(fn, p, maxnf=int(os.environ.get('MAXNF', 6)))
        tot[0] += a; tot[1] += r
    assert tot[1] > 0, 'no negative control exercised'
    print(f'ALL CLSVEC CHECKS PASSED ({tot[0]} accepted, {tot[1]} rejected)')
