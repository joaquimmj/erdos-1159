#!/usr/bin/env python3
"""Tests of tomod.c. (1) completeness against brute force on AG(2,5): random column-size vectors and profile lists
(taken from random sets, mixed over slopes); every brute-force set whose slope-s0 vector is a lex-min translate must be
printed by tomod, and nothing else. (2) recovery: real cap-4 sets (PG(2,7) test sets, Klein's PG(2,11) set) in random
frames (L_inf, vertical direction), translated so that slope s0 is lex-min: tomod with the observed profiles must print it."""
import random, itertools, subprocess, sys, os
from frame import pts, dot, frame, norm
D = os.path.dirname(os.path.abspath(__file__))
def vec(A, p, m, c=None):
    return tuple(sum(1 for a in range(p) if (a, (m * a + cc) % p) in A) for cc in range(p))
def prof(v): return tuple(v.count(z) for z in range(5))
def run(p, N, ncol, s0, profs):
    inp = f"{p} {N}\n{' '.join(map(str, ncol))}\n{s0}\n" + "".join(f"{len(pl)}\n" + "".join(" ".join(map(str, pr)) + "\n" for pr in pl) for pl in profs)
    out = subprocess.run([f"{D}/../" + os.environ.get("BIN", "tomod"), "100000"], input=inp, capture_output=True, text=True, timeout=300).stdout
    sols = {frozenset(tuple(map(int, t.split(','))) for t in l.split()[1:]) for l in out.splitlines() if l.startswith('SOL')}
    return sols, out
def lexmin(v, p): return all(v <= v[d:] + v[:d] for d in range(p))
def brute(p):
    random.seed(3); ok = bad = 0
    for trial in range(30):
        N = random.randint(4, 9)
        A0 = set(random.sample([(a, b) for a in range(p) for b in range(p)], N))
        ncol = [sum(1 for b in range(p) if (a, b) in A0) for a in range(p)]
        pl = sorted({prof(vec(A0, p, m)) for m in range(p)})
        extra = random.sample(pl, min(len(pl), 3))
        profs = [extra if m % 2 else pl for m in range(p)]
        s0 = random.randrange(p)
        cols = [list(itertools.combinations(range(p), ncol[a])) for a in range(p)]
        bf = set()
        for ch in itertools.product(*cols):
            A = {(a, b) for a in range(p) for b in ch[a]}
            if all(prof(vec(A, p, m)) in profs[m] for m in range(p)) and lexmin(vec(A, p, s0), p): bf.add(frozenset(A))
        sols, out = run(p, N, ncol, s0, profs)
        r = sols == bf; ok += r; bad += not r
        print('bf p', p, 'N', N, 'bf', len(bf), 'tomod', len(sols), 'OK' if r else 'FAIL', out.splitlines()[-2][:80], flush=True)
    return ok, bad
def real():
    random.seed(9); ok = bad = 0
    R = os.environ.get('RESULTS', os.path.join(D, '../../../results'))
    sets = [(7, f'{R}/test_sets/{f}') for f in sorted(os.listdir(f'{R}/test_sets'))] + [(11, f'{R}/q11_cap4.txt')]
    for p, path in sets:
        S = [norm(tuple(map(int, l.split()[:3])), p) for l in open(path) if l.strip() and not l.startswith('#')]
        PT = pts(p)
        for trial in range(3 if p == 7 else 1):
            L = random.choice(PT); onl = [P for P in PT if dot(L, P, p) == 0]
            X0, X1, Dv = random.sample(onl, 3); O = random.choice([P for P in PT if dot(L, P, p)])
            af = frame(X0, X1, Dv, O, p)
            A = {af(P) for P in S if af(P) is not None}
            s0 = random.randrange(p); v = vec(A, p, s0)
            d = min(range(p), key=lambda d: v[d:] + v[:d])       # translate y -> y - d: slope-s0 vector rotated by d
            A = {(a, (b - d) % p) for a, b in A}
            assert lexmin(vec(A, p, s0), p)
            ncol = [sum(1 for b in range(p) if (a, b) in A) for a in range(p)]
            allp = sorted({prof(vec(A, p, m)) for m in range(p)})
            sols, out = run(p, len(A), ncol, s0, [allp] * p)
            r = frozenset(A) in sols; ok += r; bad += not r
            print(os.path.basename(path), 'found' if r else 'MISSING', len(sols), 'sols;', out.splitlines()[-2][:90], flush=True)
    return ok, bad
if __name__ == '__main__':
    o1, b1 = brute(5); o2, b2 = real()
    print('brute', o1, b1, 'real', o2, b2); sys.exit(1 if b1 or b2 else 0)
