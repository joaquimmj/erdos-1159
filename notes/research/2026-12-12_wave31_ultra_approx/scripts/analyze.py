"""Approximate-symmetry statistics of cap-C blocking sets S in PG(2,q).

For each set S (and a random control set R of the same size):
 (P) perspectivity overlaps: for every elation / homology g (all centres, axes, parameters)
     the overlap |gS ∩ S|; checks the exact identity of Lemma 2 (memo) and reports the max ratio.
 (G) overlaps |gS ∩ S| for uniformly random g in PGL(3,q): mean vs |S|^2/N.
 (F) frame-anchored profile: fix an ordered frame A in S, run over ALL ordered frames B in S,
     g_B = the unique collineation (in PGL) with g_B(A) = B; histogram of |g_B S ∩ S| - 4,
     and |Stab_PGL(S)| (= #B with full overlap). Done only when |S|^4 is small.
 (X) cross-ratio sets of 4-tuples on lines with >= 4 points of S: |R|, |R+R|/|R|, |R.R|/|R|,
     and whether R lies in a proper subfield.
usage: python3 analyze.py q C file [file ...]   (prints JSON lines)
"""
import sys, json, itertools
import numpy as np
import gf

rng = np.random.default_rng(12345)

def det3(P, u, v, w):
    ad, mu, ng = P.F['ad'], P.F['mu'], P.F['neg']
    def sub(a, b): return ad[a, ng[b]]
    c0 = sub(mu[v[..., 1], w[..., 2]], mu[v[..., 2], w[..., 1]])
    c1 = sub(mu[v[..., 2], w[..., 0]], mu[v[..., 0], w[..., 2]])
    c2 = sub(mu[v[..., 0], w[..., 1]], mu[v[..., 1], w[..., 0]])
    return ad[ad[mu[u[..., 0], c0], mu[u[..., 1], c1]], mu[u[..., 2], c2]]

def frame_matrix(P, a, b, c, d):
    """columns la*a, mu*b, nu*c with la a + mu b + nu c = d (Cramer). Arrays (...,3). Returns (...,3,3), det."""
    mu_, inv = P.F['mu'], P.F['inv']
    D = det3(P, a, b, c)
    ok = D != 0
    Di = inv[np.where(ok, D, 1)]
    la = mu_[det3(P, d, b, c), Di]; m = mu_[det3(P, a, d, c), Di]; nu = mu_[det3(P, a, b, d), Di]
    ok &= (la != 0) & (m != 0) & (nu != 0)
    cols = [mu_[la[..., None], a], mu_[m[..., None], b], mu_[nu[..., None], c]]
    M = np.stack(cols, axis=-1)   # M[..., i, j] = col_j[i]
    return M, ok

def coords_in_frame(P, a, b, c, d, X):
    """coordinates y of points X (n,3) with X = M y, M = frame_matrix(a,b,c,d) (single frame)."""
    M, ok = frame_matrix(P, a, b, c, d)
    assert ok
    c0, c1, c2 = M[:, 0], M[:, 1], M[:, 2]
    inv, mu_ = P.F['inv'], P.F['mu']
    Di = inv[det3(P, c0, c1, c2)]
    n = len(X)
    C0 = np.broadcast_to(c0, (n, 3)); C1 = np.broadcast_to(c1, (n, 3)); C2 = np.broadcast_to(c2, (n, 3))
    y = np.stack([mu_[det3(P, X, C1, C2), Di], mu_[det3(P, C0, X, C2), Di], mu_[det3(P, C0, C1, X), Di]], axis=-1)
    return y

def overlap_many(P, Ms, Sv, inS):
    img = P.apply(Ms, Sv)                 # (m, n, 3)
    ids = P.ptid(img)
    return inS[ids].sum(-1)

def perspectivities(P, S, inS):
    """all nontrivial elations and homologies; returns stats and identity check."""
    q = P.q; ad, mu, ng, inv = P.F['ad'], P.F['mu'], P.F['neg'], P.F['inv']
    Sv = P.pts[S]; nS = len(S)
    res = dict(el_max=0, ho_max=0, el_ident_ok=True, ho_ident_ok=True, el_ge_half=0, ho_ge_half=0)
    loads = P.loads(S)
    Sset = set(S)
    I = np.eye(3, dtype=np.int64)
    axes = range(P.N) if P.N <= 400 else sorted(rng.choice(P.N, 40, replace=False).tolist())
    res['axes_used'] = len(axes)
    for L in axes:                             # axis with dual coords a = pts[L]
        a = P.pts[L]
        sL = int(loads[L])
        for O in range(P.N):                   # centre
            c = P.pts[O]
            ac = int(P.dot(a, c))
            if ac == 0:
                params = np.arange(1, q)       # elation x -> x + t (a.x) c
                coef = params
                kind = 'el'
            else:
                if O > L and False: pass
                lam = np.arange(2, q) if q > 2 else np.arange(0)    # homology x -> x + (lam-1)/(a.c) (a.x) c
                lam = np.array([l for l in range(q) if l not in (0, 1)], dtype=np.int64)
                coef = mu[ad[lam, ng[1]], inv[ac]]
                kind = 'ho'
            if len(coef) == 0: continue
            # M = I + coef * c a^T
            M = np.empty((len(coef), 3, 3), dtype=np.int64)
            for i in range(3):
                for j in range(3):
                    M[:, i, j] = ad[I[i, j], mu[coef, mu[c[i], a[j]]]]
            ov = overlap_many(P, M, Sv, inS)
            tot = int(ov.sum())
            # identity: lines m through O other than the axis; points of S on m minus fixed points
            pred = sL * len(coef)
            if kind == 'ho' and O in Sset: pred += len(coef)
            for m in P.lines_of_pt[O]:
                if m == L: continue
                pts_m = [x for x in P.pts_of_line[m] if inS[x] and x != O and not P.inc[L, x]]
                k = len(pts_m)
                pred += k * (k - 1)
            if tot != pred: res[kind + '_ident_ok'] = False
            mx = int(ov.max()) if len(ov) else 0
            res[kind + '_max'] = max(res[kind + '_max'], mx)
            res[kind + '_ge_half'] += int((ov >= nS / 2).sum())
    res['el_max_ratio'] = res['el_max'] / nS; res['ho_max_ratio'] = res['ho_max'] / nS
    return res

def random_g(P, S, inS, m=20000):
    q = P.q
    Ms = rng.integers(0, q, size=(m, 3, 3))
    D = det3(P, Ms[:, :, 0], Ms[:, :, 1], Ms[:, :, 2])
    Ms = Ms[D != 0]
    ov = overlap_many(P, Ms, P.pts[S], inS)
    return dict(rand_mean=float(ov.mean()), rand_pred=len(S) ** 2 / P.N, rand_max=int(ov.max()),
                rand_q999=float(np.quantile(ov, 0.999)))

def frame_profile(P, S, inS, anchors=2, maxB=2.2e6):
    nS = len(S)
    if nS ** 4 > maxB: return dict(frame='skipped')
    Sv = P.pts[S]
    idx = np.array(list(itertools.permutations(range(nS), 4)), dtype=np.int64)
    a, b, c, d = (Sv[idx[:, k]] for k in range(4))
    M1, ok = frame_matrix(P, a, b, c, d)
    M1 = M1[ok]
    out = dict(n_frames=int(ok.sum()))
    hists = []
    stabs = []
    for t in range(anchors):
        A = idx[np.where(ok)[0][rng.integers(ok.sum())]]
        Y = coords_in_frame(P, Sv[A[0]], Sv[A[1]], Sv[A[2]], Sv[A[3]], Sv)
        ovs = []
        for s in range(0, len(M1), 200000):
            ovs.append(overlap_many(P, M1[s:s + 200000], Y, inS))
        ov = np.concatenate(ovs)
        stabs.append(int((ov == nS).sum()))
        h = np.bincount(ov - 4)
        hists.append(h.tolist())
        out.setdefault('max_nontriv', []).append(int(ov[ov < nS].max(initial=4)))
        out.setdefault('mean_extra', []).append(float((ov - 4).mean()))
    out['stab_order'] = stabs; out['hist_extra'] = hists
    return out

def cross_ratios(P, S, inS):
    q = P.q; ad, mu, ng, inv = P.F['ad'], P.F['mu'], P.F['neg'], P.F['inv']
    sub = lambda x, y: ad[x, ng[y]]
    loads = P.loads(S)
    R = set(); nquad = 0
    for L in np.where(loads >= 4)[0]:
        pl = P.pts_of_line[L]
        out = [x for x in pl if not inS[x]]
        u, v = P.pts[out[0]], P.pts[out[1]]
        ts = []
        for x in pl:
            if not inS[x]: continue
            X = P.pts[x]
            # X = al u + be v ; solve using two coordinates with nonzero 2x2 minor
            for (i, j) in ((0, 1), (0, 2), (1, 2)):
                D = sub(mu[u[i], v[j]], mu[u[j], v[i]])
                if D: break
            al = mu[sub(mu[X[i], v[j]], mu[X[j], v[i]]), inv[D]]
            be = mu[sub(mu[u[i], X[j]], mu[u[j], X[i]]), inv[D]]
            ts.append(int(mu[al, inv[be]]))
        for t1, t2, t3, t4 in itertools.permutations(ts, 4):
            num = mu[sub(t1, t3), sub(t2, t4)]; den = mu[sub(t1, t4), sub(t2, t3)]
            R.add(int(mu[num, inv[den]])); nquad += 1
    R = sorted(R)
    if not R: return dict(n4lines=0)
    Ra = np.array(R)
    RpR = len(set(ad[Ra[:, None], Ra[None, :]].ravel().tolist()))
    RtR = len(set(mu[Ra[:, None], Ra[None, :]].ravel().tolist()))
    # proper subfields: elements x with x^(p^k) = x for k | e, k < e
    p, e = P.F['p'], P.F['e']
    def power(x, n):
        r = 1
        for _ in range(n): r = mu[r, x]
        return r
    sub_ok = []
    for k in range(1, e):
        if e % k == 0:
            sub_ok.append(all(power(x, p ** k) == x for x in R))
    return dict(n4lines=int((loads >= 4).sum()), nquad=nquad, R=len(R), RpR_over_R=RpR / len(R),
                RtR_over_R=RtR / len(R), in_proper_subfield=any(sub_ok))

def collinear(P, S):
    x = P.loads(S).astype(np.int64)
    q = P.q; n = len(S)
    T3 = int((x * (x - 1) * (x - 2)).sum())
    rich3 = int((x >= 3).sum())
    return dict(size=n, sigma=n / q, minload=int(x.min()), maxload=int(x.max()), T3_over_S2=T3 / n ** 2,
                rich3=rich3, rich3_bound=(q * q - 3 * n + 2 * q + 2 + (n - q) ** 2) / ((x.max() - 1) * (x.max() - 2)) if x.max() > 2 else None)

def analyse(P, S, label, frames=True):
    inS = np.zeros(P.N + 1, bool); inS[S] = True   # index -1 never occurs (invertible g)
    r = dict(label=label, q=P.q)
    r.update(collinear(P, S))
    r.update(perspectivities(P, S, inS))
    r.update(random_g(P, S, inS))
    if frames: r.update(frame_profile(P, S, inS))
    r.update(cross_ratios(P, S, inS))
    return r

if __name__ == '__main__':
    q = int(sys.argv[1]); C = int(sys.argv[2]); P = gf.Plane(q)
    for f in sys.argv[3:]:
        S = gf.read_set(f, P)
        L = P.loads(S); assert L.min() >= 1 and L.max() <= C, (f, L.min(), L.max())
        print(json.dumps(analyse(P, S, f.split('/')[-1])), flush=True)
        R = sorted(rng.choice(P.N, len(S), replace=False).tolist())
        print(json.dumps(analyse(P, R, 'random_control_' + str(len(S)))), flush=True)
