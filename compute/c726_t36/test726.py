"""Soundness tests of gen726.py (NOTE.md §3).
1. Without the new options (--frame2, --sec2pair, --l1one, --l1set, --l2set, --notypes) gen726.py writes exactly the
   clauses of ../c724_t39/gen724.py (two argument lists, one with every old option).
2. Frame 2 on real cap-4 sets (Klein's 21-set of PG(2,11) has no 2-secant, so the PG(2,7) sets of results/ are used):
   for sampled choices (P0 with v4 = k and a tangent L0, a 2-secant l not through P0 with S cap l = {A, B}, L1 = P0A,
   L2 = P0B with 3 <= |L1 cap S| <= |L2 cap S|, a point Rr of S on L1 other than P0, A) the collineation T with
   T(P0) = (0,0,1), T(L0) = {x=0}, T(A) = (1,0,0), T(B) = (1,1,0) (so T(l) = {z=0}, T(L1) = {y=0}, T(L2) = {y=x}),
   T(Rr) = (1,0,1) (NOTE.md §2, Lemma F) is computed by linear algebra and
     - the image satisfies the CNF of its exact parameters with --frame2 except the clauses 'no other 2-secant'
       (these sets have t2 > 1), together with --sec2pair 0,1, --l12any, --l1set, --l2set, the pencil (sizes of L1, L2
       included, as --pen01 does), --stypes, --notypes and the old options;
     - with the clauses 'no other 2-secant' the clauses falsified by the image are exactly those of the other 2-secants
       (so these clauses say precisely 'no line other than {z=0} meets S in 2 points');
     - every tightened parameter (sec2pair, l1set, l2set, the sizes of L1/L2 changed; notypes / stypes minus one occurring type) rejects it."""
import sys, os, itertools, random
REPO = os.environ.get('REPO') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); sys.path.insert(0, os.path.join(REPO, 'src')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_cube import find_T, apply, satisfied, load
from gen_cube import plane, norm
from test_cube import det3
from gen726 import build
HERE = os.path.dirname(os.path.abspath(__file__))

def same_as_724():
    import subprocess
    A1 = ['13', '7', '24', '--t4', '39', '--t3', '6', '--v4min', '5', '--nov4', '6', '--outv4', '2', '--def', '12', '--n5max', '6', '--tan', '3',
          '--p0type', '6,0,1', '--out3', '72-72', '--l1', '2', '--l2', '1,2,3', '--p0', '6,7,8,10,12', '--pencil', '6,7,8,10,12;2,3,4,5,9;-;11']
    A2 = ['13', '7', '26', '--t4', '36', '--t3', '36', '--v4min', '2', '--def', '38', '--tan', '2', '--p0type', '5,0,2', '--l1', '4', '--l2', '2,5,9',
          '--p0', '5,7,8,11,12', '--pencil', '5,7,8,11,12;2,3,4,6;-;9,10', '--stypes', '2,1,9,2;3,0,8,3;3,1,6,4;4,0,5,5;4,1,3,6;5,0,2,7',
          '--nov4', '3', '--outv4', '1', '--sec2tri', '1-3', '--out3', '29-33', '--n5max', '2', '--pcount', '--defect', '9', '--l2min', '2']
    for A in (A1, A2):
        o = [subprocess.run([sys.executable, os.path.join(d, g)] + A, capture_output=True, text=True).stdout.split('\n', 1)[1]
             for d, g in ((os.path.join(HERE, '../c724_t39'), 'gen724.py'), (HERE, 'gen726.py'))]
        assert o[0] == o[1] and len(o[0]) > 10**6
    print('gen726.py without the new options = ../c724_t39/gen724.py (clauses identical, 2 argument lists)')

def falsified(cnf_ref, cnf, xs):
    """assignment of xs propagated through cnf_ref (all variables determined); clauses of cnf it falsifies."""
    val = {i + 1: b for i, b in enumerate(xs)}; ch = True
    while ch:
        ch = False
        for c in cnf_ref.cl:
            if any(val.get(abs(l)) == (l > 0) for l in c): continue
            fr = [l for l in c if abs(l) not in val]
            if len(fr) == 1: val[abs(fr[0])] = fr[0] > 0; ch = True
    assert cnf.n == cnf_ref.n and all(v in val for v in range(1, cnf.n + 1))
    return [c for c in cnf.cl if not any(val[abs(l)] == (l > 0) for l in c)]

def run(p, fname, nsamp=6, seed=1):
    S = set(load(os.path.join(REPO, 'results', fname), p))
    pts, idx, lines = plane(p); Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S)
    v = lambda P, i: sum(1 for L in Lp if P in L and sec(L) == i)
    f = {P: v(P, 4) for P in pts}
    k, s = max(f[P] for P in S), len(S); t4 = sum(sec(L) == 4 for L in Lp); t3 = sum(sec(L) == 3 for L in Lp)
    v4min = min(f[P] for P in S); D = sum(k - f[P] for P in S); tan = min(v(P, 1) for P in S)
    sty = sorted({(v(P, 1), v(P, 2), v(P, 3), f[P]) for P in S}); oty = sorted({(v(P, 1), v(P, 2), v(P, 3), f[P]) for P in pts if P not in S})
    two = [L for L in Lp if sec(L) == 2]
    ty = {P: (v(P, 1), v(P, 2), v(P, 3)) for P in S if f[P] == k and v(P, 1)}
    print(f'{fname}: p={p} s={s} k={k} t4={t4} t3={t3} t2={len(two)} v4min={v4min} D={D} tan={tan} P0 types={sorted(set(ty.values()))}')
    rnd = random.Random(seed); n = 0; tries = 0; stat = {'p0min': [0, 0]}
    while n < nsamp and tries < 500:
        tries += 1
        P0 = rnd.choice(sorted(ty)); p0t = ty[P0]
        L0 = rnd.choice([L for L in Lp if P0 in L and sec(L) == 1])
        ls = [L for L in two if P0 not in L]
        if not ls: continue
        l = rnd.choice(ls); A, B = sorted(l & S)
        L1 = next(L for L in Lp if P0 in L and A in L); L2 = next(L for L in Lp if P0 in L and B in L)
        if sec(L1) > sec(L2) or (sec(L1) == sec(L2) and rnd.random() < 0.5): A, B, L1, L2 = B, A, L2, L1   # |L1 cap S| <= |L2 cap S|
        if sec(L1) < 3: continue                                  # q = 13: sizes 3, 4 (no 2-secant through P0)
        Rr = rnd.choice(sorted((L1 & S) - {P0, A}))
        T = find_T(p, P0, next(P for P in L0 if P != P0), A, Rr, B, B)
        TS = {apply(T, P, p) for P in S}; xs = [P in TS for P in pts]
        assert {(0, 0, 1), (1, 0, 0), (1, 1, 0), (1, 0, 1)} <= TS
        assert all(apply(T, P, p)[2] == 0 for P in l) and all(apply(T, Q, p)[0] == 0 for Q in L0)
        assert all(apply(T, Q, p)[1] == 0 for Q in L1) and all(apply(T, Q, p)[0] == apply(T, Q, p)[1] for Q in L2)
        z1 = tuple(sorted(P[2] for P in TS if P[1] == 0 and P[0] == 1)); z2 = tuple(sorted(P[2] for P in TS if P[0] == 1 and P[1] == 1))
        pen = {m: sum(1 for P in TS if P[0] == 1 and P[1] == m) + 1 for m in range(p)}
        assert pen[0] == sec(L1) <= pen[1] == sec(L2) and 0 in z1 and 1 in z1 and 0 in z2
        kw = dict(t3=t3, v4min=v4min, D=D, tan=tan, p0type=p0t, pencil=pen, frame2=True, sec2pair=(0, 1), l12any=True,
                  l1set=z1, stypes=sty, notypes=oty)
        ref = build(p, k, s, t4, **dict(kw, uniq2=False))[2]
        assert satisfied(ref, xs), (fname, kw)
        assert satisfied(build(p, k, s, t4, **dict(kw, uniq2=False, l2set=z2))[2], xs)
        full = build(p, k, s, t4, **kw)[2]
        bad = falsified(ref, full, xs)
        # the falsified clauses of the full CNF are the 'not a 2-secant' clauses of the other 2-secants, one each
        G = build.last_G
        exp = sorted(sorted([-G[li][1], G[li][2]]) for li, L in enumerate(lines) if len(set(pts[i] for i in L) & TS) == 2 and not all(pts[i][2] == 0 for i in L))
        assert sorted(sorted(c) for c in bad) == exp and len(exp) == len(two) - 1, (len(bad), len(exp))
        rej = [dict(kw, sec2pair=(0, next(m for m in range(2, p) if pen[m] >= 3)))]
        rej.append(dict(kw, l1set=tuple(sorted(set(z1) - {1} | {next(z for z in range(2, p) if z not in z1)}))))
        rej.append(dict(kw, l2set=tuple(sorted(set(z2) - {max(z2)} | {next(z for z in range(1, p) if z not in z2)}))))
        rej.append(dict(kw, pencil={**pen, 0: pen[1], 1: pen[0]}) if pen[0] != pen[1] else
                   dict(kw, pencil={**pen, 0: pen[0] + 1 if pen[0] < 4 else 3}))
        if len(sty) > 1: rej += [dict(kw, stypes=[w for w in sty if w != u]) for u in sty]
        if len(oty) > 1: rej += [dict(kw, notypes=[w for w in oty if w != u]) for u in oty]
        for b in rej:
            try: ok = satisfied(build(p, k, s, t4, **dict(b, uniq2=False))[2], xs)
            except AssertionError: ok = False      # e.g. an l1set of the wrong length is refused by gen726.py itself
            assert not ok, b
        assert not satisfied(build(p, k, s, t4, **dict(kw, uniq2=False, l1set=None, t3=t3 + 1))[2], xs)
        # --p0min (choice of P0 minimising m = #4-secants among P0A, P0B over the points of S off l with v4 = k)
        m = lambda Q: sum(sec(next(L for L in Lp if Q in L and X in L)) == 4 for X in (A, B))
        cand = [Q for Q in S if f[Q] == k and Q not in l]
        mP, mmin = m(P0), min(m(Q) for Q in cand)
        if 1 <= mP <= 2:
            ok = satisfied(build(p, k, s, t4, **dict(kw, uniq2=False, p0min=mP))[2], xs)
            assert ok == (mP == mmin), (mP, mmin); stat['p0min'][ok] += 1
        assert satisfied(build(p, k, s, t4, **dict(kw, uniq2=False, l1set=None, stypes=None, notypes=None))[2], xs)
        n += 1
    assert n == nsamp
    print(f'  {n} normalisations (frame of NOTE.md §2) accepted with exact parameters; the "no other 2-secant" clauses falsified exactly'
          f' on the other {len(two) - 1} 2-secants; every tightened parameter rejected; p0min: {stat["p0min"][1]} accepted (P0 minimal),'
          f' {stat["p0min"][0]} rejected (P0 not minimal)')

def inv3(M, p):
    """inverse of a 3x3 matrix mod p (adjugate)."""
    d = det3(M, p); assert d
    C = [[(M[(j+1)%3][(i+1)%3]*M[(j+2)%3][(i+2)%3] - M[(j+1)%3][(i+2)%3]*M[(j+2)%3][(i+1)%3]) % p for j in range(3)] for i in range(3)]
    di = pow(d, p - 2, p); return [[C[i][j]*di % p for j in range(3)] for i in range(3)]

def run_frameD(p, fname, nsamp=6, seed=2):
    """frame D (NOTE.md §2): D outside S on exactly 4 four-secants, all other lines through D tangents (for p = 7 this is
    type (4,0,0,4), present in q7_cap4_k6_s20).  For random D, random ordered triple (M_inf, M_0, M_1) of its 4-secants and
    a random perspectivity (a,b,c), T sends D to (0,0,1), M_inf to x = 0, M_0 to y = 0, M_1 to y = x; the image satisfies
    the CNF with --frame4 (lam, Zinf, Z0, Z1 read off the image) and the set's exact parameters (t2, t3, def, tan, stypes,
    notypes, cnt); every tightened parameter rejects it."""
    S = set(load(os.path.join(REPO, 'results', fname), p))
    pts, idx, lines = plane(p); Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S)
    v = lambda P, i: sum(1 for L in Lp if P in L and sec(L) == i)
    f = {P: v(P, 4) for P in pts}
    k, s = max(f[P] for P in S), len(S); t4 = sum(sec(L) == 4 for L in Lp); t3 = sum(sec(L) == 3 for L in Lp); t2 = sum(sec(L) == 2 for L in Lp)
    v4min = min(f[P] for P in S); D = sum(k - f[P] for P in S); tan = min(v(P, 1) for P in S)
    sty = sorted({(v(P, 1), v(P, 2), v(P, 3), f[P]) for P in S}); oty = sorted({(v(P, 1), v(P, 2), v(P, 3), f[P]) for P in pts if P not in S})
    Ds = [P for P in pts if P not in S and f[P] == 4 and v(P, 1) == p + 1 - 4]
    cntx = {('S', j): (sum(1 for P in S if f[P] == j),) * 2 for j in range(k + 1)}
    cntx.update({('O', j): (sum(1 for P in pts if P not in S and f[P] == j),) * 2 for j in range(k + 1)})
    print(f'{fname}: frame D, {len(Ds)} points D of type ({p - 3},0,0,4); t2={t2} t3={t3} t4={t4}')
    assert Ds
    rnd = random.Random(seed); n = 0
    while n < nsamp:
        Dp = rnd.choice(Ds); four = [L for L in Lp if Dp in L and sec(L) == 4]; rnd.shuffle(four)
        Mi, M0, M1, Mf = four
        u0 = next(P for P in M0 if P != Dp); ui = next(P for P in Mi if P != Dp)
        al = next(a for a in range(1, p) if norm(tuple((u0[j] + a*ui[j]) % p for j in range(3)), p) in M1)
        Tinv = [[u0[i], al*ui[i] % p, Dp[i]] for i in range(3)]          # columns: T^-1 e1 = u0, T^-1 e2 = al ui, T^-1 e3 = D
        a, b, c = rnd.randrange(p), rnd.randrange(p), rnd.randrange(1, p)
        Hm = [[1, 0, 0], [0, 1, 0], [a, b, c]]; T0 = inv3(Tinv, p)
        T = [[sum(Hm[i][q]*T0[q][j] for q in range(3)) % p for j in range(3)] for i in range(3)]
        TS = {apply(T, P, p) for P in S}; xs = [P in TS for P in pts]
        assert apply(T, Dp, p) == (0, 0, 1) and (0, 0, 1) not in TS
        Zi = tuple(sorted(P[2] for P in TS if P[0] == 0)); Z0 = tuple(sorted(P[2] for P in TS if P[0] == 1 and P[1] == 0))
        Z1 = tuple(sorted(P[2] for P in TS if P[0] == 1 and P[1] == 1))
        q = apply(T, next(P for P in Mf if P != Dp), p); lam = q[1] * pow(q[0], p - 2, p) % p
        assert len(Zi) == len(Z0) == len(Z1) == 4 and lam not in (0, 1)
        fr = (lam, set(Zi), set(Z0), set(Z1))
        kw = dict(t3=t3, v4min=v4min, D=D, tan=tan, stypes=sty, notypes=oty, frame4=fr, t2=t2, cnt=cntx)
        assert satisfied(build(p, k, s, t4, **kw)[2], xs), kw
        assert satisfied(build(p, k, s, t4, **dict(kw, frame4=fr[:3] + (None,), cnt=None))[2], xs)
        other = lambda Z: set(sorted(Z)[1:]) | {next(z for z in range(p) if z not in Z)}
        rej = [dict(kw, frame4=(next(m for m in range(2, p) if m != lam),) + fr[1:]), dict(kw, frame4=(lam, other(Zi), fr[2], fr[3])),
               dict(kw, frame4=(lam, fr[1], other(Z0), fr[3])), dict(kw, frame4=(lam, fr[1], fr[2], other(Z1))), dict(kw, t2=t2 + 1), dict(kw, t2=t2 - 1)]
        rej += [dict(kw, cnt={**cntx, key: (lo + 1, hi + 1)}) for key, (lo, hi) in cntx.items() if lo > 0][:3]
        rej += [dict(kw, cnt={**cntx, key: (lo - 1, hi - 1)}) for key, (lo, hi) in cntx.items() if lo > 0][:3]
        for bb in rej: assert not satisfied(build(p, k, s, t4, **bb)[2], xs), bb
        n += 1
    print(f'  {n} frame-D normalisations accepted with exact parameters; every tightened parameter rejected')

if __name__ == '__main__':
    same_as_724()
    for f in ['q7_cap4.txt', 'test_sets/q7_cap4_k5_s17.txt', 'test_sets/q7_cap4_k6_s19.txt', 'test_sets/q7_cap4_k6_s20.txt']:
        run(7, f)
    run_frameD(7, 'test_sets/q7_cap4_k6_s20.txt')
    print('all tests passed')
