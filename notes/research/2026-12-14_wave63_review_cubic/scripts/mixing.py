"""Numerical stress test of the analytic inputs of cubic_gap.md §§1-2 and cubic_joint.md.

(a) pencil count: #{split lines through P} = N/6 + O(sqrt p) for P off X (all P, worst cases listed);
(b) cross-pair mixing (cubic_gap (3)): E(A,R) = sum_l f(l) k_l r_l, where f = +1 on transverse lines
    with 3 rational points of the curve, -1 on transverse lines with exactly 1; then
    sum_L k r = (a|R| + E)/2 + O(p).  The claim is E = O(p^{7/4}) for ARBITRARY A in X, R off X.
    We try random sets and an alternating adversary (A <- sign of score, R <- top scores);
(c) joint independence (cubic_joint): lines through P splitting two cubics ~ p/36 (P off both),
    ~ p/12 (P on one), and the homology-centre counterexample showing why common-tangent
    centres must be discarded.
Usage: python3 mixing.py 101 211 307 > ../out/mixing.txt
"""
import sys
import numpy as np
import pg


def curve_data(p, F, Fgrad, pts):
    """F: vectorised poly on (n,3) arrays -> values mod p.  Returns masks."""
    val = F(pts) % p
    on = val == 0
    g = Fgrad(pts) % p
    sing = on & (g == 0).all(axis=1)
    smooth = on & ~sing
    # tangent lines at smooth rational points = index of gradient vector
    tang = set(pg.vindex(g[smooth], p).tolist())
    return on, smooth, sing, tang


def line_types(p, Lin, on, sing, tang):
    nl = Lin.shape[0]
    i_all = on[Lin].sum(axis=1)
    through_sing = sing[Lin].any(axis=1)
    trans = ~through_sing
    tl = np.zeros(nl, dtype=bool)
    tl[list(tang)] = True
    trans &= ~tl
    f = np.zeros(nl, dtype=np.int64)
    f[trans & (i_all == 3)] = 1
    f[trans & (i_all == 1)] = -1
    split = trans & (i_all == 3)
    return f, split, trans


def weierstrass(a2, a4, a6):
    def F(V):
        x, y, z = V[:, 0], V[:, 1], V[:, 2]
        return y*y*z - x**3 - a2*x*x*z - a4*x*z*z - a6*z**3
    def G(V):
        x, y, z = V[:, 0], V[:, 1], V[:, 2]
        return np.stack([-3*x*x - 2*a2*x*z - a4*z*z, 2*y*z, y*y - a2*x*x - 2*a4*x*z - 3*a6*z*z], axis=1)
    return F, G


def permuted(Fp, perm):
    F, G = Fp
    inv = np.argsort(perm)
    def F2(V):
        return F(V[:, perm])
    def G2(V):
        return G(V[:, perm])[:, inv]
    return F2, G2


def run(p, out, rng):
    pts, Lin = pg.incidence(p)
    n = len(pts)
    models = {
        'smooth y^2=x^3+x+1': weierstrass(0, 1, 1),
        'nodal y^2=x^3+x^2': weierstrass(1, 0, 0),
        'cuspidal y^2=x^3': weierstrass(0, 0, 0),
    }
    out.write(f"\n===== p={p} =====\n")
    for name, (F, G) in models.items():
        on, smooth, sing, tang = curve_data(p, F, G, pts)
        f, split, trans = line_types(p, Lin, on, sing, tang)
        N = int(smooth.sum())
        off = np.nonzero(~on)[0]
        cnt = split[Lin[off]].sum(axis=1)  # lines through P = Lin[P] by duality
        dev = (cnt - N/6) / np.sqrt(p)
        worst = off[np.argsort(-np.abs(dev))[:3]]
        out.write(f"-- {name}: N={N}, sing={int(sing.sum())}, |L|={int(split.sum())} (N^2/6={N*N/6:.0f})\n")
        out.write(f"   (a) split lines through P off X: mean {cnt.mean():.3f} vs N/6={N/6:.3f};"
                  f" max |dev|/sqrt p = {np.abs(dev).max():.2f}; sd/sqrt p={dev.std():.2f}\n")
        # (b) mixing
        Xidx = np.nonzero(smooth)[0]
        k_of = np.zeros(n, dtype=np.int64)
        best = {}
        for trial in ('random', 'adversary'):
            Amask = np.zeros(n, dtype=bool)
            Amask[rng.choice(Xidx, size=int(0.8*N), replace=False)] = True
            Rmask = np.zeros(n, dtype=bool)
            Rmask[rng.choice(off, size=p, replace=False)] = True
            if trial == 'adversary':
                for _ in range(6):
                    kA = Amask[Lin].sum(axis=1)
                    sP = (f[Lin[off]] * kA[Lin[off]]).sum(axis=1)  # score of each P off curve
                    Rmask[:] = False
                    Rmask[off[np.argsort(-sP)[:p]]] = True
                    rR = Rmask[Lin].sum(axis=1)
                    sQ = (f[Lin[Xidx]] * rR[Lin[Xidx]]).sum(axis=1)
                    Amask[:] = False
                    Amask[Xidx[sQ > 0]] = True
            kA = Amask[Lin].sum(axis=1)
            rR = Rmask[Lin].sum(axis=1)
            E = int((f * kA * rR).sum())
            a = int(Amask.sum())
            sumLkr = int((split * kA * rR).sum())
            out.write(f"   (b) {trial:9s}: a={a}, |R|={p}, E={E}, E/p^1.5={E/p**1.5:.3f}, E/p^1.75={E/p**1.75:.3f};"
                      f" sum_L kr={sumLkr} vs a|R|/2={a*p/2:.0f}\n")
    # (c) joint independence
    F1, G1 = models['smooth y^2=x^3+x+1']
    F2, G2 = permuted(weierstrass(0, 2, 3), np.array([1, 2, 0]))
    on1, sm1, sg1, t1 = curve_data(p, F1, G1, pts)
    on2, sm2, sg2, t2 = curve_data(p, F2, G2, pts)
    _, sp1, _ = line_types(p, Lin, on1, sg1, t1)
    _, sp2, _ = line_types(p, Lin, on2, sg2, t2)
    both = sp1 & sp2
    offb = np.nonzero(~on1 & ~on2)[0]
    c = both[Lin[offb]].sum(axis=1)
    on1only = np.nonzero(sm1 & ~on2)[0]
    c1 = both[Lin[on1only]].sum(axis=1)
    out.write(f"-- (c) two cubics (smooth y^2=x^3+x+1 and a coordinate-permuted y^2=x^3+2x+3):\n")
    out.write(f"   P off both: mean joint-split lines {c.mean():.3f} vs p/36={p/36:.3f}; max dev/sqrt p={np.abs(c-p/36).max()/np.sqrt(p):.2f}\n")
    out.write(f"   P on X1 only: mean {c1.mean():.3f} vs p/12={p/12:.3f}; max dev/sqrt p={np.abs(c1-p/12).max()/np.sqrt(p):.2f}\n")
    # homology counterexample: X2 = image of X1 under (x,y,z)->(x,y,lam z), centre (0:0:1)
    lam = 2
    Fh = lambda V: F1(np.stack([V[:, 0], V[:, 1], V[:, 2]*pow(lam, -1, p) % p], axis=1))
    Gh = lambda V: G1(np.stack([V[:, 0], V[:, 1], V[:, 2]*pow(lam, -1, p) % p], axis=1))
    onh, smh, sgh, th = curve_data(p, Fh, Gh, pts)
    _, sph, _ = line_types(p, Lin, onh, sgh, th)
    P0 = pg.index((0, 0, 1), p)
    jointP0 = int((sp1 & sph)[Lin[P0]].sum())
    common = len(t1 & th)
    offh = np.nonzero(~on1 & ~onh)[0]
    ch = (sp1 & sph)[Lin[offh]].sum(axis=1)
    med = np.median(ch)
    out.write(f"   homology image X1' of X1 (centre (0:0:1)): joint split lines at the centre = {jointP0}"
              f" (p/36={p/36:.1f}, p/6={p/6:.1f}); median over P off both = {med}; centre is on"
              f" {sum(1 for l in Lin[P0] if l in t1 and l in th)} common tangent lines (rational)\n")


if __name__ == '__main__':
    rng = np.random.default_rng(20261214)
    for p in map(int, sys.argv[1:]):
        run(p, sys.stdout, rng)
