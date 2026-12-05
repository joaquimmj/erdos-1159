"""Soundness test of gen724.py on real cap-4 sets (Klein's 21-set of PG(2,11), the PG(2,7) sets in results/):
every sampled normalisation (ENCODING.md §5, with P0 of a prescribed type, as in ../c724_t40/NOTE724.md) satisfies the
CNF built with the set's exact parameters (t4, t3, v4min, outv4, D, n5max, tan, P0 type, l1 and p0 split, l2 = Z, pencil,
pcount, defect, out3, and the options new in this copy: nov4, outv4 >= 2, sec2tri, stypes); tightening any one parameter
rejects it (the clauses are not vacuous).  Also checks that gen724.py without the new options is clause-for-clause
identical to ../c724_t40/gen724.py on one 7-24 item."""
import sys, os, itertools, random
REPO = os.environ.get('REPO') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); sys.path.insert(0, os.path.join(REPO, 'src')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_cube import find_T, apply, satisfied, load
from gen_cube import plane
from gen724 import build

def run(p, fname, nsamp=3, seed=1):
    S = set(load(os.path.join(REPO, 'results', fname), p))
    pts, idx, lines = plane(p); Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S)
    v = lambda P, i: sum(1 for L in Lp if P in L and sec(L) == i)
    f = {P: v(P, 4) for P in pts}
    k, s = max(f[P] for P in S), len(S); t4 = sum(sec(L) == 4 for L in Lp); t3 = sum(sec(L) == 3 for L in Lp)
    v4min = min(f[P] for P in S); outv4 = int(all(f[P] >= 1 for P in pts if P not in S))
    dfc = sum(f[P] == v4min for P in S) + sum(f[P] == 1 for P in pts if P not in S); o3 = sum(f[P] >= 3 for P in pts if P not in S)
    D = sum(k - f[P] for P in S); n5 = sum(f[P] == v4min for P in S); tan = min(v(P, 1) for P in S)
    outv4 = min(f[P] for P in pts if P not in S)                       # exact minimum (0, 1, 2, ...)
    nov4 = tuple(j for j in range(max(v4min, 1), k + 1) if all(f[P] != j for P in S))
    occ = sorted({f[P] for P in S if f[P] >= 1})
    tri = [sum(1 for P in L if P not in S and f[P] >= 3) for L in Lp if sec(L) == 2]
    s2t = (min(tri), max(tri)) if tri else None
    sty = sorted({(v(P, 1), v(P, 2), v(P, 3), f[P]) for P in S})
    allty = [w for w in itertools.product(range(p + 2), repeat=4) if sum(w) == p + 1 and w[1] + 2*w[2] + 3*w[3] == s - 1 and w[3] <= k]
    ty = {P: (v(P, 1), v(P, 2), v(P, 3)) for P in S if f[P] == k and v(P, 1)}
    print(f'{fname}: p={p} s={s} k={k} t4={t4} t3={t3} v4min={v4min} outv4={outv4} D={D} n5={n5} tan={tan} P0 types={sorted(set(ty.values()))}'
          f' outv4min={outv4} nov4={nov4} sec2tri={s2t} stypes={sty}')
    rnd = random.Random(seed); n = 0
    for p0t in sorted(set(ty.values())):
        for _ in range(nsamp):
            P0 = rnd.choice([P for P in ty if ty[P] == p0t])
            four = [L for L in Lp if P0 in L and sec(L) == 4]; L1, L2 = rnd.sample(four, 2)
            Q1, R = rnd.sample(sorted((L1 & S) - {P0}), 2)
            L0 = rnd.choice([L for L in Lp if P0 in L and sec(L) == 1]); M1s = [L for L in Lp if Q1 in L and sec(L) == 1]
            if not M1s: continue
            M1 = rnd.choice(M1s)
            T = find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1), next(P for P in L2 if P != P0))
            TS = {apply(T, P, p) for P in S}; xs = [P in TS for P in pts]
            t = next(P[2] for P in TS if P[1] == 0 and P[0] == 1 and P[2] not in (0, 1))
            M = {m for m in range(2, p) if sum(1 for P in TS if P[0] == 1 and P[1] == m) + 1 == 4}
            kw = dict(t3=t3, v4min=v4min, outv4=outv4, D=D, tan=tan, p0type=p0t, n5max=n5, l1=t, p0=M, pcount=True, defect=dfc, out3=(o3, o3),
                      nov4=nov4, sec2tri=s2t, stypes=sty)
            assert satisfied(build(p, k, s, t4, **kw)[2], xs), (fname, kw)
            assert satisfied(build(p, k, s, t4, **dict(kw, l1=None, p0=None))[2], xs)
            Z = {P[2] for P in TS if P[0] == 1 and P[1] == 1 and P[2] != 0}
            assert satisfied(build(p, k, s, t4, **dict(kw, l2=Z))[2], xs)
            bad = [dict(kw, t3=t3 + 1), dict(kw, t3=t3 - 1), dict(kw, D=D + 1), dict(kw, tan=tan + 1),
                   dict(kw, p0type=(p0t[0] - 1, p0t[1] + 1, p0t[2]))]
            if v4min < k: bad.append(dict(kw, v4min=v4min + 1))
            if D: bad.append(dict(kw, D=D - 1))
            if n5: bad.append(dict(kw, n5max=n5 - 1))
            bad += [dict(kw, defect=dfc + 1), dict(kw, out3=(o3 + 1, o3 + 1)), dict(kw, out3=(o3 - 1, o3 - 1))]
            if dfc: bad.append(dict(kw, defect=dfc - 1))
            bad.append(dict(kw, outv4=outv4 + 1))
            bad += [dict(kw, nov4=nov4 + (j,)) for j in occ]
            if s2t:
                lo, hi = s2t; bad.append(dict(kw, sec2tri=(lo + 1, max(hi, lo + 1))))
                bad.append(dict(kw, sec2tri=(lo, hi - 1)) if hi > lo else dict(kw, sec2tri=(lo + 1, lo + 1)))
            if len(sty) > 1: bad += [dict(kw, stypes=[w for w in sty if w != u]) for u in sty]
            else: bad.append(dict(kw, stypes=[next(w for w in allty if w not in sty)]))
            for b in bad:
                assert not satisfied(build(p, k, s, t4, **b)[2], xs), (fname, b)
            assert not satisfied(build(p, k, s, t4 + 1, **kw)[2], xs)
            pen = {m: sum(1 for P in TS if P[0] == 1 and P[1] == m) + 1 for m in range(p)}   # |{y = m x} ∩ S|
            assert satisfied(build(p, k, s, t4, **dict(kw, pencil=pen))[2], xs)
            a = next(m for m in range(2, p) if pen[m] != 4); b = next(m for m in range(2, p) if pen[m] == 4)
            assert not satisfied(build(p, k, s, t4, **dict(kw, pencil={**pen, a: 4, b: pen[a]}))[2], xs)
            assert satisfied(build(p, k, s, t4, **dict(kw, nov4=(), sec2tri=None, stypes=None))[2], xs)
            n += 1
    print(f'  {n} normalisations accepted with exact parameters; every tightened parameter rejected')

def same_as_t40():
    import subprocess
    A = ['13', '7', '24', '--t4', '40', '--t3', '3', '--v4min', '5', '--outv4', '1', '--def', '8', '--n5max', '1', '--tan', '3',
         '--p0type', '5,2,0', '--l1', '2', '--l2', '1,2,3', '--p0', '5,7,8,11,12', '--pencil', '5,7,8,11,12;2,3,4,6;9,10;-']
    here = os.path.dirname(os.path.abspath(__file__))
    o = [subprocess.run([sys.executable, os.path.join(d, 'gen724.py')] + A, capture_output=True, text=True).stdout.split('\n', 1)[1]
         for d in (os.path.join(here, '../c724_t40'), here)]
    assert o[0] == o[1] and len(o[0]) > 10**6; print('gen724.py without new options = ../c724_t40/gen724.py (clauses identical)')

if __name__ == '__main__':
    same_as_t40()
    run(11, 'q11_cap4.txt', 2)
    for f in ['q7_cap4.txt', 'test_sets/q7_cap4_k5_s16.txt', 'test_sets/q7_cap4_k5_s17.txt', 'test_sets/q7_cap4_k6_s19.txt', 'test_sets/q7_cap4_k6_s20.txt']:
        run(7, f)
