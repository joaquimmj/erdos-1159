# Greedy covering of a point set S of PG(2,q) by curves of degree D (D = 2, 3), found by random
# (n-1)-point interpolation (n = number of degree-D monomials), batched Gaussian elimination over GF(q)
# with lookup tables (works for prime q and q = 9, 27 via pg.py).  For each greedy step the best curve
# found among `samples` random fits is removed; the output is the cumulative covered count.
# Detection: a curve holding a fraction f of the remaining points is hit with probability ~ f^(n-1)
# per sample (printed as the "detect50"/"detect25" expected-hit numbers).
import sys, json, numpy as np
from pg import PG, read_coords

def monomials(D):
    return [(i, j, D - i - j) for i in range(D + 1) for j in range(D + 1 - i)]

class Fit:
    def __init__(self, G):
        self.G = G; F = G.F; self.F = F
        self.add, self.mul, self.neg, self.inv = F.add, F.mul, F.neg, F.inv
    def power(self, a, e):
        r = np.ones_like(a)
        for _ in range(e):
            r = self.mul[r, a]
        return r
    def monmat(self, pts, D):
        X = self.G.P[pts]
        cols = []
        for (i, j, k) in monomials(D):
            c = self.mul[self.mul[self.power(X[:, 0], i), self.power(X[:, 1], j)], self.power(X[:, 2], k)]
            cols.append(c)
        return np.stack(cols, 1)
    def nullvecs(self, A):
        # A: B x m x n (m = n-1). Returns (ok mask, B x n null vectors) for rank m systems.
        add, mul, neg, inv = self.add, self.mul, self.neg, self.inv
        A = A.copy(); B, m, n = A.shape
        row = np.zeros(B, int); piv = -np.ones((B, m), int); ar = np.arange(B)
        for col in range(n):
            idx = np.arange(m)[None, :]
            cand = (A[:, :, col] != 0) & (idx >= row[:, None])
            has = cand.any(1) & (row < m)
            if not has.any():
                continue
            pr = np.argmax(cand, 1)
            b = ar[has]; r0 = row[has]; r1 = pr[has]
            tmp = A[b, r0].copy(); A[b, r0] = A[b, r1]; A[b, r1] = tmp
            iv = inv[A[b, r0, col]]
            A[b, r0] = mul[iv[:, None], A[b, r0]]
            for i in range(m):
                sel = (r0 != i)
                bb = b[sel]; rr = r0[sel]
                c = A[bb, i, col]
                A[bb, i] = add[A[bb, i], neg[mul[c[:, None], A[bb, rr]]]]
            piv[b, r0] = col
            row[has] += 1
        ok = row == m
        V = np.zeros((B, n), int)
        for bi in np.nonzero(ok)[0]:
            pc = list(piv[bi]); free = [c for c in range(n) if c not in pc][0]
            V[bi, free] = 1
            for i, c in enumerate(pc):
                V[bi, c] = neg[A[bi, i, free]]
        return ok, V
    def evaluate(self, M, V):
        acc = np.zeros((V.shape[0], M.shape[0]), int)
        for j in range(M.shape[1]):
            acc = self.add[acc, self.mul[V[:, j][:, None], M[None, :, j]]]
        return acc == 0

def best_curve(fit, pts, D, samples, rng, batch=1000):
    M = fit.monmat(pts, D); n = M.shape[1]; s = len(pts)
    best = (0, None)
    if s < n - 1:
        return s, np.ones(s, bool)
    for _ in range(max(1, samples // batch)):
        sub = np.array([rng.choice(s, n - 1, replace=False) for _ in range(batch)])
        ok, V = fit.nullvecs(M[sub])
        if not ok.any():
            continue
        Z = fit.evaluate(M, V[ok]); cnt = Z.sum(1); i = int(np.argmax(cnt))
        if cnt[i] > best[0]:
            best = (int(cnt[i]), Z[i])
    return best

def cover(G, S, D, steps, samples, seed=1):
    fit = Fit(G); rng = np.random.default_rng(seed)
    pts = np.array(sorted(S)); out = []; tot = 0
    for _ in range(steps):
        if len(pts) == 0:
            out.append(tot); continue
        c, mask = best_curve(fit, pts, D, samples, rng)
        tot += c; out.append(tot); pts = pts[~mask]
    return out

def loads_max(G, S):
    return int(G.loads(S).max()), int(G.loads(S).min())

if __name__ == '__main__':
    # usage: curvecover.py q label path|json:<file>:<idx>|random:<size>  [samples]
    q = int(sys.argv[1]); label = sys.argv[2]; src = sys.argv[3]
    samples = int(sys.argv[4]) if len(sys.argv) > 4 else 20000
    G = PG(q)
    if src.startswith('json:'):
        _, f, i = src.split(':'); S = json.load(open(f))[int(i)]
    elif src.startswith('random:'):
        n = int(src.split(':')[1]); S = list(np.random.default_rng(7).choice(G.N, n, replace=False))
    else:
        S = read_coords(src, G)
    s = len(S); mx, mn = loads_max(G, S)
    c2 = cover(G, S, 2, 3, samples // 2); c3 = cover(G, S, 3, 3, samples)
    f = lambda v: '/'.join(str(x) for x in v)
    print(f"{label:28s} q={q:4d} s={s:5d} loads[{mn},{mx}]  conics(1/2/3)={f(c2):12s} frac1={c2[0]/s:.3f}  "
          f"cubics(1/2/3)={f(c3):12s} frac1={c3[0]/s:.3f} frac2={c3[1]/s:.3f}", flush=True)
