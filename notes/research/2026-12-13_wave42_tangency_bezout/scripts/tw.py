"""W42 tangency-weighted Bezout count (gap R1 of W40 Prop U).

Setting (as in W40 s4 / Theorem A2*): a line l with V in S cap l, line-centred coordinates (W40 common.py), affine
part A of S, clean directions M (R_m notin S, loads n_m(c) in [1, C]); Z = dual points (c, m), m in M', n_m(c) >= 2
(the secants). H(X, Y) of total degree h vanishing on Z, H(X, m) != 0 on M'.  For Q = (x0, y0) in A the dual line
is t -> (y0 - x0 t, t); eta_Q(t) = H(y0 - x0 t, t).  Unweighted pair (Q, m): Q on a secant of slope m in M'.
Weighted pair: weight I = multiplicity of the root m of eta_Q = intersection multiplicity of the dual line of Q with
H at (c, m).  Per Q: sum of weights <= deg eta_Q <= h (centres, eta_Q == 0, counted with weight 1 as in A2*).

Per line this script computes, for H = random elements of the kernel at the least degree h0 = h_min(M'),
and for H chosen greedily inside that kernel to satisfy as many tangency conditions -x0 H_X(P) + H_Y(P) = 0
(P in Z, Q in A on the secant P) as possible:
  sum_m a_m (unweighted), sum_m a^w_m (weighted), T = excess, classification of the points of Z
  (singular / horizontal tangent (tangent point R_m) / tangent at a point of A / other), max_m a^w_m / (C h),
  the excess T_need that would be needed for a contradiction at h0, and a random-tangent baseline.
M' = all clean directions of the line, and separately the largest class {m : d_m = d0} (d_m = sum of eps).
Field arithmetic by tables (prime q, q = 9, 27); uses the W40 helpers read-only."""
import os, sys, json, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '2026-12-12_wave40_defect_ilp', 'scripts'))
import numpy as np
import common  # noqa: E402

OUT = os.path.join(HERE, '..', 'data')
W40D = os.path.join(HERE, '..', '..', '2026-12-12_wave40_defect_ilp', 'data')
W30D = os.path.join(HERE, '..', '..', '2026-12-12_wave30_closure', 'data')


class F:
    def __init__(self, q):
        Fd = common.Fld(q)
        self.q, self.p = q, Fd.p
        self.add, self.mul, self.sub, self.inv, self.neg = Fd.add, Fd.mul, Fd.sub, Fd.inv, Fd.neg
        self.pw = Fd.pw
        self.h = 1
        while self.p ** self.h < q:
            self.h += 1
        assert self.add[1, 1] == (2 % self.p)  # integers n*1 are encoded as n mod p

    def fsum(self, arr, axis=-1):
        arr = np.asarray(arr)
        if self.h == 1:
            return arr.sum(axis=axis) % self.p
        out = 0
        for i in range(self.h):
            d = (arr // self.p ** i) % self.p
            out = out + (d.sum(axis=axis) % self.p) * self.p ** i
        return out


def rref(K, M):
    M = M.copy() % K.q if K.h == 1 else M.copy()
    rows, cols = M.shape; r = 0; piv = []
    for c in range(cols):
        if r == rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        pr = r + nz[0]
        if pr != r:
            M[[r, pr]] = M[[pr, r]]
        M[r] = K.mul[K.inv[M[r, c]], M[r]]
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        if len(nz):
            M[nz] = K.sub[M[nz], K.mul[M[nz, c][:, None], M[r][None, :]]]
        piv.append(c); r += 1
    return M[:r], piv


def nullspace(K, M, ncols):
    if M.shape[0] == 0:
        return np.eye(ncols, dtype=np.int64)
    R, piv = rref(K, M)
    free = [c for c in range(ncols) if c not in set(piv)]
    B = np.zeros((len(free), ncols), dtype=np.int64)
    for i, f in enumerate(free):
        B[i, f] = 1
        for j, pc in enumerate(piv):
            B[i, pc] = K.neg[R[j, f]]
    return B


def monos(h):
    return [(a, b) for a in range(h + 1) for b in range(h + 1 - a)]


def evrow(K, mons, c, m):
    return np.array([K.mul[K.pw[c, a], K.pw[m, b]] for a, b in mons], dtype=np.int64)


def drows(K, mons, c, m):
    """rows of d/dX and d/dY evaluated at (c, m)."""
    dx = np.array([K.mul[a % K.p, K.mul[K.pw[c, a - 1], K.pw[m, b]]] if a else 0 for a, b in mons], dtype=np.int64)
    dy = np.array([K.mul[b % K.p, K.mul[K.pw[c, a], K.pw[m, b - 1]]] if b else 0 for a, b in mons], dtype=np.int64)
    return dx, dy


def dot(K, u, v):
    return int(K.fsum(K.mul[u, v]))


def comb(K, coeffs, B):
    """sum_i coeffs[i] * B[i]."""
    return K.fsum(K.mul[np.asarray(coeffs)[:, None], B], axis=0).astype(np.int64)


def polymul(K, A, Bp):
    out = np.zeros(len(A) + len(Bp) - 1, dtype=np.int64)
    for i, x in enumerate(A):
        if x:
            out[i:i + len(Bp)] = K.add[out[i:i + len(Bp)], K.mul[x, Bp]]
    return out


def eta(K, mons, H, x0, y0, h):
    """coefficients (low -> high) of eta_Q(t) = H(y0 - x0 t, t)."""
    lin = np.array([y0, K.neg[x0]], dtype=np.int64)
    Lp = [np.array([1], dtype=np.int64)]
    for a in range(h):
        Lp.append(polymul(K, Lp[-1], lin))
    out = np.zeros(h + 1, dtype=np.int64)
    for (a, b), cf in zip(mons, H):
        if cf:
            t = K.mul[cf, Lp[a]]
            out[b:b + len(t)] = K.add[out[b:b + len(t)], t]
    return out


def root_mult(K, P, m):
    """multiplicity of root m of polynomial P (low -> high); None if P == 0."""
    P = [int(x) for x in P]
    while P and P[-1] == 0:
        P.pop()
    if not P:
        return None
    k = 0
    while len(P) > 1:
        # synthetic division by (t - m), high -> low
        hi = P[::-1]; qd = [hi[0]]
        for x in hi[1:]:
            qd.append(int(K.add[x, K.mul[m, qd[-1]]]))
        rem = qd.pop()
        if rem != 0:
            break
        k += 1; P = qd[::-1]
    return k


def hpoly_x(K, mons, H, m, h):
    """coefficients in X (low -> high) of H(X, m)."""
    out = np.zeros(h + 1, dtype=np.int64)
    for (a, b), cf in zip(mons, H):
        if cf:
            out[a] = K.add[out[a], K.mul[cf, K.pw[m, b]]]
    return out


def analyse_H(K, mons, H, h, A, n, Mp, C, Zset):
    """weighted / unweighted loads and secant-point classification for one H."""
    q = K.q
    # H(X,m) nonzero on M'
    for m in Mp:
        if not hpoly_x(K, mons, H, m, h).any():
            return None
    a = {m: 0 for m in Mp}; aw = {m: 0 for m in Mp}
    centres = 0; Ihist = {}; cset = set()
    for (x0, y0) in A:
        cs = {m: int(K.sub[y0, K.mul[m, x0]]) for m in Mp}
        sec = [m for m in Mp if n[m][cs[m]] >= 2]
        if not sec:
            continue
        # fast path: value and first derivative of eta_Q at m
        need_full = False; Is = {}
        for m in sec:
            c = cs[m]
            dx, dy = drows(K, mons, c, m)
            d1 = int(K.sub[dot(K, dy, H), K.mul[x0, dot(K, dx, H)]])
            if d1 != 0:
                Is[m] = 1
            else:
                need_full = True; Is[m] = None
        if need_full:
            et = eta(K, mons, H, x0, y0, h)
            if not et.any():
                centres += 1; cset.add((x0, y0))
                for m in sec:
                    a[m] += 1; aw[m] += 1
                continue
            for m in sec:
                if Is[m] is None:
                    Is[m] = root_mult(K, et, m)
        for m in sec:
            a[m] += 1; aw[m] += Is[m]; Ihist[Is[m]] = Ihist.get(Is[m], 0) + 1
    # classification of secant points
    cls = {}
    Aset = set(A)
    for (c, m) in Zset:
        dx, dy = drows(K, mons, c, m)
        hx, hy = dot(K, dx, H), dot(K, dy, H)
        nP = int(n[m][c])
        if hx == 0 and hy == 0:
            kind = 'singular'
        elif hx == 0:
            kind = 'horizontal'
        else:
            x0 = int(K.mul[hy, K.inv[hx]]); y0 = int(K.add[c, K.mul[m, x0]])
            kind = ('tangent_centre' if (x0, y0) in cset else 'tangentA') if (x0, y0) in Aset else 'other'
        cls.setdefault(kind, {}); cls[kind][nP] = cls[kind].get(nP, 0) + 1
    # multiplicity of roots of H(X,m) (r_P), for sum n_P r_P <= C h check
    nr = {}
    for m in Mp:
        hx = hpoly_x(K, mons, H, m, h)
        nr[m] = sum(int(n[m][c]) * root_mult(K, hx, c) for c in range(q) if n[m][c] >= 2)
    budget = h * (len(A) - centres) + centres * len(Mp)
    assert sum(aw.values()) <= budget, 'weighted Bezout violated: bug'
    return dict(sa=sum(a.values()), saw=sum(aw.values()), centres=centres, budget=budget, Ihist=Ihist, cls=cls,
                max_aw_over_Ch=max(aw[m] / (C * h) for m in Mp), max_excess_m=max(aw[m] - a[m] for m in Mp),
                max_nr_over_Ch=max(nr[m] / (C * h) for m in Mp))


def worst_rhs(h, Asz, Mn):
    return max(h * (Asz - z) + z * Mn for z in range(0, h + 1))


def line_study(K, S, l, C, Mmode, rng, nrand=3, ngreedy=3):
    q = K.q
    G = common.plane(q)
    Sl = [x for x in S if G.I[l, x]]
    if not Sl:
        return None
    D = common.pencil_data(q, S, l, Sl[0], C)
    A = D['A']; n = D['n']
    M = [m for m in D['dirs'] if D['clean'][m]]
    k = C - 1
    if Mmode == 'all':
        Mp = M
    elif Mmode == 'allR':
        Mp = list(D['dirs'])  # every direction with R_m notin S (loads 0 or > C allowed; Bezout count unaffected)
    else:
        dm = {m: int(sum(((int(x) - 1) % k) for x in n[m])) for m in M}
        cl = {}
        for m in M:
            cl.setdefault(dm[m], []).append(m)
        d0, Mp = max(cl.items(), key=lambda kv: (len(kv[1]), -kv[0]))
    if len(Mp) < 3:
        return None
    Z = [(c, m) for m in Mp for c in range(q) if n[m][c] >= 2]
    sa = sum(int(n[m][c]) for (c, m) in Z)
    Asz = len(A)
    # least degree
    h0 = None
    hlo = max(sum(1 for (c, mm) in Z if mm == m) for m in Mp)
    for h in range(max(1, hlo), 2 * q):
        mons = monos(h)
        Mx = np.array([evrow(K, mons, c, m) for c, m in Z], dtype=np.int64)
        B = nullspace(K, Mx, len(mons))
        if len(B):
            # need some kernel element with H(X,m) != 0 for all m in M' (random check)
            ok = False
            for _ in range(5):
                H = comb(K, rng.integers(0, q, len(B)), B)
                if all(hpoly_x(K, mons, H, m, h).any() for m in Mp):
                    ok = True; break
            if ok:
                h0 = h; break
    if h0 is None:
        return None
    h = h0; mons = monos(h)
    # unweighted A2*-type need
    rhs = worst_rhs(h, Asz, len(Mp))
    T_need = rhs - sa + 1
    res = dict(l=int(l), w=D['w'], A=Asz, nM=len(Mp), nZ=len(Z), h0=h, dimK=int(len(B)), sum_a=sa,
               T_need=int(T_need), mode=Mmode)
    # random baseline: tangent point uniform on the p+1 points of the secant line
    res['baseline_T'] = round(sum(int(n[m][c]) for (c, m) in Z) / (q + 1), 2)
    rr = []
    for _ in range(nrand):
        H = comb(K, rng.integers(0, q, len(B)), B)
        r = analyse_H(K, mons, H, h, A, n, Mp, C, Z)
        if r:
            rr.append(r)
    res['random'] = rr
    # greedy tangency maximisation inside the kernel
    cands = []
    for (c, m) in Z:
        dx, dy = drows(K, mons, c, m)
        for (x0, y0) in A:
            if int(K.sub[y0, K.mul[m, x0]]) == c:
                row = K.sub[dy, K.mul[x0, dx]]
                cands.append(K.fsum(K.mul[B, row[None, :]], axis=1).astype(np.int64))
    best = None
    for g in range(ngreedy):
        order = list(range(len(cands))); rng.shuffle(order)
        acc = np.zeros((0, len(B)), dtype=np.int64); nacc = 0
        for i in order:
            trial = np.vstack([acc, cands[i][None, :]])
            R, piv = rref(K, trial)
            if len(piv) <= len(B) - 2 or (len(B) <= 2 and len(piv) <= len(B) - 1):
                acc = R; nacc += 1
        Nk = nullspace(K, acc, len(B))
        for _ in range(3):
            coeffs = comb(K, rng.integers(0, q, len(Nk)), Nk)
            if not coeffs.any():
                continue
            H = comb(K, coeffs, B)
            r = analyse_H(K, mons, H, h, A, n, Mp, C, Z)
            if r is None:
                continue
            r['accepted'] = nacc; r['dimK'] = int(len(B))
            if best is None or r['saw'] - r['sa'] > best['saw'] - best['sa']:
                best = r
            break
    res['greedy'] = best
    return res


def sets():
    out = []
    R = os.path.join(common.REPO, 'results')
    out.append(('q7_cap4', 7, common.load_coords(os.path.join(R, 'q7_cap4.txt'), 7), 4))
    out.append(('klein_q11_cap4', 11, common.load_coords(os.path.join(R, 'q11_cap4.txt'), 11), 4))
    for f in ['nearmiss_p17_s36_seed1', 'nearmiss_p17_s36_seed2', 'nearmiss_p19_s41_seed1', 'nearmiss_p19_s41_seed2']:
        q = int(f.split('_')[1][1:])
        out.append((f, q, common.load_coords(os.path.join(W40D, f + '.txt'), q), 4))
    for i in (0, 6, 10, 20):
        out.append((f'q9_sets[{i}]', 9, common.load_index_set(os.path.join(W30D, 'sets_q9.json'), i), 4))
    out.append(('q27_54set', 27, common.load_index_set(os.path.join(W30D, 'sets_q27.json'), 0), 4))
    out.append(('q13_cap5', 13, common.load_coords(os.path.join(R, 'q13_cap5.txt'), 13), 5))
    out.append(('q17_cap5', 17, common.load_coords(os.path.join(R, 'q17_cap5.txt'), 17), 5))
    out.append(('q19_cap5', 19, common.load_coords(os.path.join(R, 'q19_cap5.txt'), 19), 5))
    out.append(('p37_cap5', 37, common.load_coords(os.path.join(W30D, 'cap5_PG2_37_coords.txt'), 37), 5))
    return out


def summarise(label, q, C, rows):
    def agg(key):
        xs = [r for r in rows if r.get(key)]
        return xs
    tb = []
    for r in rows:
        nM = r['nM']
        for rr in r['random']:
            tb.append(('random', (rr['saw'] - rr['sa']) / nM, rr))
        if r['greedy']:
            g = r['greedy']; tb.append(('greedy', (g['saw'] - g['sa']) / nM, g))
    rnd = [x for x in tb if x[0] == 'random']; gr = [x for x in tb if x[0] == 'greedy']
    rel = []
    for r in rows:
        for rr in r['random']:
            rel.append(((rr['saw'] - rr['sa']) / r['nM'], r['sum_a'] / r['nM'], r['h0']))
    rel = [((None, t), ab, hh) for t, ab, hh in rel]
    cls_tot = {}
    for _, _, rr in rnd:
        for kd, d in rr['cls'].items():
            for nP, v in d.items():
                cls_tot.setdefault(kd, {}); cls_tot[kd][nP] = cls_tot[kd].get(nP, 0) + v
    return dict(label=label, q=q, C=C, lines=len(rows), mean_nM=round(np.mean([r['nM'] for r in rows]), 2),
                mean_h0=round(np.mean([r['h0'] for r in rows]), 2), mean_dimK=round(np.mean([r['dimK'] for r in rows]), 2),
                mean_abar=round(np.mean([r['sum_a'] / r['nM'] for r in rows]), 2),
                rand_tbar_mean=round(float(np.mean([x[1] for x in rnd])), 3) if rnd else None,
                rand_tbar_max=round(float(max(x[1] for x in rnd)), 3) if rnd else None,
                baseline_tbar=round(float(np.mean([r['baseline_T'] / r['nM'] for r in rows])), 3),
                greedy_tbar_mean=round(float(np.mean([x[1] for x in gr])), 3) if gr else None,
                greedy_tbar_max=round(float(max(x[1] for x in gr)), 3) if gr else None,
                greedy_T_max=int(max(x[2]['saw'] - x[2]['sa'] for x in gr)) if gr else None,
                min_T_need=int(min(r['T_need'] for r in rows)),
                max_aw_over_Ch=round(float(max(x[2]['max_aw_over_Ch'] for x in tb)), 3) if tb else None,
                max_excess_one_direction=int(max(x[2]['max_excess_m'] for x in tb)) if tb else None,
                max_centres=int(max(x[2]['centres'] for x in tb)) if tb else None,
                fill_unw_max=round(float(max(x[2]['sa'] / x[2]['budget'] for x in tb)), 3) if tb else None,
                fill_w_rand_max=round(float(max(x[2]['saw'] / x[2]['budget'] for x in rnd)), 3) if rnd else None,
                fill_w_greedy_max=round(float(max(x[2]['saw'] / x[2]['budget'] for x in gr)), 3) if gr else None,
                fill_unw_mean=round(float(np.mean([x[2]['sa'] / x[2]['budget'] for x in rnd])), 3) if rnd else None,
                fill_w_rand_mean=round(float(np.mean([x[2]['saw'] / x[2]['budget'] for x in rnd])), 3) if rnd else None,
                rel_shift_mean=round(float(np.mean([x[1] / (r_abar - r_h) for x, r_abar, r_h in rel if r_abar > r_h])), 4) if rel else None,
                cls_random=cls_tot)


if __name__ == '__main__':
    t0 = time.time()
    only = sys.argv[1:]  # optional labels
    rng = np.random.default_rng(42)
    out = {}
    path = os.path.join(OUT, os.environ.get('TW_OUT', 'tw.json'))
    if os.path.exists(path):
        out = json.load(open(path))
    for label, q, S, C in sets():
        if only and label not in only:
            continue
        K = F(q); G = common.plane(q)
        lines = list(range(G.N))
        cap = {7: None, 9: None, 11: None, 13: 40, 17: 24, 19: 20, 27: 12, 37: 5}[q]
        if os.environ.get('TW_CAP'):
            cap = min(cap or 10 ** 9, int(os.environ['TW_CAP']))
        if cap and len(lines) > cap:
            lines = random.Random(7).sample(lines, cap)
        modes = os.environ.get('TW_MODES', 'all,d0class').split(',')
        for mode in modes:
            rows = []
            for l in lines:
                r = line_study(K, S, l, C, mode, rng)
                if r:
                    rows.append(r)
            if not rows:
                continue
            sm = summarise(label, q, C, rows)
            sm['mode'] = mode
            out[label + '|' + mode] = dict(summary=sm, rows=rows)
            print(json.dumps(sm), f'[{time.time() - t0:.0f}s]', flush=True)
            json.dump(out, open(path, 'w'), default=int)
