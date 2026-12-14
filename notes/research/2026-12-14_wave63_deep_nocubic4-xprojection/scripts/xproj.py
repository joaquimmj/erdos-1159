"""x-projection pattern test for S = X u R, X the smooth rational locus of a cubic.

For each line l: i = |l n X|, r = |l n R|, y = |l n S|, d = #missing X points on l,
disc = discriminant of the cubic cut on l (0 = non-transverse).
Pattern line: transverse, d = 0, and (i,r) in {(3,1), (1,0), (1,3), (0,1)}.
E = all other lines (explicit exceptional set).
For x in X: split = transverse lines through x with i = 3, nonsplit = transverse with i = 1,
A_x = non-exceptional nonsplit lines through x with r = 3, e_x = #E-lines through x.
f_P(x) = +1 / -1 / 0 for xP split / nonsplit / non-transverse; F(x) = sum_P f_P(x);
C(P,P') = sum_x f_P(x) f_P'(x).
"""
import sys, json
import numpy as np
from plane import GF, Plane, cubic_eval, line_discriminants


def analyse(Pl, coeffs, sing, S, label, rng=None, n_random=0, out=None):
    F, q = Pl.F, Pl.q
    vals = cubic_eval(F, coeffs, Pl.pts)
    onC = np.nonzero(vals == 0)[0]
    X = np.array([v for v in onC if v not in set(sing)], dtype=np.int64)
    inS = np.zeros(Pl.n, bool); inS[list(S)] = True
    inX = np.zeros(Pl.n, bool); inX[X] = True
    missing = inX & ~inS
    inR = inS & ~inX
    disc = line_discriminants(Pl, coeffs)
    res = dict(label=label, q=q, N=int(len(X)), h=int(missing.sum()),
               s=int(inS.sum()), rho=int(inR.sum()))
    res.update(_pattern(Pl, X, inX, inR, missing, disc, inS))
    if n_random:
        rs = []
        cand = np.nonzero(~inX)[0]
        for _ in range(n_random):
            Rr = rng.choice(cand, size=int(inR.sum()), replace=False)
            iR = np.zeros(Pl.n, bool); iR[Rr] = True
            d = _pattern(Pl, X, inX, iR, np.zeros(Pl.n, bool), disc, inX | iR, light=True)
            rs.append(d)
        res['random_baseline'] = {k: float(np.mean([d[k] for d in rs])) for k in rs[0]
                                  if isinstance(rs[0][k], (int, float))}
    if out is not None:
        out.write(json.dumps(res) + "\n"); out.flush()
    return res


def _pattern(Pl, X, inX, inR, missing, disc, inS, light=False):
    q = Pl.q
    LP = Pl.line_pts
    i = inX[LP].sum(1); r = inR[LP].sum(1); y = inS[LP].sum(1); d = missing[LP].sum(1)
    tr = disc != 0
    pat = tr & (d == 0) & (((i == 3) & (r == 1)) | ((i == 1) & ((r == 0) | (r == 3))) | ((i == 0) & (r == 1)))
    E = ~pat
    o = {}
    o['viol_load'] = int(((y < 1) | (y > 4)).sum())
    o['E'] = int(E.sum())
    o['E_nontransverse'] = int((~tr).sum())
    o['E_missing'] = int((tr & (d > 0)).sum())
    o['E_other'] = int((tr & (d == 0) & E).sum())
    o['E_other_by_ir'] = {} if light else {f"{a},{b}": int(((i == a) & (r == b) & tr & (d == 0) & E).sum())
                                            for a in range(4) for b in range(6)
                                            if ((i == a) & (r == b) & tr & (d == 0) & E).sum()}
    o['defects_D'] = int(((y == 2) | (y == 3)).sum())
    # per-x pencil data
    rho = int(inR.sum()); N = len(X)
    ex, nsplit, Ax, ident_fail = [], [], [], 0
    for x in X:
        Ls = Pl.pt_lines[x]
        sp = tr[Ls] & (i[Ls] == 3)
        ns = tr[Ls] & (i[Ls] == 1)
        ok = pat[Ls]
        A = ns & ok & (r[Ls] == 3)
        # identity check on non-exceptional lines
        pred = sp.astype(int) + 3 * A.astype(int)
        ident_fail += int((ok & (r[Ls] != pred)).sum())
        ex.append(int((~ok).sum())); nsplit.append(int(sp.sum())); Ax.append(int(A.sum()))
    ex = np.array(ex); Ax = np.array(Ax); nsplit = np.array(nsplit)
    o['sum_e_x'] = int(ex.sum()); o['max_e_x'] = int(ex.max()); o['mean_e_x'] = float(ex.mean())
    o['identity_failures_on_pattern_lines'] = ident_fail
    o['A_x_min'] = int(Ax.min()); o['A_x_max'] = int(Ax.max()); o['A_x_mean'] = float(Ax.mean())
    o['A_x_pred_(rho-(N-1)/2)/3'] = (rho - (N - 1) / 2) / 3
    o['split_x_mean'] = float(nsplit.mean())
    # f matrix
    Rl = np.nonzero(inR)[0]
    J = Pl.join_table(Rl, X)
    Jc = np.where(J < 0, 0, J)
    f = np.where(tr[Jc] & (i[Jc] == 3), 1, np.where(tr[Jc] & (i[Jc] == 1), -1, 0))
    f[J < 0] = 0
    Fx = f.sum(0); sP = f.sum(1)
    c = N - 1 - rho
    o['c=N-1-rho'] = c
    o['F_x_mean'] = float(Fx.mean()); o['F_x_sd'] = float(Fx.std())
    o['F_x_minus_c_maxabs'] = int(np.abs(Fx - c).max())
    o['sum_x_F^2'] = int((Fx.astype(np.int64) ** 2).sum())
    o['rho*N'] = rho * N
    o['s_P_mean'] = float(sP.mean()); o['s_P_sd'] = float(sP.std())
    Cm = f @ f.T
    off = Cm[~np.eye(len(Rl), dtype=bool)]
    o['C_diag_mean'] = float(np.diag(Cm).mean())
    o['C_off_maxabs'] = int(np.abs(off).max()) if off.size else 0
    o['C_off_mean'] = float(off.mean()) if off.size else 0.0
    o['C_off_rms'] = float(np.sqrt((off.astype(float) ** 2).mean())) if off.size else 0.0
    o['2sqrtq'] = 2 * q ** 0.5
    o['frac_off_above_2sqrtq+4'] = float((np.abs(off) > 2 * q ** 0.5 + 4).mean()) if off.size else 0.0
    return o


def SA(Pl, nu, t=3):
    F, q = Pl.F, Pl.q
    S = set()
    for x in range(q):
        y = F.pw(x, t)
        S.add(x * q + int(y))
        S.add(x * q + int(F.mul[nu, y]))
    S.add(q * q + q)
    return S


def cusp_coeffs(F):  # Y Z^2 - X^3
    return {(0, 1, 2): 1, (3, 0, 0): int(F.neg[1])}


def weier_coeffs(F, a, b):  # Y^2 Z - X^3 - a X Z^2 - b Z^3
    m1 = int(F.neg[1])
    c = {(0, 2, 1): 1, (3, 0, 0): m1}
    if a % F.p: c[(1, 0, 2)] = int(F.neg[a % F.p])
    if b % F.p: c[(0, 0, 3)] = int(F.neg[b % F.p])
    return c


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    outpath = sys.argv[1] if len(sys.argv) > 1 else "../out/xproj.jsonl"
    with open(outpath, "w") as out:
        # char 3: S_A at q = 27, 81
        for (p, r) in [(3, 3), (3, 4)]:
            F = GF(p, r); Pl = Plane(F)
            nu = next(a for a in range(2, F.q) if F.chi[a] == -1)
            S = SA(Pl, nu)
            res = analyse(Pl, cusp_coeffs(F), [Pl.q * Pl.q + Pl.q], S, f"S_A q={F.q} nu={nu}",
                          rng, n_random=3, out=out)
            print(json.dumps(res))
        # p = 11 stored SAT example
        F = GF(11); Pl = Plane(F)
        S = set()
        for line in open("../../2026-12-14_wave63_grid_truth/out/p11_cubic_1_0.txt"):
            if line.startswith("#") or not line.strip():
                continue
            S.add(Pl.index([int(t) for t in line.split()]))
        res = analyse(Pl, weier_coeffs(F, 1, 0), [], S, "p11 SAT y^2=x^3+x", rng, n_random=5, out=out)
        print(json.dumps(res))
        # primes: two-cusp analogue of S_A (not a blocking set at primes) + random R
        for p in [29, 31, 37, 41]:
            F = GF(p); Pl = Plane(F)
            nu = next(a for a in range(2, p) if F.chi[a] == -1)
            S = SA(Pl, nu)
            res = analyse(Pl, cusp_coeffs(F), [Pl.q * Pl.q + Pl.q], S, f"two-cusp p={p} nu={nu}",
                          rng, n_random=3, out=out)
            print(json.dumps(res))
