"""Checks Lemmas P (pencil) and Delta (discriminant) of NOTE.md on a real set, both
(i) the counting consequences and (ii) the algebra behind them (polynomials computed explicitly).
usage: python3 check_real.py file p [--algebra]"""
import sys
from geom import *

def inv3(M, p):
    a, b, c = M[0]; d, e, f = M[1]; g, h, i = M[2]
    det = (a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)) % p
    assert det
    di = pow(det, -1, p)
    adj = [[e*i-f*h, c*h-b*i, b*f-c*e], [f*g-d*i, a*i-c*g, c*d-a*f], [d*h-e*g, b*g-a*h, a*e-b*d]]
    return [[x*di % p for x in r] for r in adj]

def apply(M, P, p):
    return norm([sum(M[r][j]*P[j] for j in range(3)) for r in range(3)], p)

def frame(cols, p):
    """M with M*cols[0] ~ (1,0,0), M*cols[1] ~ (0,1,0), M*cols[2] ~ (0,0,1)."""
    return inv3([[cols[j][r] for j in range(3)] for r in range(3)], p)

def lemmaP_bounds(s, p):
    e = s - p - 1
    return e

def check(S, p, algebra):
    pts, size, v = structure(S, p); s = len(S)
    t = [sum(1 for L in pts if size[L] == i) for i in range(5)]
    assert t[0] == 0 and max(size.values()) <= 4
    bad = 0
    # ---- Lemma P (counting form) on every P in S
    e = s - p - 1
    for P in S:
        v1, v2, v3, v4 = v[P]
        if v1 == 0: continue  # not essential (set not minimal): lemma does not apply
        ok = v1 >= 1 and v2 + v3 + v4 <= e + 1
        ok &= (v3 + v4 <= e) if e % p else (v3 + v4 <= e - 1 or v2 == 0)
        ok &= (v4 <= e - 1) if (e*(e-1)) % p else (v4 <= e - 2 or v3 == 0)
        if not ok: bad += 1; print('Lemma P FAILS at', P, v[P])
    # ---- Lemma Delta (counting form) on every line
    nD = 0
    for L in pts:
        w = size[L]; ew = s - w - p
        if not (0 <= ew <= p - 2 and s < 3*p + 3 - 2*w): continue
        lhs = sum(max(size[L2] - 2, 0) for R in pts if on(L, R, p) and R not in S
                  for L2 in pts if L2 != L and on(L2, R, p))
        beta = t[3] + 2*t[4] + (w-1)*(w-2) - w*(s-p-2) - ew*(ew-1)
        sv1 = sum(v[Q][0] for Q in S if on(L, Q, p))
        formula = t[3] + 2*t[4] + (w-1)*(w-2) - sum(v[Q][2] + 2*v[Q][3] for Q in S if on(L, Q, p))
        assert formula == lhs, (lhs, formula)
        nD += 1
        if lhs > ew*(ew-1) or sv1 < beta: bad += 1; print('Lemma Delta FAILS on line', L, w, lhs, ew*(ew-1))
    print(f'p={p} s={s} t={t[1:]}: Lemma P checked on {s} points, Lemma Delta on {nD} lines, failures {bad}')
    if algebra: bad += algebra_checks(S, p, pts, size, v)
    return bad

def algebra_checks(S, p, pts, size, v):
    s = len(S); bad = 0; nP = nD = 0
    # Lemma P: g(X) = prod_{b in S\P} (b0 X + b1) in a frame with P=(0,0,1) and x=0 a tangent at P
    for P in S:
        if v[P][0] == 0: continue  # Lemma P is about essential points
        T = next(L for L in pts if on(L, P, p) and size[L] == 1)
        Q = next(R for R in pts if on(T, R, p) and R != P)
        Rr = next(R for R in pts if not on(T, R, p))
        M = frame([Rr, Q, P], p)
        g = [1]
        for B in S - {P}:
            b = apply(M, B, p); g = pmul(g, [b[1], b[0]], p)
        e = s - 1 - p
        g += [0] * (s - len(g))
        assert len(g) == p + e + 1 and g[-1] != 0
        assert all(g[i] == 0 for i in range(e + 1, p)), 'not lacunary'
        a, b = g[p:], g[:min(e + 1, p)]
        def der(f, k):
            for _ in range(k): f = [i*f[i] % p for i in range(1, len(f))]
            return f
        h = [padd(pmul([0, 1], der(a, k), p), der(b, k), p) for k in range(3)]
        mult = {x: 0 for x in range(p)}
        for x in range(p):
            f = list(g)
            while peval(f, x, p) == 0: f = pdivexact(f, [(-x) % p, 1], p); mult[x] += 1
        for j in (1, 2, 3):
            D = [x for x in range(p) if mult[x] >= j]
            assert all(peval(h[k], x, p) == 0 for x in D for k in range(j)), 'h_k does not vanish'
            assert len(D) == [v[P][1] + v[P][2] + v[P][3], v[P][2] + v[P][3], v[P][3]][j-1]
            if h[j-1]: assert len(D) <= len(h[j-1]) - 1
        nP += 1
    # Lemma Delta: Redei polynomial with a w-secant at infinity, vertical = a point of it in S
    for L in pts:
        w = size[L]; e = s - w - p
        if not (0 <= e <= p - 2 and s < 3*p + 3 - 2*w): continue
        V = next(R for R in S if on(L, R, p)); U = next(R for R in pts if on(L, R, p) and R != V)
        O = next(R for R in pts if not on(L, R, p))
        M = frame([U, V, O], p)
        A = []
        for B in S:
            b = apply(M, B, p)
            if b[2]: zi = pow(b[2], -1, p); A.append((b[0]*zi % p, b[1]*zi % p))
            else: assert on(L, B, p)
        assert len(A) == p + e
        R = [[1]]  # X-coeffs (low first) of polynomials in Y
        for a_, b_ in A:  # factor X + (aY - b)
            lin = trim([(-b_) % p, a_ % p])
            new = [[] for _ in range(len(R) + 1)]
            for i, c in enumerate(R):
                new[i + 1] = padd(new[i + 1], c, p); new[i] = padd(new[i], pmul(c, lin, p), p)
            R = new
        G = R[p:p + e + 1]
        assert all(len(c) - 1 <= e - i for i, c in enumerate(G))  # deg sigma_j <= j
        Mdir = [m for m in range(p) if norm((1, m, 0), p) not in {apply(M, B, p) for B in S}]
        assert len(Mdir) == p + 1 - w
        lhs = 0
        for m in Mdir:
            cnt = {c: sum(1 for a_, b_ in A if (b_ - m*a_) % p == c) for c in range(p)}
            assert min(cnt.values()) >= 1
            prod = [1]
            for c in range(p):
                for _ in range(cnt[c] - 1): prod = pmul(prod, [(-c) % p, 1], p)
            assert [peval(cf, m, p) for cf in G] == prod + [0]*(e + 1 - len(prod)), 'G(X,m) wrong'
            lhs += sum(max(cnt[c] - 2, 0) for c in range(p))
        GX = [pmul([i], G[i], p) for i in range(1, e + 1)]
        D = resultant(G, GX, p)
        assert D, 'discriminant vanishes identically'
        assert len(D) - 1 <= e*(e-1)
        tot = 0
        for m in Mdir:
            cnt = {c: sum(1 for a_, b_ in A if (b_ - m*a_) % p == c) for c in range(p)}
            o = ordat(D, m, p); need = sum(max(cnt[c] - 2, 0) for c in range(p))
            assert o >= need, ('ord', m, o, need)
            tot += o
        assert lhs <= tot <= len(D) - 1
        nD += 1
    print(f'  algebra: Lemma P polynomials checked at {nP} points, Delta discriminants on {nD} lines')
    return bad

if __name__ == '__main__':
    p = int(sys.argv[2])
    sys.exit(1 if check(load(sys.argv[1], p), p, '--algebra' in sys.argv) else 0)
