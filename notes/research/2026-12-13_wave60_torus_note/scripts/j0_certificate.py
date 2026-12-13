#!/usr/bin/env python3
"""Exact j0(C) certificate and explicit constants kappa(C), xi(C) for the torus note.

Definitions (note.md, Section 6).
  For a polynomial F(x) = sum_i c_i (x)_i (falling-factorial basis) put
  g_F(mu) = sum_i c_i mu^i = E_{Poisson(mu)} F(X).
  F is VALID for C if F(x) >= 0 for x = 1..C.  If a law pi on {1..C} has factorial
  moments M_i, then sum_i c_i M_i = E_pi F >= 0.

  j0(C) = least j such that for every mu in [1, C] no law on {1..C} has factorial
  moments mu, mu^2, ..., mu^j.

Upper certificate (j0(C) <= j): a finite partition of [1/2, C] into closed rational
cells I, each with a valid F of degree <= j and an EXACT upper bound
  max_{mu in I} g_F(mu) <= -m_I < 0,
obtained from the exact Taylor expansion of g_F at the cell midpoint
(max <= d_0 + sum_{k>=1} |d_k| h^k, h = half width).  All arithmetic is in Fraction.
The family of F: F = x - 1, and F_R = sign * prod_{r in R}(x - r), R subset of {1..C},
|R| <= j, with a sign making F_R >= 0 on {1..C} (checked exactly).

Lower certificate (j0(C) > j0 - 1): a rational mu in [1, C] and an exact rational law
on {1..C} with factorial moments mu^i, i = 1..j0-1 (checked exactly).

Explicit constants (for Corollary C and Theorem R*), per cell I = [a, b] with its F:
  Psi_I  = sum_{i=2}^{j} |c_i| * 5(i+4) * (1.001 b)^i
  Psi'_I = sum_{i=2}^{j} |c_i| * i * (1.001 b)^i
  kappa(C) = min_I m_I / (2 Psi_I)          (window: t^j0 e^(j0-1) <= kappa sqrt(p))
  P1(C)    = max_I (2 Psi'_I / m_I + 1)     (p - 1 >= 2 Psi'/m)
  xi(C)    = min_I m_I / (2.02 |F(0)|)      (robust form: missed lines <= xi N)
Two passes: pass K chooses F to maximise m/Psi (Corollary C, cells in [1, C]);
pass R chooses F to maximise min(m/(2 Psi), m/(2.02|F(0)|)) on [1/2, C] (Theorem R*).

Usage: python3 j0_certificate.py Cmin Cmax  [> ../out/j0_certificate.txt]
Writes ../out/j0_certificate_C<C>.json (cells, polynomials, witness) for re-checking
with verify_j0_certificate.py.
"""
import sys, json, itertools, time
from fractions import Fraction as Fr

def stirling2_table(n):
    S = [[0] * (n + 1) for _ in range(n + 1)]
    S[0][0] = 1
    for k in range(1, n + 1):
        for i in range(1, k + 1):
            S[k][i] = i * S[k - 1][i] + S[k - 1][i - 1]
    return S

ST = stirling2_table(30)

def poly_from_roots(R, sign):
    a = [Fr(sign)]                     # coefficients in x^k, low to high
    for r in R:
        b = [Fr(0)] * (len(a) + 1)
        for k, ak in enumerate(a):
            b[k + 1] += ak
            b[k] -= r * ak
        a = b
    return a

def falling_coeffs(a):
    """monomial coeffs a_k -> falling-factorial coeffs c_i (x^k = sum_i S(k,i) (x)_i)."""
    c = [Fr(0)] * len(a)
    for k, ak in enumerate(a):
        if ak:
            for i in range(0, k + 1):
                c[i] += ak * ST[k][i]
    return c

def peval(c, x):
    v = Fr(0)
    for ci in reversed(c):
        v = v * x + ci
    return v

def taylor_shift(c, x0):
    """coefficients of g(x0 + y) in y."""
    d = list(c)
    n = len(d)
    for i in range(n):
        for k in range(n - 2, i - 1, -1):
            d[k] += x0 * d[k + 1]
    return d

def cell_max_bound(c, a, b):
    mid = (a + b) / 2
    h = (b - a) / 2
    d = taylor_shift(c, mid)
    bound = d[0]
    hk = Fr(1)
    for k in range(1, len(d)):
        hk *= h
        bound += abs(d[k]) * hk
    return bound

def valid_family(C, j):
    fam = []
    a = poly_from_roots([1], 1)                         # x - 1
    fam.append(('x-1', a))
    pts = list(range(1, C + 1))
    for size in range(2, j + 1):
        for R in itertools.combinations(pts, size):
            a = poly_from_roots(R, 1)
            vals = [peval(a, Fr(x)) for x in pts]
            if all(v >= 0 for v in vals):
                fam.append(('+' + ','.join(map(str, R)), a))
            if all(v <= 0 for v in vals):
                fam.append(('-' + ','.join(map(str, R)), [-u for u in a]))
    out = []
    for name, a in fam:
        c = falling_coeffs(a)
        # exact validity re-check
        assert all(peval(a, Fr(x)) >= 0 for x in pts), name
        out.append({'name': name, 'mono': a, 'fall': c, 'F0': a[0]})
    return out

def psi(c, b, j):
    bb = Fr(1001, 1000) * b
    P = Fr(0); P2 = Fr(0)
    for i in range(2, min(len(c), j + 1)):
        P += abs(c[i]) * 5 * (i + 4) * bb ** i
        P2 += abs(c[i]) * i * bb ** i
    return P, P2

def best_F(fam, j, a, b, mode):
    fm = float((a + b) / 2)
    cand = []
    for idx, F in enumerate(fam):
        if len(F['fall']) - 1 > j:
            continue
        v = sum(float(ci) * fm ** i for i, ci in enumerate(F['fall']))
        if v < 0:
            cand.append((v / max(1.0, F['w']), idx))
    best = None
    for v, idx in sorted(cand)[:12]:
        F = fam[idx]
        mb = cell_max_bound(F['fall'], a, b)
        if mb >= 0:
            continue
        m = -mb
        P, P2 = psi(F['fall'], b, j)
        kap = m / (2 * P) if P > 0 else Fr(10 ** 9)
        if mode == 'K':
            score = kap
        else:
            score = min(kap, m / (Fr(202, 100) * abs(F['F0'])))
        if best is None or score > best['score']:
            best = {'a': a, 'b': b, 'F': idx, 'm': m, 'Psi': P, 'Psi2': P2, 'score': score}
    return best

def cover(C, j, fam, lo, mode, maxdepth=40, ncell0=64, improve=1200):
    """adaptive partition of [lo, C]; returns (cells, None) or (None, failing cell)."""
    for F in fam:
        F['w'] = sum(abs(float(u)) for u in F['fall'])
    cells = []
    stack = []
    edges = [lo + (Fr(C) - lo) * k / ncell0 for k in range(ncell0 + 1)]
    for a, b in zip(edges[:-1], edges[1:]):
        stack.append((a, b, 0))
    stack.reverse()
    while stack:
        a, b, dep = stack.pop()
        best = best_F(fam, j, a, b, mode)
        if best is None:
            if dep >= maxdepth:
                return None, (a, b)
            stack.append(((a + b) / 2, b, dep + 1))
            stack.append((a, (a + b) / 2, dep + 1))
            continue
        cells.append(best)
    # improve the worst cell by splitting while it helps
    frozen = set()
    for _ in range(improve):
        live = [k for k in range(len(cells)) if k not in frozen]
        if not live:
            break
        k = min(live, key=lambda k: cells[k]['score'])
        c = cells[k]
        mid = (c['a'] + c['b']) / 2
        L = best_F(fam, j, c['a'], mid, mode)
        R = best_F(fam, j, mid, c['b'], mode)
        if L is None or R is None or min(L['score'], R['score']) <= c['score']:
            frozen.add(k)
            continue
        cells[k] = L
        cells.insert(k + 1, R)
        frozen = {f if f < k + 1 else f + 1 for f in frozen}
    return cells, None

def lp_feasible_mu(C, j):
    import numpy as np
    from scipy.optimize import linprog
    xs = np.arange(1, C + 1)
    feas = []
    for mu in np.linspace(1, C, 4001):
        A = [np.ones(C)]
        bvec = [1.0]
        for i in range(1, j + 1):
            ff = np.ones(C)
            for r in range(i):
                ff = ff * (xs - r)
            A.append(ff)
            bvec.append(mu ** i)
        res = linprog(np.zeros(C), A_eq=np.array(A), b_eq=np.array(bvec), bounds=[(0, None)] * C, method='highs')
        if res.status == 0:
            feas.append(mu)
    return feas

def exact_witness(C, j, mu):
    """exact law on {1..C} with factorial moments mu^i, i<=j, or None."""
    nrow = j + 1
    rows = []
    for i in range(0, j + 1):
        row = []
        for x in range(1, C + 1):
            v = 1
            for r in range(i):
                v *= (x - r)
            row.append(Fr(v))
        rows.append((row, mu ** i))
    for k in range(1, nrow + 1):
        for supp in itertools.combinations(range(C), k):
            # solve rows restricted to supp (nrow x k), least-squares-free: Gaussian elimination
            M = [[rows[r][0][c] for c in supp] + [rows[r][1]] for r in range(nrow)]
            piv_cols = []
            rr = 0
            for col in range(k):
                pr = None
                for r in range(rr, nrow):
                    if M[r][col] != 0:
                        pr = r; break
                if pr is None:
                    continue
                M[rr], M[pr] = M[pr], M[rr]
                pv = M[rr][col]
                M[rr] = [u / pv for u in M[rr]]
                for r in range(nrow):
                    if r != rr and M[r][col] != 0:
                        f = M[r][col]
                        M[r] = [u - f * w for u, w in zip(M[r], M[rr])]
                piv_cols.append(col)
                rr += 1
            if any(M[r][k] != 0 for r in range(rr, nrow)):
                continue  # inconsistent
            if rr < k:
                continue  # not unique, skip
            w = [Fr(0)] * k
            for r, col in enumerate(piv_cols):
                w[col] = M[r][k]
            if all(u >= 0 for u in w):
                law = [Fr(0)] * C
                for c, u in zip(supp, w):
                    law[c] = u
                # exact check
                for i in range(0, j + 1):
                    s = sum(law[x - 1] * Fr(rows[i][0][x - 1]) for x in range(1, C + 1))
                    assert s == mu ** i
                return law
    return None

def fr2s(x):
    return '%d/%d' % (x.numerator, x.denominator)

def main():
    Cmin, Cmax = int(sys.argv[1]), int(sys.argv[2])
    for C in range(Cmin, Cmax + 1):
        t0 = time.time()
        # find least j with a cover of [1, C]
        j = 2
        while True:
            fam = valid_family(C, j)
            cells, fail = cover(C, j, fam, Fr(1), 'K', maxdepth=30)
            if cells is not None:
                break
            print('C=%d j=%d: no cover (stuck near mu in [%.6f, %.6f])' % (C, j, float(fail[0]), float(fail[1])), flush=True)
            j += 1
        j0 = j
        kap = min(c['m'] / (2 * c['Psi']) for c in cells if c['Psi'] > 0)
        P1 = max(2 * c['Psi2'] / c['m'] + 1 for c in cells)
        # lower witness at j0-1
        feas = lp_feasible_mu(C, j0 - 1)
        wit = None
        tries = []
        if feas:
            mid = feas[len(feas) // 2]
            for den in [1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 25, 50, 100, 1000]:
                tries.append(Fr(round(mid * den), den))
        tries += sorted({Fr(a, d) for d in range(1, 13) for a in range(d, C * d + 1)})
        for muq in tries:
            if 1 <= muq <= C:
                law = exact_witness(C, j0 - 1, muq)
                if law is not None:
                    wit = (muq, law)
                    break
        # robust pass on [1/2, C]
        fam_r = valid_family(C, j0)
        cells_r, fail_r = cover(C, j0, fam_r, Fr(1, 2), 'R', maxdepth=34)
        if cells_r is None:
            xi = None; kap_r = None
        else:
            xi = min(c['m'] / (Fr(202, 100) * abs(fam_r[c['F']]['F0'])) for c in cells_r)
            kap_r = min(c['m'] / (2 * c['Psi']) for c in cells_r if c['Psi'] > 0)
            P1r = max(2 * c['Psi2'] / c['m'] + 1 for c in cells_r)
        print('C=%2d  j0=%d  cells=%d  kappa=%.3e  P1=%.3e  | robust cells=%s kappa_R=%s xi=%s P1_R=%s | witness at j0-1: %s  (%.1fs)' % (
            C, j0, len(cells), float(kap), float(P1),
            len(cells_r) if cells_r else None,
            '%.3e' % float(kap_r) if kap_r else None,
            '%.3e' % float(xi) if xi else None,
            '%.3e' % float(P1r) if cells_r else None,
            ('mu=%s law=[%s]' % (fr2s(wit[0]), ', '.join(fr2s(u) for u in wit[1]))) if wit else 'NONE',
            time.time() - t0), flush=True)
        js = {'C': C, 'j0': j0,
              'family': [{'name': F['name'], 'mono': [fr2s(u) for u in F['mono']]} for F in fam],
              'cells': [{'a': fr2s(c['a']), 'b': fr2s(c['b']), 'F': c['F']} for c in cells],
              'family_R': [{'name': F['name'], 'mono': [fr2s(u) for u in F['mono']]} for F in fam_r],
              'cells_R': [{'a': fr2s(c['a']), 'b': fr2s(c['b']), 'F': c['F']} for c in (cells_r or [])],
              'witness': {'mu': fr2s(wit[0]), 'law': [fr2s(u) for u in wit[1]]} if wit else None}
        with open('../out/j0_certificate_C%d.json' % C, 'w') as f:
            json.dump(js, f)

if __name__ == '__main__':
    main()
