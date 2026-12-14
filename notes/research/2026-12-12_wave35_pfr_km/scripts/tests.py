"""Additive-combinatorial statistics of (1..C)-sets versus random sets of the same size.

Usage: python3 tests.py  (reads ../data/set_*.json, builds Baer (q=9) and two-graph (q=27) sets,
writes ../data/tests_out.txt)

For each set S in PG(2,q): send a line of minimum load to infinity, A = affine part in F_q^2
(identified with F_p^2, or F_3^{2r} through base-3 digits).  Statistics:
  fmax   max_{xi != 0} |1_A^(xi)| / sqrt(N)          (Fourier flatness)
  u2r    ||h - mu||_{U^2} / ||h - mu||_2, h = affine load function on non-vertical lines y = mx + b
  ap3    nontrivial 3-AP count (x, x+d, x+2d, d != 0)
  E      additive energy  #{a+b = c+d}
  dbl    |A+A| / |A|
  incH   max over subgroups H (lines if q prime; all F_3-subspaces of dim d if q = 3^r) and cosets of
         |A cap (x+H)| / (|A||H|/|G|)
  bohr1  (q prime) max z-score of the excess of A on rank-1 Bohr sets {x : xi.x in I}, I an interval
Random baseline: R random N-subsets of F_q^2 (mean, sd).
"""
import json, glob, itertools, sys
import numpy as np
from ff import Plane


def F3vec(F, pts):
    """points (x,y) of F_q^2 -> integer vectors in F_p^{2r}"""
    return np.array([list(F.digits[x]) + list(F.digits[y]) for x, y in pts], dtype=int)


def indicator(F, pts):
    q = F.q
    if F.r == 1:
        M = np.zeros((q, q))
        for x, y in pts:
            M[x, y] += 1
        return M
    M = np.zeros((3,) * (2 * F.r))
    for v in F3vec(F, pts):
        M[tuple(v)] += 1
    return M


def fourier_stats(F, pts):
    M = indicator(F, pts)
    Fh = np.fft.fftn(M)
    G = M.size
    N = len(pts)
    a = np.abs(Fh).ravel()
    fmax = np.sort(a)[-2] / np.sqrt(N)  # largest after xi = 0
    # 3-APs: sum_xi F(xi)^2 F(-2 xi) / |G|
    if F.r == 1:
        q = F.q
        idx = (-2 * np.arange(q)) % q
        F2 = Fh[np.ix_(idx, idx)]
    else:
        idx = (-2 * np.arange(3)) % 3
        F2 = Fh[np.ix_(*([idx] * (2 * F.r)))]
    ap3 = np.real(np.sum(Fh ** 2 * F2)) / G - N
    E = np.sum(a ** 4) / G
    return fmax, round(ap3), round(E)


def doubling(F, pts):
    A = set(pts)
    add = F.add
    sums = set()
    for (x1, y1) in A:
        for (x2, y2) in A:
            sums.add((add[x1, x2], add[y1, y2]))
    return len(sums) / len(A)


def u2_ratio(F, pts):
    """h(m,b) = #{(x,y) in A : y = m x + b}; return ||h-mu||_U2 / ||h-mu||_2 and the bound sqrt(C/q)."""
    q = F.q
    h = {}
    H = np.zeros((q, q))
    for x, y in pts:
        for m in range(q):
            b = F.add[y, F.neg[F.mul[m, x]]]
            H[m, b] += 1
    if F.r == 1:
        Hh = np.fft.fft2(H - H.mean())
    else:
        M = np.zeros((3,) * (2 * F.r))
        for m in range(q):
            for b in range(q):
                M[tuple(list(F.digits[m]) + list(F.digits[b]))] = H[m, b]
        Hh = np.fft.fftn(M - M.mean())
    G = q * q
    u2 = (np.sum(np.abs(Hh / G) ** 4)) ** 0.25
    l2 = np.sqrt(np.mean((H - H.mean()) ** 2))
    return u2 / l2, H


def rref_all(k, n):
    """all k x n reduced row echelon matrices of rank k over F_3"""
    out = []
    for piv in itertools.combinations(range(n), k):
        free = [(i, j) for i in range(k) for j in range(n) if j > piv[i] and j not in piv]
        for vals in itertools.product(range(3), repeat=len(free)):
            U = np.zeros((k, n), dtype=int)
            for i in range(k):
                U[i, piv[i]] = 1
            for (i, j), v in zip(free, vals):
                U[i, j] = v
            out.append(U)
    return out


def subgroup_increments(F, pts):
    """max coset increment for subgroups. prime q: lines. q=3^r: every F_3-subspace, by dimension."""
    q = F.q
    N = len(pts)
    G = q * q
    res = {}
    if F.r == 1:
        # lines through 0 in all directions: count per coset = affine loads
        best = 0
        P = np.array(pts)
        for m in range(q):
            best = max(best, np.bincount((P[:, 1] - m * P[:, 0]) % q, minlength=q).max())
        best = max(best, np.bincount(P[:, 0], minlength=q).max())
        res[1] = best / (N * q / G)
        return res
    V = F3vec(F, pts)
    n = 2 * F.r
    for codim in range(1, n):
        d = n - codim
        best = 0
        for U in rref_all(codim, n):
            lab = (V @ U.T) % 3
            key = lab @ (3 ** np.arange(codim))
            best = max(best, np.bincount(key).max())
        res[d] = best / (N * 3 ** d / G)
    return res


def bohr1(q, pts):
    """max z-score over rank-1 Bohr sets of interval type, prime q"""
    P = np.array(pts)
    N = len(pts)
    best = 0.0
    for xi1 in range(q):
        for xi2 in range(q):
            if xi1 == 0 and xi2 == 0:
                continue
            a = np.bincount((xi1 * P[:, 0] + xi2 * P[:, 1]) % q, minlength=q).astype(float)
            mu = N / q
            v = a.var()
            if v == 0:
                continue
            c = np.concatenate([[0], np.cumsum(np.concatenate([a, a]))])
            for L in range(1, q):
                s = c[L:L + q] - c[:q]
                ex = s.max() - L * mu
                z = ex / np.sqrt(L * v * (1 - L / q))
                if z > best:
                    best = z
    return best


def analyse(PL, S, R=20, seed=0, do_bohr=True):
    F, q = PL.F, PL.q
    Sb = np.zeros(PL.n, dtype=bool)
    Sb[S] = True
    L = PL.loads(Sb)
    linf = int(np.argmin(L))
    pts, ninf = PL.affine_part(S, linf)
    out = {"q": q, "N": len(S), "cap": int(L.max()), "Naff": len(pts), "linf_load": int(L[linf])}
    fm, ap3, E = fourier_stats(F, pts)
    u2, _ = u2_ratio(F, pts)
    out.update(fmax=fm, ap3=ap3, E=E, dbl=doubling(F, pts), u2r=u2, incH=subgroup_increments(F, pts))
    if F.r == 1 and do_bohr:
        out["bohr1"] = bohr1(q, pts)
    rng = np.random.default_rng(seed)
    allpts = [(x, y) for x in range(q) for y in range(q)]
    rs = []
    for _ in range(R):
        rp = [allpts[i] for i in rng.choice(q * q, len(pts), replace=False)]
        fm_, ap3_, E_ = fourier_stats(F, rp)
        rec = dict(fmax=fm_, ap3=ap3_, E=E_, dbl=doubling(F, rp))
        if _ < 5:
            rec["u2r"] = u2_ratio(F, rp)[0]
            rec["incH"] = subgroup_increments(F, rp)
            if F.r == 1 and do_bohr:
                rec["bohr1"] = bohr1(q, rp)
        rs.append(rec)
    base = {}
    for k in ("fmax", "ap3", "E", "dbl", "u2r", "bohr1"):
        vals = [r[k] for r in rs if k in r]
        if vals:
            base[k] = (float(np.mean(vals)), float(np.std(vals)))
    incs = [r["incH"] for r in rs if "incH" in r]
    base["incH"] = {d: float(np.mean([i[d] for i in incs])) for d in incs[0]}
    return out, base


def baer9(PL):
    return [i for i, (x, y, z) in enumerate(PL.pts) if x < 3 and y < 3 and z < 3]


def twograph27(PL):
    F = PL.F
    S = set()
    for x in range(27):
        c = F.mul[F.mul[x, x], x]
        S.add(PL.pidx[(x, int(c), 1)])
        S.add(PL.pidx[(x, int(F.neg[c]), 1)])
    S.add(PL.pidx[(0, 1, 0)])
    return sorted(S)


if __name__ == "__main__":
    lines = []
    planes = {}
    jobs = []
    for f in sorted(glob.glob("../data/set_q*_C*_s*.json")):
        d = json.load(open(f))
        jobs.append((f.split("/")[-1], d["q"], d["points"]))
    PL9, PL27 = Plane(9), Plane(27)
    planes[9], planes[27] = PL9, PL27
    jobs.append(("baer_q9", 9, baer9(PL9)))
    jobs.append(("twograph_q27", 27, twograph27(PL27)))
    jobs.sort(key=lambda j: j[1])
    for name, q, S in jobs:
        if q not in planes:
            planes[q] = Plane(q)
        o, b = analyse(planes[q], S, do_bohr=(q <= 43))
        def fmt(k):
            if k not in b:
                return ""
            return f"{k}={o[k]:.3f} [rand {b[k][0]:.3f}+-{b[k][1]:.3f}]" if isinstance(o[k], float) else f"{k}={o[k]} [rand {b[k][0]:.1f}+-{b[k][1]:.1f}]"
        s = (f"{name}: q={q} N={o['N']} cap={o['cap']} Naff={o['Naff']} linf={o['linf_load']}\n  "
             + "  ".join(fmt(k) for k in ("fmax", "ap3", "E", "dbl")) + "\n  " + fmt("u2r") + f" (bound sqrt(C/q)={np.sqrt(o['cap']/q):.3f})  "
             + (fmt("bohr1") if "bohr1" in o else "") + "\n  incH " + " ".join(f"d{d}:{o['incH'][d]:.2f}[{b['incH'][d]:.2f}]" for d in o["incH"]))
        print(s, flush=True)
        lines.append(s)
    open("../data/tests_out.txt", "w").write("\n".join(lines) + "\n")
