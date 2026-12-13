"""Attempt A3: transversal graphs inside a (1..C)-set and the Ball-Gacs index I(f).

For V notin S and a line l_inf through V, the other p lines through V ("columns") each meet S in 1..C points;
choosing one point per column gives the graph of a function f contained in S. Ball-Gacs (Europ. J. Combin.
30 (2009), preprint dated 19 Nov 2007, abstract and p. 1-2) define I(f) = min{ i+j : sum_x x^j f(x)^i != 0 }
(i >= 1), and their theorems need I(f) > 2 sqrt(p-1) - 7/4. I(f) >= n  <=>  sum_x x^j f(x)^i = 0 for all
i >= 1, j >= 0, i+j <= n-1 (n(n-1)/2 conditions). This script computes, by meet-in-the-middle, the exact
maximum of I(f) over all transversal graphs for sampled (V, l_inf), on prime witnesses and on q = 9, 27 sets.
Writes ../data/a3_transversal_I.json."""
import os, sys, json, math, random, itertools
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
import numpy as np


class Field:
    def __init__(self, q):
        G = common.plane(q)
        self.q = q; F = G.F
        self.add = F.add; self.mul = F.mul; self.neg = F.neg; self.inv = F.inv
        pw = np.zeros((q, 2 * q), dtype=np.int64)
        for x in range(q):
            v = 1
            for e in range(2 * q):
                pw[x, e] = v; v = int(F.mul[v, x])
        self.pw = pw


def coords(G, l, V):
    """affine chart with l -> z=0, V -> (0,1,0); returns map point index -> (a,b) or None (on l)."""
    F = G.F; P = G.P; q = G.q
    on_l = list(G.Lpts[l])
    other = next(i for i in on_l if i != V)
    e3 = next(i for i in range(G.N) if not G.I[l, i])
    # solve M y = P[i] with columns (P[other], P[V], P[e3]) by brute force over the field (q small)
    cols = [P[other], P[V], P[e3]]
    def lin(y):
        out = []
        for r in range(3):
            acc = 0
            for c in range(3):
                acc = int(F.add[acc, F.mul[y[c], cols[c][r]]])
            out.append(acc)
        return tuple(out)
    table = {}
    for y in itertools.product(range(q), repeat=3):
        if any(y):
            v = lin(y)
            table.setdefault(G.normalize(v), y)
    def chart(i):
        a, b, z = table[tuple(int(t) for t in P[i])]
        if z == 0:
            return None
        iz = int(F.inv[z])
        return int(F.mul[a, iz]), int(F.mul[b, iz])
    return chart


def max_I(Fd, opts, nmax):
    """opts: dict column a -> list of b. Exact max n (<= nmax) with all conditions i+j <= n-1 satisfiable."""
    q = Fd.q
    idx = [(i, m - i) for m in range(1, nmax) for i in range(1, m + 1)]   # (i, j), ordered by i+j
    K = len(idx)
    cols = sorted(opts)
    vec = {}
    for a in cols:
        for b in opts[a]:
            vec[(a, b)] = tuple(int(Fd.mul[Fd.pw[a, j], Fd.pw[b, i]]) for i, j in idx)
    def vadd(u, v):
        return tuple(int(Fd.add[x, y]) for x, y in zip(u, v))
    # split columns to balance products
    cols.sort(key=lambda a: len(opts[a]))
    L, R = [], []
    pl = pr = 1.0
    for a in reversed(cols):
        if pl <= pr:
            L.append(a); pl *= len(opts[a])
        else:
            R.append(a); pr *= len(opts[a])
    def enum(half):
        cur = [tuple([0] * K)]
        for a in half:
            cur = [vadd(u, vec[(a, b)]) for u in cur for b in opts[a]]
        return cur
    left = enum(L); right = enum(R)
    best = 1
    for n in range(2, nmax + 1):
        k = n * (n - 1) // 2
        need = set(tuple(int(Fd.neg[x]) for x in u[:k]) for u in right)
        if any(u[:k] in need for u in left):
            best = n
        else:
            break
    return best, pl * pr


def run(lab, q, S, nV=8, seed=1, budget=1e11):
    G = common.plane(q); Fd = Field(q)
    x = G.loads(S); Sset = set(S)
    rnd = random.Random(seed)
    outside = [i for i in range(G.N) if i not in Sset]
    inside = list(S)
    rnd.shuffle(outside); rnd.shuffle(inside)
    res = []
    cnt = {True: 0, False: 0}
    for V in outside + inside:
        inS = V in Sset
        if cnt[inS] >= nV:
            continue
        lines = [l for l in range(G.N) if G.I[l, V]]
        lines.sort(key=lambda l: -x[l])
        for l in lines[:2]:
            chart = coords(G, l, V)
            opts = defaultdict(list)
            for i in S:
                if i == V:
                    continue
                c = chart(i)
                if c is not None:
                    opts[c[0]].append(c[1])
            if len(opts) < q:
                continue        # V in S with a tangent column: no transversal graph
            prod = math.prod(len(v) for v in opts.values())
            if prod > budget:
                continue
            nmax = 2 * int(math.isqrt(q)) + 4
            b, pr = max_I(Fd, opts, nmax)
            res.append(dict(V=int(V), V_in_S=inS, l=int(l), log10_transversals=round(math.log10(prod), 2), maxI=b))
            cnt[inS] += 1
        if min(cnt.values()) >= nV:
            break
    return res


if __name__ == '__main__':
    out = {}
    for lab, q, S in common.witnesses(maxper=1):
        if q > 31:
            continue
        rows = run(lab, q, S)
        if not rows:
            continue
        thr = 2 * math.sqrt(q - 1) - 1.75
        mI = max(r['maxI'] for r in rows)
        mIo = max((r['maxI'] for r in rows if not r['V_in_S']), default=None)
        # heuristic random model: largest n with n(n-1)/2 * log10(q) <= log10(#transversals)
        heur = max(max(n for n in range(1, 60) if n * (n - 1) / 2 * math.log10(q) <= r['log10_transversals'] + 1e-9) for r in rows)
        out[lab] = dict(q=q, s=len(S), C=int(common.loads(q, S).max()), samples=rows, max_I=mI,
                        BG_threshold=round(thr, 2), random_model_max=heur, max_I_V_outside=mIo)
        print(lab, 'q', q, 's', len(S), 'samples', len(rows), 'max I(f): all', mI, 'V notin S', mIo,
              '| Ball-Gacs needs I >', round(thr, 2), '| random-model', heur,
              '| log10 #transversals range', min(r['log10_transversals'] for r in rows), max(r['log10_transversals'] for r in rows))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'a3_transversal_I.json'), 'w'), indent=1, default=int)
