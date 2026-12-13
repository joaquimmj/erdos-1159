"""Skew-window data for deepen2.md.
For q in a list and cap C: simulated annealing minimising (#skew lines + w * total overload) over subsets of PG(2,q);
keeps every cap-feasible set met (loads <= C).  For each kept set: skew count s, size, and symmetry statistics
  ov_T  = max over nontrivial diagonal collineations g of |S cap gS| / |S|       (full split torus, (q-1)^2 - 1 elements)
  ov_R  = max over 3000 random PGL(3,q) elements of |S cap gS| / |S|
  rnd   = |S| / N  (random level)
  stabT = number of diagonal g (incl. 1) with gS = S
Run from this directory:  python3 window.py  > ../out_deepen2/window.txt
"""
import sys, math, random
import numpy as np
from ff import Plane

def anneal(P, C, iters, T0, T1, w, rng, init_density):
    N = P.N; q = P.q
    x = (rng.random(N) < init_density).astype(np.int64)
    L = np.array([x[l].sum() for l in P.inc])
    pl = P.ptlines
    def cost_line(v): return (1 if v == 0 else 0) + w * max(v - C, 0)
    cur = sum(cost_line(v) for v in L)
    feas = {}
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        i = int(rng.integers(N))
        d = 1 - 2 * x[i]
        dc = 0
        for li in pl[i]:
            v = L[li]; dc += cost_line(v + d) - cost_line(v)
        if dc <= 0 or rng.random() < math.exp(-dc / T):
            x[i] += d
            for li in pl[i]: L[li] += d
            cur += dc
            if L.max() <= C:
                s = int((L == 0).sum())
                key = (s, int(x.sum()))
                if key not in feas and (len(feas) < 400):
                    feas[key] = np.flatnonzero(x).copy()
    # final repair: delete points lying on the most overloaded lines until the cap holds
    while L.max() > C:
        S = np.flatnonzero(x)
        bad = [sum(1 for li in pl[i] if L[li] > C) for i in S]
        i = S[int(np.argmax(bad))]
        x[i] = 0
        for li in pl[i]: L[li] -= 1
    key = (int((L == 0).sum()), int(x.sum()))
    feas.setdefault(key, np.flatnonzero(x).copy())
    return feas

def sym_stats(P, S, diag_perms, rand_perms):
    N = P.N
    v = np.zeros(N, dtype=bool); v[S] = True
    n = len(S)
    best_T = 0; stab = 1
    for g in diag_perms:
        o = int((v & v[g]).sum())
        if o == n: stab += 1
        else: best_T = max(best_T, o)
    best_R = max(int((v & v[g]).sum()) for g in rand_perms)
    return best_T / n, best_R / n, stab

def rand_pgl_perms(P, k, rng):
    q = P.q; M = P.MUL; A = P.ADD
    out = []
    pts = P.pts
    while len(out) < k:
        G = rng.integers(0, q, (3, 3))
        # apply; check invertible by checking image size
        img = []
        ok = True
        for (x, y, z) in pts:
            r = []
            for row in range(3):
                a, b, c = G[row]
                r.append(int(A[A[M[a, x], M[b, y]], M[c, z]]))
            if r == [0, 0, 0]: ok = False; break
            img.append(P.pidx[P.norm(tuple(r))])
        if not ok or len(set(img)) < P.N: continue
        g = np.array(img)
        if (g == np.arange(P.N)).all(): continue
        out.append(g)
    return out

def main():
    rng = np.random.default_rng(20261213)
    jobs = [(7, 3), (11, 3), (13, 3), (9, 3), (13, 4), (17, 4), (19, 4), (23, 4), (27, 3), (27, 4)]
    if len(sys.argv) > 1:
        jobs = [tuple(map(int, a.split(','))) for a in sys.argv[1:]]
    for q, C in jobs:
        P = Plane(q); N = P.N
        diag = []
        for a in range(1, q):
            for b in range(1, q):
                if a == 1 and b == 1: continue
                diag.append(P.diag_perm([a, b, 1]))
        rp = rand_pgl_perms(P, 3000 if q <= 19 else 1500, rng)
        pool = {}
        runs = 12 if q <= 13 else 8
        for r in range(runs):
            dens = C * 0.55 / (q + 1)
            feas = anneal(P, C, iters=60000 if q <= 13 else 120000, T0=2.0, T1=0.05, w=3,
                          rng=rng, init_density=dens)
            pool.update(feas)
        keys = sorted(pool)
        smin = keys[0][0]
        print(f"# q={q} C={C} N={N}  min skew found = {smin}  (feasible sets kept: {len(keys)})")
        print("#   s   |S|   s/N     ov_T   ov_R   rnd=|S|/N  stabT")
        # report: the best 6 by s, and 6 spread over larger s
        sel = keys[:6]
        rest = keys[6:]
        if rest:
            idx = np.linspace(0, len(rest) - 1, min(6, len(rest))).astype(int)
            sel += [rest[i] for i in idx]
        rows = []
        for k in sel:
            S = pool[k]
            oT, oR, st = sym_stats(P, S, diag, rp)
            rows.append((k[0], k[1], oT, oR, st))
            print(f"  {k[0]:4d} {k[1]:4d} {k[0]/N:6.3f}  {oT:6.3f} {oR:6.3f}  {k[1]/N:6.3f}    {st}")
        sys.stdout.flush()

if __name__ == '__main__':
    main()
