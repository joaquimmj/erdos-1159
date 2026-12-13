"""Numerical check of Lemma M: for k distinct smooth plane cubics E_1..E_k over F_q, the number N_0 of lines
containing no F_q-point of any E_i is (3^-k + o(1)) q^2 (Chebotarev with monodromy S_3^k).
Primes: k random smooth Hesse members (t^3 != 27). q = 9, 27 (char 3, no Hesse pencil): random cubic forms
without singular F_q-points. Also prints the implied lower bound |R| >= N_0/(q+1) on the free remainder."""
import sys, os, itertools, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '2026-12-13_wave46_curve_incidence_test', 'scripts'))
from common import GF, all_points, dot

MONO = [(a, b, 3 - a - b) for a in range(4) for b in range(4 - a)]


def evaluate(F, P, coef, mono=MONO):
    q = F.q
    pw = np.zeros((q, 4), dtype=np.int64)
    for x in range(q):
        pw[x, 0] = 1
        for e in range(1, 4): pw[x, e] = F.mul[pw[x, e - 1], x]
    val = np.zeros(len(P), dtype=np.int64)
    for c, (a, b, e) in zip(coef, mono):
        if c == 0: continue
        term = F.mul[F.mul[pw[P[:, 0], a], pw[P[:, 1], b]], pw[P[:, 2], e]]
        val = F.add[val, F.mul[c, term]]
    return val


def deriv(F, coef, var):
    """coefficients (on MONO for degree 2 embedded as dict) of d/dvar; return as list of (c, monomial)."""
    out = []
    for c, m in zip(coef, MONO):
        e = m[var]
        if e == 0 or c == 0: continue
        k = e % F.p
        if k == 0: continue
        cc = c
        for _ in range(k - 1): cc = int(F.add[cc, c])
        mm = list(m); mm[var] -= 1
        out.append((cc, tuple(mm)))
    return out


def eval_terms(F, P, terms):
    q = F.q
    pw = np.zeros((q, 4), dtype=np.int64)
    for x in range(q):
        pw[x, 0] = 1
        for e in range(1, 4): pw[x, e] = F.mul[pw[x, e - 1], x]
    val = np.zeros(len(P), dtype=np.int64)
    for c, (a, b, e) in terms:
        term = F.mul[F.mul[pw[P[:, 0], a], pw[P[:, 1], b]], pw[P[:, 2], e]]
        val = F.add[val, F.mul[c, term]]
    return val


def smooth_rational(F, P, coef):
    v = evaluate(F, P, coef)
    on = v == 0
    if on.sum() == 0: return False, on
    g = [eval_terms(F, P[on], deriv(F, coef, i)) for i in range(3)]
    sing = (g[0] == 0) & (g[1] == 0) & (g[2] == 0)
    return (not sing.any()), on


def hesse_coef(F, t):
    # x^3 + y^3 + z^3 - t xyz
    c = [0] * len(MONO)
    for i, m in enumerate(MONO):
        if m in ((3, 0, 0), (0, 3, 0), (0, 0, 3)): c[i] = 1
        if m == (1, 1, 1): c[i] = int(F.neg[t])
    return c


def run(p, r, trials, rng):
    F = GF(p, r); q = F.q; P = all_points(F); Lines = P
    curves = []
    while len(curves) < 6 * trials:
        if r == 1 and p % 3 == 1:
            t = int(rng.integers(0, q))
            if (t ** 3 - 27) % p == 0: continue
            coef = hesse_coef(F, t)
        else:
            coef = [int(x) for x in rng.integers(0, q, len(MONO))]
        ok, on = smooth_rational(F, P, coef)
        if ok: curves.append(on)
    curves = curves[:6 * trials]
    res = {}
    for k in range(1, 6):
        fr = []
        for tr in range(trials):
            sel = [curves[(tr * 6 + j) % len(curves)] for j in range(k)]
            U = np.zeros(len(P), bool)
            for on in sel: U |= on
            pts = P[U]
            hit = np.zeros(len(Lines), bool)
            for i in range(0, len(pts), 200):
                hit |= (dot(F, Lines, pts[i:i + 200]) == 0).any(1)
            fr.append((~hit).sum())
        N0 = float(np.mean(fr)); nl = q * q + q + 1
        res[k] = (N0, N0 / nl, 3.0 ** -k, N0 / (q + 1))
    return q, res


if __name__ == '__main__':
    rng = np.random.default_rng(49)
    for (p, r) in [(3, 2), (3, 3), (61, 1), (103, 1)]:
        trials = 6 if p < 200 else 3
        q, res = run(p, r, trials, rng)
        print('q = %d (%s)' % (q, 'Hesse members' if r == 1 else 'random cubics, smooth at F_q-points'))
        for k, (N0, f, pred, Rlb) in res.items():
            print('  k=%d  mean N0 = %8.1f  fraction = %.4f  3^-k = %.4f  ratio = %.2f  |R| >= N0/(q+1) = %.1f' % (k, N0, f, pred, f / pred, Rlb))
        sys.stdout.flush()
