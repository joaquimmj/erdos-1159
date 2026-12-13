"""Variant (1): exact search for the largest aligned direction set M' of Theorem A2, with and without k-th-power
cofactors, on the repo witnesses, the p = 13 near-misses, own p = 17, 19 near-misses, the char-3 sets
(q = 9, 27; cofactor-free only), and a null model (same lines, defect intercepts re-drawn at random).

Definitions (line l, V in S cap l, coordinates of common.py; k = C-1).  A direction m is *clean* if R_m notin S
and every line y = mx + c carries n_m(c) in [1, C] points of A = S minus l.  eps = (n-1) mod k,
E_m = prod (X-c)^eps (monic, degree d_m), coefficients c_i(E_m) (X^{d-i}).
 - Cofactor-free, target d0: M' subset of {clean m : d_m = d0} is *aligned* iff for every i = 1..d0 the points
   (m, c_i(E_m)) lie on one polynomial of degree <= i in m  (<=> one Phi of total degree d0 with Phi(X,m) = E_m).
 - With cofactors (u <= 1), target d0: m with d_m = d0 (u = 0) or d_m = d0 - k (u = 1, F_m = E_m (X - r_m)^k,
   r_m free in F_p); aligned iff some choice of the r_m makes (m, c_i(F_m)) fit degree <= i for all i.
   Exact search: P_1 (the affine coefficient polynomial of X^{d0-1}) runs over all p^2 affine maps; it fixes
   r_m = (c_1(E_m) - P_1(m))/k (k invertible mod p) and forces c_1(E_m) = P_1(m) on u = 0 directions; the
   remaining levels i >= 2 are searched exactly (base (i+1)-subsets, recursion, pruning by the best size found).
   Level 2 is vectorised over all P_1.  Prime q only (in char 3 with k = 3 the cofactor does not move c_1).
Output: ../data/s3_align.json (per set: per (l, d0) maxima, the A2 / A2* bounds, and the null-model maxima)."""
import os, sys, json, itertools, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import common

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def lagrange_basis(Fd, xs, targets):
    """L[t][j] = value at targets[j] of the Lagrange basis poly for node xs[t]."""
    L = []
    for t, xt in enumerate(xs):
        den = 1
        for u, xu in enumerate(xs):
            if u != t:
                den = Fd.mul[den, Fd.sub[xt, xu]]
        iden = Fd.inv[den]
        row = []
        for y in targets:
            num = 1
            for u, xu in enumerate(xs):
                if u != t:
                    num = Fd.mul[num, Fd.sub[y, xu]]
            row.append(int(Fd.mul[num, iden]))
        L.append(row)
    return np.array(L, dtype=np.int64)


def max_fit(Fd, items, i, dmax, floor=0):
    """items: list of (m, coefvec); largest subset whose level-j values fit degree <= j for all j = i..dmax."""
    n = len(items)
    if i > dmax or n <= i + 1:
        return n, items
    best, bestset = i + 1, items[:i + 1]
    if n <= max(best, floor):
        return best, bestset
    ms = [m for m, _ in items]
    for base in itertools.combinations(range(n), i + 1):
        xs = [ms[b] for b in base]
        L = lagrange_basis(Fd, xs, ms)
        val = np.zeros(n, dtype=np.int64)
        for t, b in enumerate(base):
            val = Fd.add[val, Fd.mul[L[t], items[b][1][i]]]
        mem = [items[j] for j in range(n) if val[j] == items[j][1][i]]
        if len(mem) > max(best, floor):
            sz, ss = max_fit(Fd, mem, i + 1, dmax, max(best, floor))
            if sz > best:
                best, bestset = sz, ss
        if best == n:
            break
    return best, bestset


def defect_coeffs(Fd, cnt, k):
    roots = []
    for c, nn in enumerate(cnt):
        roots += [c] * ((int(nn) - 1) % k)
    return common.poly_from_roots(Fd, roots), roots


def line_data(q, S, l, C):
    G = common.plane(q)
    Sl = [x for x in S if G.I[l, x]]
    if not Sl:
        return None
    V = Sl[0]
    D = common.pencil_data(q, S, l, V, C)
    k = C - 1; Fd = D['Fd']
    dd = {}
    for m in D['dirs']:
        if D['clean'][m]:
            co, roots = defect_coeffs(Fd, D['n'][m], k)
            v3 = int(sum(1 for x in D['n'][m] if x == 3))
            dd[m] = dict(co=co, d=len(roots), v3=v3)
    return D, dd


def bounds(p, e, k, d0, v3bar=0.0):
    h = (e + (k - 1) * d0) / k
    a2 = (e + (k - 1) * d0) * (p + e) / (k * e - (k - 1) * d0) if k * e > (k - 1) * d0 else float('inf')
    E = e + -(-e // k)
    a2s = h * (p + e - h) / (E - h) if E > h else float('inf')
    return h, a2, a2s


def cofactor_search(Fd, p, k, dd, d0):
    """exact max |M'| with u in {0,1} cofactors, target d0 (prime p)."""
    U0 = [m for m in dd if dd[m]['d'] == d0]
    U1 = [m for m in dd if dd[m]['d'] == d0 - k]
    dirs = U0 + U1
    n = len(dirs)
    if n < 4:
        return n, None
    ms = np.array(dirs)
    kinv = Fd.inv[k % p]
    P1 = [(a, b) for a in range(p) for b in range(p)]
    nP = len(P1)
    # coefficient vectors for every (P1, direction): shape (nP, n, d0+1); valid mask (nP, n)
    co = np.zeros((nP, n, d0 + 1), dtype=np.int64); valid = np.zeros((nP, n), bool)
    for j, m in enumerate(dirs):
        E = dd[m]['co']
        if dd[m]['d'] == d0:
            for t, (a, b) in enumerate(P1):
                if (a + b * m) % p == E[1] % p:
                    co[t, j] = E; valid[t, j] = True
        else:
            # F = E (X - r)^k ; c1(F) = c1(E) - k r
            cache = {}
            for t, (a, b) in enumerate(P1):
                P = (a + b * m) % p
                r = int(Fd.mul[Fd.sub[E[1] if len(E) > 1 else 0, P], kinv])
                if r not in cache:
                    binom = common.poly_from_roots(Fd, [r] * k)
                    cache[r] = common.polymul(Fd, E, binom)
                co[t, j] = cache[r]; valid[t, j] = True
    best, bestinfo = int(min(3, valid.sum(1).max())), None
    if d0 < 2:
        # only level 1 (fixed by P1): every valid set is aligned
        c = valid.sum(1); t = int(c.argmax())
        return int(c.max()), dict(P1=P1[t])
    for base in itertools.combinations(range(n), 3):
        L = lagrange_basis(Fd, [dirs[b] for b in base], dirs)
        val = np.zeros((nP, n), dtype=np.int64)
        for t, b in enumerate(base):
            val = Fd.add[val, Fd.mul[L[t][None, :], co[:, b, 2][:, None]]]
        mem = (val == co[:, :, 2]) & valid & valid[:, list(base)].all(1)[:, None]
        cnt = mem.sum(1)
        for t in np.nonzero(cnt > best)[0]:
            items = [(dirs[j], list(co[t, j])) for j in np.nonzero(mem[t])[0]]
            sz, ss = max_fit(Fd, items, 3, d0, best)
            if sz > best:
                best = sz; bestinfo = dict(P1=P1[t], M=[int(m) for m, _ in ss],
                                           u=[int(dd[m]['d'] != d0) for m, _ in ss])
    return best, bestinfo


def analyse(label, q, S, C, cof, null_seed=None, max_lines=None, d0max=10):
    G = common.plane(q); k = C - 1; p = q
    res = []
    lines = list(range(G.N))
    if max_lines and len(lines) > max_lines:
        lines = random.Random(7).sample(lines, max_lines)
    rnd = random.Random(null_seed) if null_seed is not None else None
    for l in lines:
        ld = line_data(q, S, l, C)
        if ld is None:
            continue
        D, dd = ld
        Fd = D['Fd']
        if rnd is not None:
            # null model: keep each direction's eps-profile, redraw the defect intercepts uniformly
            for m in dd:
                prof = sorted(((int(x) - 1) % k for x in D['n'][m]), reverse=True)
                prof = [e for e in prof if e]
                cs = rnd.sample(range(q), len(prof))
                roots = sum(([c] * e for c, e in zip(cs, prof)), [])
                dd[m]['co'] = common.poly_from_roots(Fd, roots)
        degs = sorted({v['d'] for v in dd.values()})
        # Theorem A2 needs d0 < p and h = (e + (k-1) d0)/k <= p - 2
        dcap = min(d0max, p - 1, (k * (p - 2) - D['e']) // (k - 1))
        row = dict(l=l, w=D['w'], e=D['e'], nclean=len(dd), d_hist={int(d): sum(1 for v in dd.values() if v['d'] == d)
                                                                       for d in degs}, cf={}, cof={})
        for d0 in degs:
            if d0 > dcap:
                continue
            items = [(m, dd[m]['co']) for m in dd if dd[m]['d'] == d0]
            sz, ss = max_fit(Fd, items, 1, d0)
            row['cf'][d0] = [sz, [int(m) for m, _ in ss]]
        if cof:
            for d0 in range(k, dcap + 1):
                if not any(v['d'] == d0 - k for v in dd.values()):
                    continue
                sz, info = cofactor_search(Fd, p, k, dd, d0)
                row['cof'][d0] = [sz, info]
        res.append(row)
    return res


def summarise(label, q, C, s, res):
    k = C - 1
    best_cf = max(((v[0], int(d0), r['l'], r['e']) for r in res for d0, v in r['cf'].items() if int(d0) >= 1),
                  default=(0, 0, 0, 0))
    best_pure = max((r['cf'].get(0, [0])[0] for r in res), default=0)
    best_cof = max(((v[0], int(d0), r['l'], r['e']) for r in res for d0, v in r['cof'].items()), default=(0, 0, 0, 0))
    out = dict(label=label, q=q, C=C, s=s, lines=len(res), max_pure=best_pure, max_cf=best_cf[0], max_cf_d0=best_cf[1],
               max_cof=best_cof[0], max_cof_d0=best_cof[1])
    for key, b in (('cf', best_cf), ('cof', best_cof)):
        if b[0]:
            h, a2, a2s = bounds(q, b[3], k, b[1])
            out[key + '_A2'] = round(a2, 2); out[key + '_A2star'] = round(a2s, 2)
    # mean number of clean directions with the modal degree, and the cofactor-free generic count (d0+3)/2
    return out


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    W = common.witnesses()
    for f in sorted(os.listdir(OUT)):
        if f.startswith('nearmiss_p') and f.endswith('.txt'):
            q = int(f.split('_')[1][1:])
            W.append((f[:-4], q, common.load_coords(os.path.join(OUT, f), q), 4))
    W30 = os.path.join(common.RES, '2026-12-12_wave30_closure', 'data')
    for i in (10, 20, 6):
        W.append((f'q9_idx{i}', 9, common.load_index_set(os.path.join(W30, 'sets_q9.json'), i), 4))
    allres = {}
    fn = os.path.join(OUT, 's3_align.json')
    if os.path.exists(fn):
        allres = json.load(open(fn))
    for label, q, S, C in W:
        if which != 'all' and which not in label:
            continue
        prime = q in (7, 11, 13, 17, 19, 23, 29, 31)
        G = common.plane(q)
        ld = G.loads(S)
        t0 = time.time()
        ml = 120 if q == 27 else (70 if q >= 17 else None)
        res = analyse(label, q, S, C, cof=prime, max_lines=ml)
        nres = analyse(label, q, S, C, cof=prime, null_seed=1, max_lines=ml)
        sm = summarise(label, q, C, len(S), res); nsm = summarise(label + ' NULL', q, C, len(S), nres)
        sm['null'] = {kk: nsm[kk] for kk in ('max_pure', 'max_cf', 'max_cf_d0', 'max_cof', 'max_cof_d0')}
        sm['loads'] = [int(ld.min()), int(ld.max())]; sm['secs'] = round(time.time() - t0, 1)
        allres[label] = dict(summary=sm, lines=res, null_lines=nres)
        print(json.dumps(sm), flush=True)
        json.dump(allres, open(fn, 'w'), default=int)
