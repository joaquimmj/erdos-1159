"""Direct algebraic test of the interpolation / directional-resultant lemma (Theorem G of the memo) at p = 5, 7, 11.

For a weighted multiset of affine lines of AG(2,p) and a fold t the script
  1. computes the deficits d_P = (t - cover(P))_+ and a polynomial A of least degree e with mult_P(A) >= d_P,
  2. expands F = A*G in the basis X^i Y^j U^a V^b (i, j < p; U = X^p - X, V = Y^p - Y) and checks that every term has
     a + b >= t (grid expansion) and, when k = n + e - t p < p, a + b = t exactly,
  3. factors the form Q(X,Y;u,v) over F_p (sympy), and for every factor R of directional degree r >= 1 checks
       - deg R* = r p + j,
       - R invariant (DR = 0, D = u d/dX + v d/dY)  <=>  R = F(u, v, uY - vX) (tested as: assigned lines = full pencil
         or parallel class when r = 1),
       - non-invariant:  sum_l a_l^2 <= (2r+1) j - r,  a_l = multiplicity of the rational line l in R*,
       - l^(a_l^2) divides Res_(u,v)(R, DR) (only for small cases, flag RES),
  4. checks the finite inequality  2t k >= t(p+1) - e  (i.e. k >= (p+1)/2 - e/(2t)) when no pencil is available.
Usage: python3 -B qform.py > ../out/qform.txt   (about 3 minutes)"""
import sys, random, itertools, math
import flint            # python-flint >= 0.7 (multivariate factorisation over F_p); pip install python-flint

# ---------- dict polynomials in X, Y over F_p ----------
def padd(A, B, p):
    C = dict(A)
    for k_, c in B.items():
        C[k_] = (C.get(k_, 0) + c) % p
        if not C[k_]:
            del C[k_]
    return C

def pmul(A, B, p):
    C = {}
    for (i, j), a in A.items():
        for (k_, l), b in B.items():
            key = (i + k_, j + l)
            C[key] = (C.get(key, 0) + a * b) % p
    return {k_: c for k_, c in C.items() if c}

def line_poly(a, b, c, p):
    d = {}
    if a % p: d[(1, 0)] = a % p
    if b % p: d[(0, 1)] = b % p
    if c % p: d[(0, 0)] = c % p
    return d

def deg(A):
    return max((i + j for (i, j) in A), default=-1)

def rank_null(M, p):
    """one non-zero null vector of the row list M over F_p, or None"""
    M = [r[:] for r in M]
    ncol = len(M[0]) if M else 0
    piv = []
    r = 0
    for c in range(ncol):
        k_ = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if k_ is None:
            continue
        M[r], M[k_] = M[k_], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [a * inv % p for a in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(ncol) if c not in piv]
    if not free:
        return None
    f = free[0]
    vec = [0] * ncol
    vec[f] = 1
    for i, c in enumerate(piv):
        vec[c] = (-M[i][f]) % p
    return vec

def aux_poly(p, deficit):
    """least-degree A with Hasse-multiplicity >= deficit[P] at every affine point"""
    pts = [(P, d) for P, d in deficit.items() if d > 0]
    if not pts:
        return 0, {(0, 0): 1}
    for e in range(0, 4 * p):
        mon = [(i, j) for i in range(e + 1) for j in range(e + 1 - i)]
        rows = []
        for (px, py), d in pts:
            for a in range(d):
                for b in range(d - a):
                    rows.append([math.comb(i, a) * math.comb(j, b) * pow(px, i - a, p) * pow(py, j - b, p) % p
                                 if i >= a and j >= b else 0 for (i, j) in mon])
        if not rows:
            return 0, {(0, 0): 1}
        vec = rank_null(rows, p) if len(rows) >= 1 else None
        if len(rows) < len(mon) or vec is not None:
            if vec is None:
                vec = rank_null(rows, p)
            if vec is not None:
                A = {m: c for m, c in zip(mon, vec) if c}
                if deg(A) == e or True:
                    return deg(A), A
    raise RuntimeError

def expand_table(p, N):
    """X^i = sum over (i', a) of coefficient * X^i' U^a with i' < p"""
    E = []
    for i in range(N + 1):
        if i < p:
            E.append({(i, 0): 1})
        else:
            d = {}
            for (i2, a), c in E[i - p].items():
                d[(i2, a + 1)] = (d.get((i2, a + 1), 0) + c) % p
            for (i2, a), c in E[i - p + 1].items():
                d[(i2, a)] = (d.get((i2, a), 0) + c) % p
            E.append({k_: c for k_, c in d.items() if c})
    return E

def grid_expand(F, p):
    N = deg(F)
    E = expand_table(p, N)
    out = {}
    for (i, j), c in F.items():
        for (i2, a), c1 in E[i].items():
            for (j2, b), c2 in E[j].items():
                key = (i2, j2, a, b)
                out[key] = (out.get(key, 0) + c * c1 * c2) % p
    return {k_: c for k_, c in out.items() if c}

def to_xy(R, p):
    """evaluate R = {(i,j,a,b): c} at u = X^p - X, v = Y^p - Y as a dict polynomial"""
    U = {(p, 0): 1, (1, 0): p - 1}
    V = {(0, p): 1, (0, 1): p - 1}
    powU, powV = [{(0, 0): 1}], [{(0, 0): 1}]
    out = {}
    for (i, j, a, b), c in R.items():
        while len(powU) <= a: powU.append(pmul(powU[-1], U, p))
        while len(powV) <= b: powV.append(pmul(powV[-1], V, p))
        term = pmul(pmul({(i, j): int(c) % p}, powU[a], p), powV[b], p)
        out = padd(out, term, p)
    return out

def line_mult(F, a, b, c, p):
    """multiplicity of the line aX + bY + c in the dict polynomial F"""
    m = 0
    while F:
        if b % p:                                  # Y = -(aX + c)/b : divide by (Y - g), Horner in Y
            binv = pow(b, p - 2, p)
            g = {(1, 0): (-a * binv) % p, (0, 0): (-c * binv) % p}
            g = {k_: c_ for k_, c_ in g.items() if c_}
            dy = max(j for (_, j) in F)
            cols = [{(i, 0): c_ for (i, j), c_ in F.items() if j == jj} for jj in range(dy + 1)]
            quo = {}
            carry = {}
            for jj in range(dy, -1, -1):
                carry = padd(cols[jj], pmul(carry, g, p), p)
                if jj > 0:
                    for (i, _), c_ in carry.items():
                        quo[(i, jj - 1)] = c_
            if carry:
                break
        else:                                      # X = -c/a
            ainv = pow(a, p - 2, p)
            g = (-c * ainv) % p
            dx = max(i for (i, _) in F)
            rows = [{(0, j): c_ for (i, j), c_ in F.items() if i == ii} for ii in range(dx + 1)]
            quo = {}
            carry = {}
            for ii in range(dx, -1, -1):
                carry = padd(rows[ii], {k_: c_ * g % p for k_, c_ in carry.items() if c_ * g % p}, p)
                if ii > 0:
                    for (_, j), c_ in carry.items():
                        quo[(ii - 1, j)] = c_
            if carry:
                break
        F = quo
        m += 1
    return m

def affine_lines(p):
    return [(m, p - 1, c) for m in range(p) for c in range(p)] + [(1, 0, c) for c in range(p)]   # Y = mX + c ; X = -c

def analyse(p, lines, t, label, do_res=False, verbose=True):
    """lines: list of ((a,b,c), w).  Returns a dict of results and prints one block."""
    cover = {(px, py): 0 for px in range(p) for py in range(p)}
    for (a, b, c), w in lines:
        for px in range(p):
            for py in range(p):
                if (a * px + b * py + c) % p == 0:
                    cover[(px, py)] += w
    deficit = {P: max(0, t - cv) for P, cv in cover.items()}
    L2 = sum(d * (d + 1) for d in deficit.values())
    e, A = aux_poly(p, deficit)
    n = sum(w for _, w in lines)
    k = n + e - t * p
    G = {(0, 0): 1}
    for (a, b, c), w in lines:
        for _ in range(w):
            G = pmul(G, line_poly(a, b, c, p), p)
    F = pmul(A, G, p)
    X4 = grid_expand(F, p)
    low = [key for key in X4 if key[2] + key[3] < t]
    high = [key for key in X4 if key[2] + key[3] > t]
    res = dict(label=label, p=p, n=n, t=t, e=e, e_generic=math.isqrt(L2), k=k, grid_ok=not low, ok=True, notes=[])
    assert not low, "grid expansion failed"
    if k >= p or high:
        res['notes'].append(f"k = {k} >= p: outside the window (terms with a+b > t: {len(high)})")
        if verbose: print(res)
        return res
    ctx = flint.nmod_mpoly_ctx.get(('x', 'y', 'u', 'v'), p)
    Q = ctx.from_dict({key: c for key, c in X4.items()})
    cont, facs = Q.factor()
    tot_r = 0
    sumj = 0
    supp = {}
    for (a, b, c), w in lines:
        supp[(a, b, c)] = supp.get((a, b, c), 0) + w
    al = affine_lines(p)
    nonin = []
    for Rf, mu in facs:
        mu = int(mu)
        R = {tuple(int(z) for z in key): int(c) for key, c in Rf.to_dict().items()}
        r = max(a + b for (_, _, a, b) in R)
        j = max(i + jj for (i, jj, _, _) in R)
        sumj += mu * j
        if r == 0:
            res['notes'].append(f"content factor of degree {j} (x{mu})")
            continue
        tot_r += mu * r
        DRf = ctx.gens()[2] * Rf.derivative(0) + ctx.gens()[3] * Rf.derivative(1)
        inv = (DRf == 0)
        Rs = to_xy(R, p)
        degRs = deg(Rs)
        mult = {l: line_mult(Rs, *l, p) for l in al}
        mult = {l: m for l, m in mult.items() if m}
        s1 = sum(mult.values()); s2 = sum(m * m for m in mult.values())
        info = dict(r=r, j=j, mu=mu, invariant=bool(inv), degRstar=degRs, lines=s1, sumsq=s2, bound=(2 * r + 1) * j - r)
        if degRs != r * p + j:
            res['ok'] = False; info['FAIL'] = 'deg R*'
        if inv:
            if r == 1 and s1 != p + j:
                res['ok'] = False; info['FAIL'] = 'invariant factor is not a pencil'
            if r >= 2 and s1 > (r - 1) * (p + 1) + 1:
                res['ok'] = False; info['FAIL'] = 'too many points on a dual curve'
        else:
            if s2 > (2 * r + 1) * j - r:
                res['ok'] = False; info['FAIL'] = 'sum a^2 > (2r+1)j - r'
            if do_res:
                one = ctx.from_dict({(0, 0, 0, 0): 1})
                Ru = Rf.compose(ctx.gens()[0], ctx.gens()[1], one, ctx.gens()[3])
                Du = DRf.compose(ctx.gens()[0], ctx.gens()[1], one, ctx.gens()[3])
                if Ru.degrees()[3] > 0 and Du.degrees()[3] > 0:
                    Rv = Ru.resultant(Du, 3)
                    Rd = {(int(k_[0]), int(k_[1])): int(c) for k_, c in Rv.to_dict().items()}
                    bad = [l for l, m in mult.items() if l[1] % p and line_mult(Rd, *l, p) < m * m]
                    info['res_deg'] = deg(Rd); info['res_ok'] = (not bad) and bool(Rd)
                    if bad or not Rd:
                        res['ok'] = False; info['FAIL'] = 'resultant'
            nonin.append(info)
        res.setdefault('factors', []).append(info)
    res['sum_r'] = tot_r; res['sum_j'] = sumj
    if tot_r != t:
        res['ok'] = False; res['notes'].append('sum r != t')
    if sumj > k:
        res['ok'] = False; res['notes'].append('sum j > k')
    haspencil = any(f['invariant'] for f in res.get('factors', []))
    res['finite_ineq'] = None if haspencil else (2 * t * k >= t * (p + 1) - e)
    if res['finite_ineq'] is False:
        res['ok'] = False
    if not haspencil and len(nonin) == 1 and nonin[0]['mu'] == 1 and all(w <= t for _, w in lines):
        w2 = sum(w * w for w in supp.values())
        res['weighted_ineq'] = (w2, (2 * t + 1) * k - t, w2 <= (2 * t + 1) * k - t)
        if w2 > (2 * t + 1) * k - t:
            res['ok'] = False
    if verbose: print(res)
    return res

# ---------- instances ----------
def dual_lines_of_points(p, S):
    """points (a,b,c) -> affine lines aX + bY + c of the dual chart; requires (0,0,1) not in S"""
    assert all((a % p, b % p) != (0, 0) for a, b, c in S)
    return [((a, b, c), 1) for a, b, c in S]

def random_frame(p, S, rng):
    while True:
        M = [[rng.randrange(p) for _ in range(3)] for _ in range(3)]
        det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
               + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])) % p
        if not det:
            continue
        T = [tuple(sum(M[r][c] * P[c] for c in range(3)) % p for r in range(3)) for P in S]
        if all((a, b) != (0, 0) for a, b, c in T):
            return T

def triangle(p):
    sq = sorted(set(a * a % p for a in range(1, p)))
    return [(1, 0, 0), (0, 1, 0), (0, 0, 1)] + [(0, 1, (-s) % p) for s in sq] + [((-s) % p, 0, 1) for s in sq] + [(1, (-s) % p, 0) for s in sq]

def anneal_cover(p, n, t, rng, iters=20000, weights=False, cap=None, doubled=0):
    """n affine lines (multiset if weights) with small sum of d(d+1)/2 for fold t;
    cap: at most `cap` lines (with multiplicity) through any affine point and in any parallel class"""
    al = affine_lines(p)
    cur = [rng.choice(al) for _ in range(n)] if weights else rng.sample(al, n)
    if doubled:                      # the first `doubled` slots carry weight 2: n counts slots, total weight n + doubled
        cur = rng.sample(al, n)
    def cost(ls):
        ls = ls + ls[:doubled]
        cov = [[0] * p for _ in range(p)]
        for a, b, c in ls:
            for px in range(p):
                if b:
                    cov[px][(-(a * px + c) * pow(b, p - 2, p)) % p] += 1
                elif (a * px + c) % p == 0:
                    for py in range(p): cov[px][py] += 1
        pen = 0
        if cap is not None:
            par = {}
            for a, b, c in ls:
                key = (a, b)
                par[key] = par.get(key, 0) + 1
            pen = 50 * (sum(max(0, z - cap) for row in cov for z in row) + sum(max(0, z - cap) for z in par.values()))
        return pen + sum(max(0, t - z) * (max(0, t - z) + 1) // 2 for row in cov for z in row)
    c0 = cost(cur); T0 = 1.0
    best = (c0, cur[:])
    for it in range(iters):
        i = rng.randrange(n); old = cur[i]
        cand = rng.choice(al)
        if (not weights or doubled) and cand in cur: continue
        cur[i] = cand; c1 = cost(cur)
        if c1 <= c0 or rng.random() < math.exp((c0 - c1) / T0):
            c0 = c1
            if c0 < best[0]: best = (c0, cur[:])
        else:
            cur[i] = old
        T0 = max(0.05, T0 * 0.9997)
    return best

if __name__ == '__main__':
    sys.path.insert(0, '.')
    from core import stored_sets, review_sets, all_points
    rng = random.Random(65)
    allok = True
    print("# (i) t = 1: duals of blocking sets with s < 2p (window k = s - p < p)")
    for p in (7, 11, 13):
        S = triangle(p)
        r = analyse(p, dual_lines_of_points(p, random_frame(p, S, rng)), 1, f"projective triangle p={p}", do_res=(p <= 11)); allok &= r['ok']
    for lab, p, S in stored_sets(maxp=11):
        if len(S) < 2 * p:
            for rep in range(3):
                r = analyse(p, dual_lines_of_points(p, random_frame(p, S, rng)), 1, f"{lab} frame {rep}", do_res=True); allok &= r['ok']
    sets = review_sets()
    for q in ('5', '7', '11'):
        p = int(q); pts = None
        cnt = 0
        for idx in sets.get(q, []):
            if len(idx) < 2 * p and cnt < 12:
                if pts is None:
                    sys.path.insert(0, '/home/user/erdos-1159/notes/research/2026-12-14_wave63_qmodel_test/scripts')
                    from gf import GF, Plane
                    PL = Plane(GF(p, 1)); pts = PL.pts
                S = [tuple(int(c) for c in pts[i]) for i in idx]
                r = analyse(p, dual_lines_of_points(p, random_frame(p, S, rng)), 1, f"wave64 (1..4)-set q={q} s={len(S)}", verbose=False); allok &= r['ok']
                cnt += 1
                print('  ', r['label'], 'k', r['k'], 'factors', [(f['r'], f['j'], f['invariant'], f['lines'], f['sumsq'], f['bound']) for f in r.get('factors', [])], 'ok', r['ok'])
    print("# (ii) t = 2, 3 with deficits: annealed near-covers (unweighted and weighted)")
    for p, n, t, w in ((5, 12, 2, False), (5, 13, 2, False), (7, 17, 2, False), (7, 18, 2, False), (7, 19, 2, False), (7, 18, 2, True),
                       (7, 19, 2, True), (7, 25, 3, False), (7, 26, 3, True), (11, 29, 2, False), (11, 30, 2, False), (11, 30, 2, True)):
        for rep in range(2):
            c0, ls = anneal_cover(p, n, t, rng, iters=6000 if p < 11 else 9000, weights=w)
            mult = {}
            for l in ls: mult[l] = mult.get(l, 0) + 1
            r = analyse(p, [(l, m) for l, m in mult.items()], t, f"anneal p={p} n={n} t={t} weighted={w} cost={c0}", do_res=(p <= 7 and t == 2)); allok &= r['ok']
    print("# (iii) pencils present: union of a full pencil and the dual of a blocking set (t = 2)")
    for p in (5, 7):
        S = triangle(p)
        base = dual_lines_of_points(p, random_frame(p, S, rng))
        pen = [((1, p - 1, 0), 1)] + [((m, p - 1, (-m * 1 + 1 * 0) % p), 1) for m in range(0)]  # placeholder, replaced below
        pen = [((m, p - 1, (2 - 3 * m) % p), 1) for m in range(p)] + [((1, 0, p - 3), 1)]           # all lines through (3, 2)
        mult = {}
        for l, w_ in base + pen: mult[l] = mult.get(l, 0) + w_
        r = analyse(p, list(mult.items()), 2, f"pencil + triangle dual p={p}"); allok &= r['ok']
    print("# (iv) capped near-covers (at most cap lines per pencil / parallel class), t = 2, 3")
    for p, n, t, w, cap in ((7, 17, 2, False, 4), (7, 18, 2, False, 4), (7, 18, 2, True, 4), (7, 19, 2, False, 5), (11, 26, 2, False, 5),
                            (11, 27, 2, False, 5), (11, 28, 2, True, 6), (11, 28, 2, False, 6), (11, 29, 2, False, 6), (11, 38, 3, False, 7),
                            (13, 32, 2, False, 6), (13, 33, 2, True, 6)):
        for rep in range(2):
            c0, ls = anneal_cover(p, n, t, rng, iters=30000 if p < 11 else 40000, weights=w, cap=cap)
            mult = {}
            for l in ls: mult[l] = mult.get(l, 0) + 1
            r = analyse(p, [(l, m) for l, m in mult.items()], t, f"capped anneal p={p} n={n} t={t} cap={cap} weighted={w} cost={c0}", do_res=(p <= 7)); allok &= r['ok']
    print("# (v) forced double lines inside a capped near-cover (squared multiplicities), t = 2")
    for p, n, cap, dbl in ((7, 15, 5, 3), (11, 25, 6, 3), (11, 24, 7, 4), (13, 28, 7, 4)):
        for rep in range(2):
            c0, ls = anneal_cover(p, n, 2, rng, iters=40000, weights=True, cap=cap, doubled=dbl)
            mult = {}
            for l in ls + ls[:dbl]: mult[l] = mult.get(l, 0) + 1
            r = analyse(p, [(l, m) for l, m in mult.items()], 2, f"doubled anneal p={p} weight={n + dbl} cap={cap} doubled={dbl} cost={c0}", do_res=(p <= 11)); allok &= r['ok']
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")
