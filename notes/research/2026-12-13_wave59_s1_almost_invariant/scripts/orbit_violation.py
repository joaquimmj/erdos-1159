#!/usr/bin/env python3
"""Least load violation of H-invariant sets, H = H_{s,t}^{(e)} = <diag(a^s, a^t, 1)>, a = g^e.

For a point set X let V_C(X) = sum over ALL lines l of dist(|l cap X|, [1, C]).  A (1..C)-set S satisfies
|S symdiff X| >= V_C(X)/(q+1) (one point changes q+1 loads by 1).  So
   dmin(H, C) := min_{X H-invariant} V_C(X) / (q+1)
is a lower bound on the Hamming distance from the class of H-invariant sets to the class of (1..C)-sets
X ranges over unions of H-orbits of torus points and vertices (side points excluded: a (1..C)-set has at most
3C of them, so this changes distances by <= 3C; without this restriction a side line, V = q + 1 - C, wins).
(Theorem S2 predicts dmin >= delta0(C) q for p large in the Theorem-B range; at q = 3^r with t = 3 it is 0).
CP-SAT (1 worker) minimises V_C exactly over unions of H-orbits (OPTIMAL or best found + bound).
Output per instance: q s t e |H| #pt-orbits C status V bound dmin/q zero-generic-fraction(best X) |X|/q
Usage: python3 orbit_violation.py q "s,t;s,t" "e,e" "C,C" tlimit
"""
import sys, time
import numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, '.')
from ff import field

def setup(q):
    p, ADD, MUL = field(q)
    INV = np.zeros(q, dtype=np.int64)
    for a in range(1, q): INV[a] = int(np.where(MUL[a] == 1)[0][0])
    for g in range(2, q):
        x, k = g, 1
        while x != 1: x = MUL[x, g]; k += 1
        if k == q - 1: break
    POW = np.zeros(q - 1, dtype=np.int64); x = 1
    for k in range(q - 1): POW[k] = x; x = MUL[x, g]
    return ADD, MUL, INV, POW

def pid(q, x, y, z):  # normalised index: (x,y,1) -> x*q+y ; (1,y,0) -> q*q+y ; (0,1,0) -> q*q+q
    return x * q + y if z else (q * q + y if x else q * q + q)

TORUS_ONLY = True
VERTS = set()
def run(q, s, t, e, Cs, tl, out):
    ADD, MUL, INV, POW = setup(q)
    N = q * q + q + 1
    pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, y, 0) for y in range(q)] + [(0, 1, 0)]
    def normp(x, y, z):
        if z: i = INV[z]; return pid(q, MUL[x, i], MUL[y, i], 1)
        if x: i = INV[x]; return pid(q, 1, MUL[y, i], 0)
        return pid(q, 0, 1, 0)
    a = POW[e % (q - 1)]
    d = (POW[(s * e) % (q - 1)], POW[(t * e) % (q - 1)], 1)
    perm = np.array([normp(MUL[d[0], x], MUL[d[1], y], z) for (x, y, z) in pts])
    dl = (INV[d[0]], INV[d[1]], 1)
    lperm = np.array([normp(MUL[dl[0], x], MUL[dl[1], y], z) for (x, y, z) in pts])
    def orbits(pm):
        lab = -np.ones(N, dtype=np.int64); reps = []; sizes = []
        for i in range(N):
            if lab[i] < 0:
                k = len(reps); j = i; c = 0
                while lab[j] < 0: lab[j] = k; j = pm[j]; c += 1
                reps.append(i); sizes.append(c)
        return lab, reps, np.array(sizes)
    plab, preps, psz = orbits(perm)
    VERTS.clear(); VERTS.update({pid(q, 0, 0, 1), pid(q, 1, 0, 0), pid(q, 0, 1, 0)})
    llab, lreps, lsz = orbits(lperm)
    nP, nL = len(preps), len(lreps)
    # rows: line orbit rep -> counts per point orbit
    rows = []
    X = np.array([P[0] for P in pts]); Y = np.array([P[1] for P in pts]); Z = np.array([P[2] for P in pts])
    for li in lreps:
        u, v, w = pts[li]
        val = ADD[ADD[MUL[u, X], MUL[v, Y]], MUL[w, Z]]
        on = np.where(val == 0)[0]
        cnt = np.bincount(plab[on], minlength=nP)
        nz = np.nonzero(cnt)[0]
        rows.append((nz, cnt[nz]))
    generic = np.array([1 if (pts[li][0] and pts[li][1] and pts[li][2]) else 0 for li in lreps])
    for C in Cs:
        m = cp_model.CpModel()
        xv = [m.NewBoolVar('x%d' % i) for i in range(nP)]
        if TORUS_ONLY:   # forbid non-vertex side points (a (1..C)-set has <= 3C of them; memo Sec. 3)
            for i, r in enumerate(preps):
                x_, y_, z_ = pts[r]
                if not (x_ and y_ and z_) and r not in VERTS:
                    m.Add(xv[i] == 0)
        obj = []
        for k, (nz, cnt) in enumerate(rows):
            load = sum(int(c) * xv[i] for i, c in zip(nz, cnt))
            mx = int(cnt.sum())
            un = m.NewIntVar(0, 1, ''); ov = m.NewIntVar(0, max(0, mx - C), '')
            m.Add(load + un >= 1); m.Add(load - ov <= C)
            obj.append(int(lsz[k]) * (un + ov))
        m.Minimize(sum(obj))
        sol = cp_model.CpSolver(); sol.parameters.num_workers = 1; sol.parameters.max_time_in_seconds = tl
        st = sol.Solve(m)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            V = int(round(sol.ObjectiveValue())); bd = int(round(sol.BestObjectiveBound()))
            xs = np.array([sol.Value(v) for v in xv])
            loads = np.array([int((cnt * xs[nz]).sum()) for nz, cnt in rows])
            zg = (lsz * generic * (loads == 0)).sum() / max(1, (lsz * generic).sum())
            size = int((psz * xs).sum())
        else:
            V = bd = -1; zg = float('nan'); size = -1
        line = '%d %d %d %d %d %d C=%d %s V=%d bound=%d dmin/q>=%.4f zgen=%.4f |X|/q=%.2f' % (
            q, s, t, e, (q - 1) // e, nP, C, sol.StatusName(st), V, bd, bd / (q + 1) / q, zg, size / q)
        print(line, flush=True); out.write(line + '\n'); out.flush()

if __name__ == '__main__':
    q = int(sys.argv[1])
    sts = [tuple(map(int, z.split(','))) for z in sys.argv[2].split(';')]
    es = list(map(int, sys.argv[3].split(','))); Cs = list(map(int, sys.argv[4].split(',')))
    tl = float(sys.argv[5])
    with open('../out/orbit_violation_torus_q%d.txt' % q, 'a') as out:
        for (s, t) in sts:
            for e in es:
                if (q - 1) % e == 0:
                    run(q, s, t, e, Cs, tl, out)
