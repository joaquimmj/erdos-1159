"""Insufficiency family (Theorem C): T = TG u (TG + (0,1)) in PG(2,3^r), TG = {(x,x^3)} u {(x,nu x^3)} u {one
ideal point}.  Claim: (1..8)-set, |T| = 4q-3, and every point V has h_4(V) >= (q-6)/5 (Lemma F).
Checker A' on all points; checker B (projection) on all points for q <= 81, on 600 random points + argmin else.
Also runs Theorem A/B checks (check_thmB.check) on TG itself."""
import sys, math
import numpy as np
from hpl import Plane, loads_A
from hcount import h_counts
from check_thmB import check, profile_at

rng = np.random.default_rng(5)
for q in map(int, sys.argv[1:]):
    PL = Plane(q); F = PL.F
    cube = F.frob
    found = None
    for nu in range(2, q):
        aff = [(x, int(cube[x]), 1) for x in range(q)] + [(x, int(F.mul[nu, cube[x]]), 1) for x in range(q)]
        for m in range(q):
            TG = np.unique(PL.norm_first(np.array(aff + [(1, m, 0)])))
            ld = loads_A(PL, TG)
            if ld.min() >= 1 and ld.max() <= 4:
                found = (nu, m, aff); break
        if found:
            break
    nu, m, aff = found
    sh = [(x, int(F.add[y, 1]), 1) for (x, y, _) in aff]
    T = np.unique(PL.norm_first(np.array(aff + sh + [(1, m, 0)])))
    ld, cnt = h_counts(PL, T, 9)
    C = int(ld.max()); s = len(T)
    inS = np.zeros(PL.N, bool); inS[T] = True
    h4 = cnt[4]
    floor = math.ceil((q - 6) / 5)
    pts = np.arange(PL.N) if q <= 81 else np.unique(np.concatenate([rng.choice(PL.N, 600, replace=False), [int(np.argmin(h4))]]))
    okB = all(((profile_at(PL, T, w) >= 4).sum() == h4[w]) and profile_at(PL, T, w).max() <= C and profile_at(PL, T, w).min() >= 1 for w in pts)
    print(f'q={q} nu={nu} ideal=(1:{m}:0)  T: C={C} min load={ld.min()} s={s} (4q-3={4*q-3})  min_V h4={h4.min()} '
          f'(out {h4[~inS].min()}, in {h4[inS].min()})  floor (q-6)/5 -> {floor}  min h4/q={h4.min()/q:.3f}  B={okB}', flush=True)
    r = check(PL, np.unique(PL.norm_first(np.array(aff + [(1, m, 0)]))), f'TG q={q}')
    print('   TG:', r, flush=True)
