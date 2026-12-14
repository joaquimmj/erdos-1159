"""Bootstrap test: can the interpolation tool be applied to load-defined line multisets of a (1..C)-set?

For S in PG(2,q) and a weight g on loads let Gamma_g = sum_L g(y_L) [L] and c_g(P) = sum_{L through P} g(y_L).
Lemma V (memo section 5; exact, every projective plane):
    sum_P c_g(P)^2 = n_g^2 + q * sum_i g_i^2 t_i,          n_g = sum_i g_i t_i,
    sum_{P in S} c_g(P) = sum_i i g_i t_i.
Hence  SS_total = sum_P (c_g - mean)^2 = q * sum g_i^2 t_i - n_g^2 q / (q^2+q+1)   and, to leading order,
    SS_within(S) + SS_within(off S) = q^3 * rho^2,   rho^2 = min_{a,b} E_tau (g - a - b y)^2.
The tool (Theorem G) can only be applied to Gamma_g with a fold t if  sum_P (t - c_g)_+ (t - c_g + 1) < (q - t)^2  and
n_g + e - t q < q.  This script checks the identity exactly and measures
  - V_off(g) = variance of c_g over the points off S, compared with q * rho^2,
  - the covariance matrix of the pencil vector (a_i(P))_i off S against the predicted q * M,  M = D - D(11' + zz'/alpha)D,
  - the least e/q over folds t for Gamma_g  (tangents, U = {y >= 2}, top class, lower half).
Usage: python3 -B bootstrap.py > ../out/bootstrap.txt   (about 5 minutes)"""
import sys, math
import numpy as np
from core import *

def study(lab, p, S, full=True, sample=4000, rng=None):
    lines = all_points(p); N = len(lines)
    ld = loads(p, S, lines); C = int(ld.max()); s = len(S)
    tv = np.bincount(ld, minlength=C + 1)[1:].astype(float)
    y = np.arange(1, C + 1, dtype=float)
    Sset = set(S)
    if full:
        pts = lines
    else:
        idx = rng.choice(N, size=sample, replace=False)
        pts = np.concatenate([np.array(S), lines[idx]])
    a = pencil_counts(p, pts, lines, ld - 1, C, chunk=400 if p > 150 else 2000).astype(float)
    inS = np.array([tuple(int(c) for c in P) in Sset for P in pts])
    out = []
    # exact identity (only with all points)
    if full:
        for g in (np.eye(C)[0], (y >= 2).astype(float), y - 1, (y - 1) * (C - y)):
            c = a @ g
            lhs = float((c ** 2).sum()); ng = float(g @ tv); rhs = ng ** 2 + p * float((g ** 2) @ tv)
            assert abs(lhs - rhs) < 1e-6 * max(1, rhs), (lab, lhs, rhs)
            assert abs(float(c[inS].sum()) - float((y * g) @ tv)) < 1e-6
    tau = tv / N; al = float(y @ tau)
    D = np.diag(tau); z = y - al
    M = D - D @ (np.ones((C, C)) + np.outer(z, z) / al) @ D
    off = a[~inS]
    cov = np.cov(off.T, bias=True)
    ev_obs = np.sort(np.linalg.eigvalsh(cov))[::-1]
    ev_pre = np.sort(np.linalg.eigvalsh(M))[::-1] * p
    nsup = int((tau > 1e-12).sum())
    def rho2(g):
        A = np.stack([np.ones(C), y], 1); W = np.sqrt(tau)[:, None]
        coef, *_ = np.linalg.lstsq(A * W, g * np.sqrt(tau), rcond=None)
        r = g - A @ coef
        return float((tau * r * r).sum())
    rows = []
    for name, g in (('tangents', np.eye(C)[0]), ('U={y>=2}', (y >= 2).astype(float)), (f'top y={C}', np.eye(C)[C - 1]),
                    ('y<=alpha', (y <= al).astype(float))):
        c = a @ g
        voff = float(c[~inS].var()); vS = float(c[inS].var())
        # applicability of Theorem G to Gamma_g (needs all points)
        best = None
        if full:
            ng = int(round(g @ tv)); ci = np.rint(c).astype(np.int64)
            # affine chart: line at infinity = a line of weight 0 if any; here we simply use all points (upper bound for e only changes by O(1))
            for t in range(max(1, int(ci.min())), int(np.median(ci)) + 3):
                d = np.maximum(t - ci, 0); e = math.isqrt(int((d * (d + 1)).sum())); k = ng + e - t * p
                if best is None or e < best[1]:
                    best = (t, e, k)
            tq = [t for t in range(max(1, int(ci.min())), int(np.median(ci)) + 3)]
            # folds for which Theorem G is applicable (e < p - t and k = n_g + e - t p < p): margin 2tk - t(p+1) + e (>= 0 if no pencil)
            win = []
            for t in tq:
                d = np.maximum(t - ci, 0); e = math.isqrt(int((d * (d + 1)).sum())); k = ng + e - t * p
                if e < p - t and 0 <= k < p:
                    win.append((2 * t * k - t * (p + 1) + e, t, e, k))
            bw = min(win) if win else (best if best is None else ('none',) + best)
        rows.append((name, voff, p * rho2(g), vS, bw if full else None))
    print(f"{lab.split('/')[-1]:30s} p={p:3d} s={s:4d} a={al*N/(p*p+p):.3f} C={C:2d} support={nsup}")
    print(f"     eigenvalues/p of Cov_offS(a_i): observed {np.round(ev_obs[:max(nsup-2,1)+1]/p, 3)}  predicted (M) {np.round(ev_pre[:max(nsup-2,1)+1]/p, 3)}")
    for name, voff, pred, vS, bw in rows:
        extra = ''
        if bw is not None and bw[0] == 'none':
            _, t, e, k = bw
            extra = f"; no applicable fold (least e over folds: e={e} at t={t}, e/p={e/p:.2f}, k={k})"
        elif bw is not None:
            m, t, e, k = bw
            extra = f"; APPLICABLE fold t={t}: e={e}, k={k} < p, margin 2tk-t(p+1)+e = {m} ({'ok' if m >= 0 else 'NEGATIVE: pencil factor needed'})"
        print(f"     g={name:10s}: Var_offS(c_g)={voff:9.2f}  p*rho^2={pred:9.2f}  ratio={voff/pred if pred > 1e-9 else float('nan'):.2f}  Var_S(c_g)={vS:9.2f}{extra}")

if __name__ == '__main__':
    rng = np.random.default_rng(1)
    seen = set()
    for lab, p, S in stored_sets():
        key = (p, tuple(S))
        if key in seen: continue
        seen.add(key)
        study(lab, p, S, full=(p <= 139), rng=rng)
    # char-3 control S_A(27): pencil rigidity of a (1,4)-type set with O(q) defect lines
    sys.path.insert(0, '/home/user/erdos-1159/notes/research/2026-12-14_wave63_qmodel_test/scripts')
    from gf import GF, Plane
    F = GF(3, 3); PL = Plane(F); q = 27
    nu = next(x for x in range(2, q) if not F.is_sq(x))
    Sidx = sorted(set([PL.idx[(x, F.pw(x, 3), 1)] for x in range(q)]) | set([PL.idx[(x, F.m(nu, F.pw(x, 3)), 1)] for x in range(q)]) | {PL.idx[(0, 1, 0)]})
    ld = PL.loads(np.array(Sidx)); C = int(ld.max())
    a = np.zeros((PL.N, C))
    for L in range(PL.N):
        a[PL.on_line(PL.pts[L]), ld[L] - 1] += 1
    inS = np.zeros(PL.N, dtype=bool); inS[Sidx] = True
    print(f"S_A(27): q=27 s={len(Sidx)} loads {np.bincount(ld)[1:]}")
    for name, g in (('tangents', np.eye(C)[0]), ('U={y>=2}', (np.arange(1, C + 1) >= 2).astype(float))):
        c = a @ g
        print(f"     g={name:10s}: Var_offS(c_g)={c[~inS].var():.3f}  Var_S(c_g)={c[inS].var():.3f}  (values off S: {sorted(set(int(v) for v in c[~inS]))})")
