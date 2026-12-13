# Structure detectors for a (1..C)-set S in PG(2,q):
#  kappa   : pencil concentration (max # lines through one point with equal load), on S / off S
#  tau,rho : char-3 only. Every collinear triple of S spans a unique Baer-type subline PG(1,3); its 4th point d
#            is the "F_3-direction" of the triple.  T(l) = # triples with d on l; rho = max_l T(l) / tau.
#            A triple is an affine F_3-line in the chart with line at infinity l iff d lies on l.
#  adim    : in the 3 best charts (largest T), the max dimension of an affine F_3-subspace of AG(2,q) = F_3^(2r)
#            contained in S, and cov2 = # points of S lying on some contained affine F_3-subspace of dim >= 2.
#  conic / cubic / cov2cub : richest conic (pencils through 4 sampled points), richest cubic (pencils through
#            8 sampled points), and share of S covered by 2 greedily chosen cubics; equal sample budgets.
import itertools, random, numpy as np
from pg3 import PG
from subsp import max_subspace

def kappa(G, S):
    x = np.zeros(G.N, bool); x[list(S)] = True
    ld = G.loads(S); LP = ld[G.pl]; best = {True: 0, False: 0}
    for j in range(ld.max() + 1):
        c = (LP == j).sum(1)
        for k in (True, False):
            m = c[x == k].max() if (x == k).any() else 0
            best[k] = max(best[k], int(m))
    return best[True], best[False]

def harmonic(F, t1, t2, t3):
    """4th point of the PG(1,3)-subline through parameters t1,t2,t3 (char 3; -1 = infinity)."""
    a, m, inv, sub = F.add, F.mul, F.inv, F.sub
    two = 2
    if t1 == -1: return int(sub[m[two, t2], t3])
    if t2 == -1: return int(sub[m[two, t1], t3])
    if t3 == -1: return int(m[a[t1, t2], inv[two]])
    num = sub[m[a[t1, t2], t3], m[two, m[t1, t2]]]
    den = sub[m[two, t3], a[t1, t2]]
    if den == 0: return -1
    return int(m[num, inv[den]])

def triple_dirs(G, S):
    F = G.F; Sset = set(S); mult = np.zeros(G.N, dtype=np.int64); tau = 0
    ld = G.loads(S)
    for L in np.nonzero(ld >= 3)[0]:
        pts = G.lines[L]; A, B = G.pts[pts[0]], G.pts[pts[1]]
        par = {}; inv_par = {}
        for t in range(G.q):
            v = [int(F.add[A[i], F.mul[t, B[i]]]) for i in range(3)]
            P = G.idx[G.norm(v)]; par[P] = t; inv_par[t] = P
        par[int(pts[1])] = -1; inv_par[-1] = int(pts[1])
        on = [int(P) for P in pts if int(P) in Sset]
        for a_, b_, c_ in itertools.combinations(on, 3):
            d = harmonic(F, par[a_], par[b_], par[c_]); mult[inv_par[d]] += 1; tau += 1
    T = mult[G.lines].sum(1)
    return tau, T

def chart_coords(G, L, S):
    F = G.F; u = G.pts[L]; onl = set(map(int, G.lines[L]))
    B1, B2 = G.pts[G.lines[L][0]], G.pts[G.lines[L][1]]
    O = next(i for i in range(G.N) if i not in onl); Ov = G.pts[O]
    dot = lambda v: int(F.add[F.add[F.mul[u[0], v[0]], F.mul[u[1], v[1]]], F.mul[u[2], v[2]]])
    uO = dot(Ov)
    # choose two coordinates where (B1,B2) restricted is invertible
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        det = int(F.sub[F.mul[B1[i], B2[j]], F.mul[B2[i], B1[j]]])
        if det: break
    idet = int(F.inv[det]); out = {}
    for P in S:
        if P in onl: continue
        v = G.pts[P]; sc = int(F.mul[uO, F.inv[dot(v)]])
        w = [int(F.sub[F.mul[sc, v[k]], Ov[k]]) for k in range(3)]
        x = int(F.mul[idet, F.sub[F.mul[w[i], B2[j]], F.mul[B2[i], w[j]]]])
        y = int(F.mul[idet, F.sub[F.mul[B1[i], w[j]], F.mul[w[i], B1[j]]]])
        out[P] = tuple(F.vec[x]) + tuple(F.vec[y])
    return out

def max_subspace_slow(coords):
    """max dim of an affine F_3-subspace inside the point set; points covered by pieces of dim >= 2."""
    pts = list(coords.items()); n = len(pts[0][1]) if pts else 0
    enc = lambda v: sum(int(c) * 3 ** k for k, c in enumerate(v))
    codes = {enc(v): P for P, v in pts}; vecs = {enc(v): np.array(v) for P, v in pts}
    best = 0 if pts else -1; cov = set()
    for a_code, a in vecs.items():
        D = {enc((b - a) % 3) for b in vecs.values()}
        Ls = [c for c in D if c and enc((2 * np.array([(c // 3 ** k) % 3 for k in range(n)])) % 3) in D]
        if Ls: best = max(best, 1)
        V = {c: np.array([(c // 3 ** k) % 3 for k in range(n)]) for c in Ls}
        for v, w in itertools.combinations(Ls, 2):
            vv, ww = V[v], V[w]
            comb = [enc((i * vv + j * ww) % 3) for i in range(3) for j in range(3)]
            if len(set(comb)) == 9 and all(c in D for c in comb):
                best = max(best, 2)
                for c in comb: cov.add(codes[enc((a + np.array([(c // 3 ** k) % 3 for k in range(n)])) % 3)])
                for u_ in Ls:
                    uu = V[u_]
                    comb3 = [enc((i * vv + j * ww + k * uu) % 3) for i in range(3) for j in range(3) for k in range(3)]
                    if len(set(comb3)) == 27 and all(c in D for c in comb3):
                        best = max(best, 3)
    return best, len(cov)

class Curves:
    def __init__(self, G, D):
        self.G = G; F = G.F
        self.mons = [(i, j, D - i - j) for i in range(D + 1) for j in range(D + 1 - i)]
        P = G.pts; self.E = np.zeros((G.N, len(self.mons)), dtype=np.int64)
        pw = [[F.pw(a, e) for e in range(D + 1)] for a in range(G.q)]
        pw = np.array(pw)
        for k, (i, j, l) in enumerate(self.mons):
            self.E[:, k] = F.mul[F.mul[pw[P[:, 0], i], pw[P[:, 1], j]], pw[P[:, 2], l]]
    def nullspace(self, rows):
        F = self.G.F; A = [list(map(int, r)) for r in rows]; n = len(A[0]); piv = []; r = 0
        for c in range(n):
            pr = next((i for i in range(r, len(A)) if A[i][c]), None)
            if pr is None: continue
            A[r], A[pr] = A[pr], A[r]; iv = int(F.inv[A[r][c]]); A[r] = [int(F.mul[iv, t]) for t in A[r]]
            for i in range(len(A)):
                if i != r and A[i][c]:
                    f = A[i][c]; A[i] = [int(F.sub[A[i][k], F.mul[f, A[r][k]]]) for k in range(n)]
            piv.append(c); r += 1
            if r == len(A): break
        free = [c for c in range(n) if c not in piv]; basis = []
        for fc in free:
            v = [0] * n; v[fc] = 1
            for i, pc in enumerate(piv): v[pc] = int(F.neg[A[i][fc]])
            basis.append(v)
        return basis
    def evalf(self, v, idx):
        F = self.G.F; acc = np.zeros(len(idx), dtype=np.int64)
        for k, c in enumerate(v):
            if c: acc = F.add[acc, F.mul[c, self.E[idx, k]]]
        return acc
    def best(self, S, samples, rng):
        """richest curve of degree D found through pencils spanned by (dim-1)-1 sampled points."""
        S = list(S); k = len(self.mons) - 2; F = self.G.F; best = (0, None)
        if len(S) <= k: return len(S), set(S)
        Sarr = np.array(S)
        for _ in range(samples):
            T = rng.sample(S, k); B = self.nullspace(self.E[T])
            if len(B) != 2: continue
            f1 = self.evalf(B[0], Sarr); f2 = self.evalf(B[1], Sarr)
            base = (f1 == 0) & (f2 == 0)
            # member through P: f2(P) f1 - f1(P) f2 ; key = ratio f1/f2 (or inf)
            key = np.where(f2 != 0, F.mul[f1, F.inv[f2]], -1)
            key = np.where(base, -2, key)
            vals, cnt = np.unique(key[~base], return_counts=True)
            if len(cnt) == 0: continue
            i = int(np.argmax(cnt)); m = int(cnt[i]) + int(base.sum())
            if m > best[0]:
                best = (m, set(Sarr[base | (key == vals[i])].tolist()))
        return best

def analyze(G, S, rng, samples=1500, char3=True, charts=3):
    S = sorted(set(int(t) for t in S)); r = {}
    ld = G.loads(S); r['s'] = len(S); r['loads'] = np.bincount(ld, minlength=5).tolist()
    r['kap_on'], r['kap_off'] = kappa(G, S)
    tang = (ld == 1); r['noness'] = int(sum(1 for P in S if not tang[G.pl[P]].any()))
    if char3:
        tau, T = triple_dirs(G, S); r['tau'] = tau; r['Tmax'] = int(T.max()); r['rho'] = round(T.max() / max(tau, 1), 3)
        best = np.argsort(-T)[:charts]; ad, cv = -1, 0
        for L in best:
            d, c = max_subspace(chart_coords(G, int(L), S)); ad = max(ad, d); cv = max(cv, c)
        r['adim'] = ad; r['cov2'] = cv
    c2 = Curves(G, 2); c3 = Curves(G, 3)
    r['conic'] = c2.best(S, samples, rng)[0]
    m1, P1 = c3.best(S, samples, rng); rest = [P for P in S if P not in P1]
    m2, _ = c3.best(rest, samples, rng) if len(rest) > 8 else (len(rest), None)
    r['cubic'] = m1; r['cov2cub'] = round((m1 + m2) / len(S), 3)
    return r
