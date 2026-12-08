#!/usr/bin/env python3
"""Item list of the pruned all-t4 split of case (k, s) (compute/allt4p/NOTE.md).
Same items as compute/allt4/mkcase.py k s (same type order, pencils, t, Z), restricted to the P0 types tau with a non-empty
t4 set R_tau, and with R_tau as a ninth column (the CNF of the item carries `--t4set R_tau`).
R_tau: from compute/typeprune/plan_t4.txt if the case is listed there (check_ranges.py: PLAN VERIFIED), else the set of t4
values of the spectra of the case (standard equations and 4 t4 <= k s; valid for every S of the case, no certificate needed).
usage: python3 compute/allt4p/mkcasep.py k s > items.txt
lines: idx<TAB>v1,v2,v3<TAB>M<TAB>T<TAB>B2<TAB>B3<TAB>t<TAB>Z<TAB>R   (R as a-b,c,...; idx counts the pruned list)"""
import itertools, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, '..', 'allt4'); TP = os.path.join(D, '..', 'typeprune')
p, N = 13, 183

def spectral_t4(k, s):
    return sorted({t4 for t4 in range(N + 1) for t3 in range(N + 1) for t2 in range(N + 1)
                   if N - t2 - t3 - t4 >= 0 and (N - t2 - t3 - t4) + 2 * t2 + 3 * t3 + 4 * t4 == (p + 1) * s
                   and 2 * t2 + 6 * t3 + 12 * t4 == s * (s - 1) and 4 * t4 <= k * s})

def rng(w):
    out = set()
    for part in filter(None, w.split(',')):
        a, b = (part.split('-') + [part])[:2]; out |= set(range(int(a), int(b) + 1))
    return out

def fmt(R):
    R, out, i = sorted(R), [], 0
    while i < len(R):
        j = i
        while j + 1 < len(R) and R[j + 1] == R[j] + 1: j += 1
        out.append(str(R[i]) if i == j else f'{R[i]}-{R[j]}'); i = j + 1
    return ','.join(out)

def types(k, s):
    return [(14 - k - v2 - v3, v2, v3) for v3 in range(15) for v2 in range(15)
            if v2 + 2 * v3 == s - 1 - 3 * k and 14 - k - v2 - v3 >= 1]

def plan(k, s):
    """dict type -> sorted t4 list, and the source ('plan' or 'spectral')."""
    spec = spectral_t4(k, s)
    for line in open(os.path.join(TP, 'plan_t4.txt')):
        if line.startswith('#') or not line.strip(): continue
        case, *ws = line.split()
        if case == f'{k}-{s}':
            P = {tuple(int(c) for c in w.split(':')[0]): sorted(rng(w.split(':')[1])) for w in ws}
            assert sorted(P) == sorted(types(k, s)), (case, P)
            assert all(set(R) <= set(spec) for R in P.values())
            return P, 'plan'
    return {ty: spec for ty in types(k, s)}, 'spectral'

if __name__ == '__main__':
    k, s = int(sys.argv[1]), int(sys.argv[2])
    P, _ = plan(k, s)
    Zs = list(itertools.combinations(range(1, 13), 3))
    idx = 0
    for (v1, v2, v3) in types(k, s):   # same order as compute/allt4/mkcase.py
        R = P[(v1, v2, v3)]
        if not R: continue
        reps = subprocess.run([sys.executable, os.path.join(A, 'pencilreps826.py'), str(k - 2), str(v1 - 1), str(v2), str(v3)],
                              capture_output=True, text=True, check=True).stdout.split('\n')
        for r in (r.split() for r in reps if r.strip()):
            for t in (2, 3, 4):
                for Z in Zs:
                    print(idx, f'{v1},{v2},{v3}', *r, t, ','.join(map(str, Z)), fmt(R), sep='\t'); idx += 1
