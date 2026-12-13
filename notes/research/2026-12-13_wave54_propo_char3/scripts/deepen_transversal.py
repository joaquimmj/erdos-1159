"""Deepen (A2): 'transversal Prop O'.  Prop O_gen adds all of E(F_q) (cost +3).  It suffices to add ONE point
d_M on each tangent image gM (M a tangent of T at t, g t = O):  S' = (gT minus O) u D.
Then every d_M lies on the tangent gM of S' (gM n gT = {O}), so all of D is essential, and the yield is
|D n E(F_q)|.  Loads: lines through O are <= 4 (cap of T); a line L not through O has load B(L) + |L n D|,
B(L) = |L n gT minus O|.  For C in {4,5,6} we choose D by CP-SAT: for each M either an E-point of gM
(yield 1) or one of K fallback points of gM off E (yield 0), subject to B(L) + |L n D| <= C on every line;
maximise the yield.  T = char-3 two-graph T3 (cap 4, Lemma T3: q/3 tangents at t).
Usage: [CS=6 CURVES=SSbij] nice -n 19 python3 deepen_transversal.py r G TL K   (G random g per curve, TL s per CP-SAT)"""
import random
import sys
import os
import time

import numpy as np
from ortools.sat.python import cp_model

from w54 import *
from deepen_cpsat import curves

rng = random.Random(99)


def main():
    r, G, TL, K = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    F = GF(3, r)
    q = F.q
    P0, T, nu = SA_family(F, 1)
    P = PlaneQ(F)
    CO = all_coords(P)
    Tidx = P.index(P.normv(np.array(T, dtype=np.int64)))
    L = loads_idx(P, Tidx, CO)
    kk = {int(t): int(np.sum(L[P.lines_through(tuple(CO[t]))] == 1)) for t in Tidx}
    t = max(kk, key=lambda s: kk[s])
    tans = tangent_lines(P, L, CO, t)
    sec = [int(next(x for x in P.lines_through(tuple(CO[M])) if x != t)) for M in tans]
    k = len(tans)
    print('q=%d T3 |T|=%d cap %d, t with k=%d tangents (q/3=%d)' % (q, len(T), L.max(), k, q // 3))
    CS = [int(c) for c in os.environ.get('CS', '4,5,6').split(',')]
    for name, a2, a4, a6 in [c for c in curves(F) if c[0] in os.environ.get('CURVES', 'SSbij,SSsq,ord').split(',')]:
        E = weierstrass_points(P, CO, a2, a4, a6)
        Es = set(int(e) for e in E)
        if name == 'SSbij':
            O = int(P.index(P.normv(np.array([(0, 1, 0)])))[0])
        else:
            outs = [i for i in rng.sample(range(P.N), min(P.N - len(Es), 400) + len(Es)) if i not in Es][:400]
            a0, a1 = a0_all(P, CO, E, outs)
            O = outs[int(np.argmax(a1 * 1000 - a0))]
        cnt, a = centre_profile(P, CO, O, E)
        res = {4: [], 5: [], 6: [], 7: []}
        bad0 = {5: [], 6: []}
        t0 = time.time()
        for gi in range(G):
            g = random_map(F, rng, tuple(int(c) for c in CO[t]), tuple(int(c) for c in CO[O]))
            gT = apply_idx(P, CO, g, Tidx)
            gTs = set(int(x) for x in gT) - {O}
            B = loads_idx(P, np.array(sorted(gTs)), CO)
            img = apply_idx(P, CO, g, sec)
            J = cross_index(P, np.repeat(CO[O][None, :], len(img), axis=0), CO[img])
            Ofix = set(int(l) for l in P.lines_through(tuple(CO[O])))
            opts = []          # per M: list of (point, isE)
            for j in J:
                pts = [int(x) for x in P.lines_through(tuple(CO[int(j)])) if int(x) != O]
                eo = [x for x in pts if x in Es]
                no = rng.sample([x for x in pts if x not in Es], K)
                opts.append([(x, 1) for x in eo] + [(x, 0) for x in no])
            # all-E baseline (one E point per M where possible): count violating lines
            DE = [o[0][0] for o in opts if o and o[0][1] == 1]
            LD = loads_idx(P, np.array(DE), CO) if DE else np.zeros(P.N, dtype=np.int32)
            for C in (5, 6):
                bad0[C].append(int(np.sum(B + LD > C)))
            # line -> option vars
            for C in CS:
                m = cp_model.CpModel()
                X = []
                online = {}
                for mi, o in enumerate(opts):
                    vs = []
                    for (x, isE) in o:
                        v = m.NewBoolVar('')
                        vs.append((v, isE))
                        for l in P.lines_through(tuple(CO[x])):
                            l = int(l)
                            if l in Ofix:
                                continue
                            online.setdefault(l, []).append(v)
                    m.AddExactlyOne([v for v, _ in vs])
                    X.append(vs)
                for l, vs in online.items():
                    cap = C - int(B[l])
                    if len(vs) > cap:
                        if cap < 0:
                            raise RuntimeError('base load exceeds C')
                        m.Add(sum(vs) <= cap)
                m.Maximize(sum(v for vs in X for v, isE in vs if isE))
                s = cp_model.CpSolver()
                s.parameters.max_time_in_seconds = TL
                s.parameters.num_search_workers = 1
                st = s.Solve(m)
                if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                    res[C].append((None, None, s.StatusName(st)))
                    continue
                D = [x for o, vs in zip(opts, X) for (x, isE), (v, _) in zip(o, vs) if s.Value(v)]
                S = np.array(sorted(gTs | set(D)))
                L2 = loads_idx(P, S, CO)
                assert L2.min() >= 1 and L2.max() <= C
                nE, nE1, kd = ess_profile(P, CO, set(int(x) for x in S), L2, Es)
                y = sum(1 for x in D if x in Es)
                assert nE >= y
                res[C].append((y, int(s.BestObjectiveBound()), s.StatusName(st)[0], nE))
        print('  %-5s |E|=%d a(O)=%s G=%d [%.0fs]' % (name, len(E), a, G, time.time() - t0))
        print('     all-E transversal: lines over cap, C=5: %s ; C=6: %s' % (
            sorted(bad0[5]), sorted(bad0[6])))
        for C in CS:
            ys = [x for x in res[C] if x[0] is not None]
            best = max(ys, key=lambda z: z[0]) if ys else None
            print('     C=%d: yield per g (value/bound/status) %s ; best yield %s (%.3fq), ess E in S\' %s' % (
                C, ' '.join('%d/%d%s' % (z[0], z[1], z[2]) for z in ys), best and best[0],
                (best[0] / q) if best else 0, best and best[3]))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
