"""Deepen (A2'), improved transversal Prop O at C = 5, 6 (see deepen_transversal.py for the construction).
Changes: (i) a greedy transversal (E-option if it fits, else a fitting fallback) is used as lower bound
and CP-SAT hint; (ii) besides random g, for odd r we use F_3-rational data: T3 = graphs of x^3 and -x^3,
E: y^2 = x^3 + x (-1 is a non-square for odd r, so (0:1:0) is a bijective centre), t = (1,1,1), and all
g in PGL(3,3) with g t = (0:1:0) are ranked by the number of over-cap lines of the all-E transversal.
Usage: nice -n 19 python3 deepen_transversal2.py r C TL K NRAND NF3"""
import itertools
import random
import sys
import time

import numpy as np
from ortools.sat.python import cp_model

from w54 import *

rng = random.Random(7)


def setup(r):
    F = GF(3, r)
    q = F.q
    P = PlaneQ(F)
    CO = all_coords(P)
    two = 2  # the constant -1 of F_3 in the base-3 digit encoding
    assert int(F.add[two, 1]) == 0
    T = {(0, 1, 0)}
    for x in range(q):
        fx = int(F.pw(x, 3))
        T.add(P.norm((1, x, fx)))
        T.add(P.norm((1, x, int(F.mul[two, fx]))))
    Tidx = P.index(P.normv(np.array(sorted(T), dtype=np.int64)))
    E = weierstrass_points(P, CO, 0, 1, 0)       # y^2 = x^3 + x
    return F, P, CO, Tidx, E


def transversal(P, CO, F, Tidx, t, E, Es, O, g, C, K, TL, sec, want_cp=True):
    gT = apply_idx(P, CO, g, Tidx)
    gTs = set(int(x) for x in gT) - {O}
    B = loads_idx(P, np.array(sorted(gTs)), CO)
    img = apply_idx(P, CO, g, sec)
    J = cross_index(P, np.repeat(CO[O][None, :], len(img), axis=0), CO[img])
    Ofix = set(int(l) for l in P.lines_through(tuple(CO[O])))
    opts = []
    for j in J:
        pts = [int(x) for x in P.lines_through(tuple(CO[int(j)])) if int(x) != O]
        eo = [x for x in pts if x in Es]
        no = rng.sample([x for x in pts if x not in Es], K)
        opts.append([(x, 1) for x in eo] + [(x, 0) for x in no])
    DE = [o[0][0] for o in opts if o and o[0][1] == 1]
    LD = loads_idx(P, np.array(DE), CO) if DE else np.zeros(P.N, dtype=np.int32)
    bad = int(np.sum(B + LD > C))
    if not want_cp:
        return bad, None
    lines_of = {}
    def lo(x):
        if x not in lines_of:
            lines_of[x] = [int(l) for l in P.lines_through(tuple(CO[x])) if int(l) not in Ofix]
        return lines_of[x]
    # greedy
    cur = B.copy()
    choice = []
    order = list(range(len(opts)))
    rng.shuffle(order)
    gsel = {}
    for mi in order:
        o = opts[mi]
        pick = None
        for idx, (x, isE) in enumerate(o):
            if all(cur[l] + 1 <= C for l in lo(x)):
                pick = idx
                break
        if pick is None:
            gsel = None
            break
        gsel[mi] = pick
        for l in lo(o[pick][0]):
            cur[l] += 1
    gy = None if gsel is None else sum(opts[mi][gsel[mi]][1] for mi in gsel)
    m = cp_model.CpModel()
    X = []
    online = {}
    for mi, o in enumerate(opts):
        vs = []
        for idx, (x, isE) in enumerate(o):
            v = m.NewBoolVar('')
            vs.append(v)
            if gsel is not None:
                m.AddHint(v, int(gsel[mi] == idx))
            for l in lo(x):
                online.setdefault(l, []).append(v)
        m.AddExactlyOne(vs)
        X.append(vs)
    for l, vs in online.items():
        cap = C - int(B[l])
        if len(vs) > cap:
            m.Add(sum(vs) <= cap)
    m.Maximize(sum(v for o, vs in zip(opts, X) for (x, isE), v in zip(o, vs) if isE))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = TL
    s.parameters.num_search_workers = 1
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return bad, (gy, None, None, s.StatusName(st), None)
    D = [x for o, vs in zip(opts, X) for (x, isE), v in zip(o, vs) if s.Value(v)]
    S = np.array(sorted(gTs | set(D)))
    L2 = loads_idx(P, S, CO)
    assert L2.min() >= 1 and L2.max() <= C
    nE, nE1, kd = ess_profile(P, CO, set(int(x) for x in S), L2, Es)
    y = sum(1 for x in D if x in Es)
    return bad, (gy, y, int(s.BestObjectiveBound()), s.StatusName(st), nE)


def main():
    r, C, TL, K, NR, NF = [int(a) if i != 2 else float(a) for i, a in enumerate(sys.argv[1:7])]
    F, P, CO, Tidx, E = setup(r)
    q = F.q
    Es = set(int(e) for e in E)
    L = loads_idx(P, Tidx, CO)
    t = int(P.index(P.normv(np.array([(1, 1, 1)])))[0])
    assert t in set(int(x) for x in Tidx)
    tans = tangent_lines(P, L, CO, t)
    sec = [int(next(x for x in P.lines_through(tuple(CO[M])) if x != t)) for M in tans]
    O = int(P.index(P.normv(np.array([(0, 1, 0)])))[0])
    cnt, a = centre_profile(P, CO, O, E)
    print('q=%d C=%d: T3(F3-rational) cap %d, k_t=%d, E: y^2=x^3+x |E|=%d a(O)=%s' % (q, C, L.max(), len(tans),
                                                                                    len(E), a))
    t0 = time.time()
    cand = []
    if NF:
        tv = (1, 1, 1)
        seen = set()
        for ent in itertools.product(range(3), repeat=9):
            g = [list(ent[0:3]), list(ent[3:6]), list(ent[6:9])]
            if mat_inv(F, g) is None:
                continue
            im = [sum(g[i][j] * tv[j] for j in range(3)) % 3 for i in range(3)]
            if im[0] != 0 or im[2] != 0 or im[1] == 0:
                continue
            key = tuple(ent) if ent[next(i for i in range(9) if ent[i])] == 1 else None
            if key is None or key in seen:
                continue
            seen.add(key)
            bad, _ = transversal(P, CO, F, Tidx, t, E, Es, O, g, C, K, TL, sec, want_cp=False)
            cand.append((bad, 'F3', g))
        cand.sort(key=lambda z: z[0])
        bads = [c[0] for c in cand]
        print('  F3-rational g: %d maps; over-cap lines of all-E transversal: min %d, median %d, max %d [%.0fs]' % (
            len(cand), min(bads), bads[len(bads) // 2], max(bads), time.time() - t0))
        cand = cand[:NF]
    for _ in range(NR):
        g = random_map(F, rng, tuple(int(c) for c in CO[t]), tuple(int(c) for c in CO[O]))
        cand.append((None, 'rand', g))
    for bad0, kind, g in cand:
        bad, res = transversal(P, CO, F, Tidx, t, E, Es, O, g, C, K, TL, sec)
        print('  %-4s g: over-cap lines (all-E) %d | greedy yield %s | CP-SAT yield %s bound %s %s | ess E in S\' %s'
              ' (k = %d, yield/q = %s) [%.0fs]' % (kind, bad, res[0], res[1], res[2], res[3], res[4], len(tans),
                                                  'n/a' if res[1] is None else '%.3f' % (res[1] / q),
                                                  time.time() - t0))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
