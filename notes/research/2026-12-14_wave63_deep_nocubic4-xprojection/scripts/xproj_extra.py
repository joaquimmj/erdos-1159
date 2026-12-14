"""Extra diagnostics for the x-projection memo.
(a) F(x) - (2 #split_x - rho) against e_x (exact accounting check), and F on low-e_x centres;
(b) isotriviality: are the split-slope sets from different x in X equal?  (char 3 cusp: yes);
(c) P-centred trace spread: n1(P) = #transverse 1-secants through P, over all P off X (sd);
(d) x-centred pair correlations C(P,P') on S_A at q = 243 from the closed formula
    f_P(u) = chi((u-a)(u-beta)), beta^3 = b (char 3 cusp, valid for u != a, beta).
"""
import json, sys
import numpy as np
from plane import GF, Plane, cubic_eval, line_discriminants
from xproj import SA, cusp_coeffs, weier_coeffs


def diag(Pl, coeffs, sing, S, label):
    F, q = Pl.F, Pl.q
    vals = cubic_eval(F, coeffs, Pl.pts)
    X = np.array([v for v in np.nonzero(vals == 0)[0] if v not in set(sing)])
    inX = np.zeros(Pl.n, bool); inX[X] = True
    inS = np.zeros(Pl.n, bool); inS[list(S)] = True
    inR = inS & ~inX
    rho, N = int(inR.sum()), len(X)
    disc = line_discriminants(Pl, coeffs); tr = disc != 0
    LP = Pl.line_pts
    i = inX[LP].sum(1); r = inR[LP].sum(1)
    pat = tr & (((i == 3) & (r == 1)) | ((i == 1) & ((r == 0) | (r == 3))) | ((i == 0) & (r == 1)))
    fl = np.where(tr & (i == 3), 1, np.where(tr & (i == 1), -1, 0))
    o = dict(label=label, q=q, N=N, rho=rho)
    # (a)
    rows = []
    for x in X:
        Ls = Pl.pt_lines[x]
        Fx = int((fl[Ls] * (r[Ls])).sum())  # sum_P f_P(x) (P on line through x, P != x since x not in R)
        nsp = int((tr[Ls] & (i[Ls] == 3)).sum())
        ex = int((~pat[Ls]).sum())
        rows.append((ex, Fx, 2 * nsp - rho))
    rows = np.array(rows)
    dev = rows[:, 1] - rows[:, 2]
    o['max_|F-(2split-rho)|/max(e_x,1)'] = float((np.abs(dev) / np.maximum(rows[:, 0], 1)).max())
    o['frac_x_with_F_exact'] = float((dev == 0).mean())
    o['F_on_x_with_e<=4: mean,sd,n'] = [float(rows[rows[:, 0] <= 4, 1].mean()), float(rows[rows[:, 0] <= 4, 1].std()), int((rows[:, 0] <= 4).sum())]
    o['e_x histogram'] = {int(k): int(v) for k, v in zip(*np.unique(rows[:, 0], return_counts=True))}
    # (b) split slope sets for affine x, affine non-vertical lines y = m x + k
    sets = []
    for x in X:
        if Pl.pts[x][2] != 1:
            continue
        ss = set()
        for l in Pl.pt_lines[x]:
            a, b, c = Pl.lines[l]
            if b != 0 and tr[l] and i[l] == 3:
                # line a X + b Y + c Z = 0 -> slope m = -a/b
                ss.add(int(F.mul[F.neg[a], F.inv[b]]))
        sets.append(ss)
    jac = []
    rng = np.random.default_rng(0)
    for _ in range(300):
        s1, s2 = rng.choice(len(sets), 2, replace=False)
        A, B = sets[s1], sets[s2]
        jac.append(len(A & B) / max(1, len(A | B)))
    o['split-slope-set Jaccard mean (random x,x\')'] = float(np.mean(jac))
    o['all split-slope sets equal'] = all(s == sets[0] for s in sets)
    # (c) n1(P) over P off X (and off singular points)
    off = np.nonzero(~inX)[0]
    off = np.array([P for P in off if P not in set(sing)])
    n1 = np.array([int((tr[Pl.pt_lines[P]] & (i[Pl.pt_lines[P]] == 1)).sum()) for P in off])
    n1R = np.array([int((tr[Pl.pt_lines[P]] & (i[Pl.pt_lines[P]] == 1)).sum()) for P in np.nonzero(inR)[0] if P not in set(sing)])
    o['n1(P) off X: mean, sd, distinct values'] = [float(n1.mean()), float(n1.std()), int(len(set(n1.tolist())))]
    o['n1(P) on R: mean, sd; (rho-1)/2'] = [float(n1R.mean()), float(n1R.std()), (rho - 1) / 2]
    return o


def sa243():
    F = GF(3, 5); q = F.q
    nu = next(a for a in range(2, q) if F.chi[a] == -1)
    # R = {(a, nu a^3): a != 0}; beta = cube root of nu a^3 = gamma a, gamma^3 = nu
    gamma = F.cbrt_map[nu]
    a = np.arange(1, q)
    beta = F.mul[gamma, a]
    u = np.arange(q)
    f = F.chi[F.mul[F.sub[u[None, :], a[:, None]], F.sub[u[None, :], beta[:, None]]]]
    C = f @ f.T
    off = C[~np.eye(len(a), dtype=bool)]
    Fx = f.sum(0)
    return dict(label=f"S_A q=243 closed formula (R minus cusp/origin)", q=q,
                C_off_maxabs=int(np.abs(off).max()), two_sqrt_q=2 * q ** 0.5,
                frac_off_above_2sqrtq_plus_2=float((np.abs(off) > 2 * q ** 0.5 + 2).mean()),
                C_off_rms=float(np.sqrt((off.astype(float) ** 2).mean())),
                F_u_values=sorted(set(Fx.tolist())))


if __name__ == "__main__":
    out = open(sys.argv[1] if len(sys.argv) > 1 else "../out/xproj_extra.jsonl", "w")
    def emit(d):
        print(json.dumps(d)); out.write(json.dumps(d) + "\n"); out.flush()
    for (p, r) in [(3, 3), (3, 4)]:
        F = GF(p, r); Pl = Plane(F)
        nu = next(a for a in range(2, F.q) if F.chi[a] == -1)
        emit(diag(Pl, cusp_coeffs(F), [Pl.q ** 2 + Pl.q], SA(Pl, nu), f"S_A q={F.q}"))
    emit(sa243())
    F = GF(11); Pl = Plane(F)
    S = set()
    for line in open("../../2026-12-14_wave63_grid_truth/out/p11_cubic_1_0.txt"):
        if line.startswith("#") or not line.strip():
            continue
        S.add(Pl.index([int(t) for t in line.split()]))
    emit(diag(Pl, weier_coeffs(F, 1, 0), [], S, "p11 SAT"))
    for p in [29, 31, 37, 41, 43]:
        F = GF(p); Pl = Plane(F)
        nu = next(a for a in range(2, p) if F.chi[a] == -1)
        emit(diag(Pl, cusp_coeffs(F), [p * p + p], SA(Pl, nu), f"two-cusp p={p}"))
        emit(diag(Pl, weier_coeffs(F, 1, 1), [], SA(Pl, nu), f"E:y^2=x^3+x+1 with two-cusp S, p={p}"))
