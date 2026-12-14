"""Attempt A2: Lemma T with algebraically interpolated defects ("Theorem A2", memo section 3).

For a (1..C)-set S of PG(2,p), k = C-1, a line l with w = |S cap l| >= 1, V in S cap l and coordinates with
l = {z=0}, V = (0,1,0): for a direction R_m notin S the defect polynomial is
    E_m(X) = prod_c (X-c)^{(n_m(c)-1) mod k},   n_m(c) = |S cap {y = mx + c}|.
Theorem A2 applies to a set M' of directions on which E_m = Phi(X,m) for ONE polynomial Phi of total degree
d0 = deg_X Phi (coefficient of X^{d0-i} of degree <= i in m), and gives
    |M'| <= (e + (k-1) d0)(p+e) / (k e - (k-1) d0),     e = s - w - p.
This script measures, on the repo witnesses, the largest such M' (an upper bound: largest subset on which the
first coefficient a_1(m) is affine in m and, if d0 >= 2, a_2(m) is at most quadratic), against the bound.
Writes ../data/a2_defect_interp.json."""
import os, sys, json, itertools
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common


def inv3(Mx, p):
    import sympy
    return [[int(v) % p for v in row] for row in sympy.Matrix(Mx).inv_mod(p).tolist()]


def poly_from_roots(roots, p):
    c = [1]
    for r in roots:
        nc = c + [0]
        for i in range(1, len(nc)):
            nc[i] = (nc[i] - r * c[i - 1]) % p
        c = nc
    return c  # monic, c[i] = coefficient of X^{d-i}


def fits_degree(pts, deg, p):
    """largest subset of pts (list of (m, val)) lying on a polynomial of degree <= deg (exact, by enumeration
    of deg+1 point subsets; pts is small)."""
    n = len(pts)
    if n <= deg + 1:
        return list(range(n))
    best = list(range(deg + 1))
    for base in itertools.combinations(range(n), deg + 1):
        xs = [pts[i][0] for i in base]; ys = [pts[i][1] for i in base]
        on = []
        for j in range(n):
            x = pts[j][0]
            # Lagrange interpolation value at x
            v = 0
            for a in range(deg + 1):
                num, den = 1, 1
                for b in range(deg + 1):
                    if a != b:
                        num = num * (x - xs[b]) % p; den = den * (xs[a] - xs[b]) % p
                v = (v + ys[a] * num * pow(den, p - 2, p)) % p
            if v == pts[j][1] % p:
                on.append(j)
        if len(on) > len(best):
            best = on
    return best


def analyse(q, S):
    p = q
    G = common.plane(p)
    x = G.loads(S)
    C = int(x.max()); k = C - 1
    Sset = set(S)
    P = G.P
    out = []
    for l in range(G.N):
        w = int(x[l])
        on_l = list(G.Lpts[l])
        SV = [i for i in on_l if i in Sset]
        e = len(S) - w - p
        for V in SV[:2]:
            other = next(i for i in on_l if i != V)
            e3 = next(i for i in range(G.N) if not G.I[l, i])
            Mx = [[int(P[other][r]), int(P[V][r]), int(P[e3][r])] for r in range(3)]
            Mi = inv3(Mx, p)
            def new(i):
                v = [sum(Mi[r][c] * int(P[i][c]) for c in range(3)) % p for r in range(3)]
                return v
            aff = []
            dirs_in_S = set()
            for i in S:
                a, b, z = new(i)
                if z == 0:
                    if a != 0:
                        dirs_in_S.add(b * pow(a, p - 2, p) % p)
                    continue
                iz = pow(z, p - 2, p)
                aff.append((a * iz % p, b * iz % p))
            assert len(aff) == len(S) - w
            groups = defaultdict(list)
            degs = []
            for m in range(p):
                if m in dirs_in_S:
                    continue
                n = defaultdict(int)
                for a, b in aff:
                    n[(b - m * a) % p] += 1
                assert all(1 <= n[c] <= C for c in range(p))
                roots = []
                for c in range(p):
                    roots += [c] * ((n[c] - 1) % k)
                d0 = len(roots)
                degs.append(d0)
                groups[d0].append((m, poly_from_roots(roots, p)))
            best = {}
            for d0, lst in groups.items():
                if d0 == 0:
                    best[d0] = len(lst); continue
                pts1 = [(m, cf[1]) for m, cf in lst]
                sub = fits_degree(pts1, 1, p)
                if d0 >= 2 and len(sub) > 3:
                    pts2 = [(lst[j][0], lst[j][1][2]) for j in sub]
                    sub = [sub[j] for j in fits_degree(pts2, 2, p)]
                best[d0] = len(sub)
            for d0, b in best.items():
                h = (e + (k - 1) * d0) / k
                den = k * e - (k - 1) * d0
                bound = (e + (k - 1) * d0) * (p + e) / den if den > 0 else float('inf')
                out.append(dict(line=l, w=w, V=V, e=e, d0=d0, n_dirs=len(groups[d0]), Mprime=b,
                                bound=round(bound, 2), h=h, mean_defect_deg=sum(degs) / len(degs)))
    return C, out


if __name__ == '__main__':
    res = {}
    for lab, q, S in common.witnesses(maxper=1):
        if q in (9, 27):
            continue
        C, rows = analyse(q, S)
        if not rows:
            continue
        mx = max(rows, key=lambda r: r['Mprime'] / r['bound'])
        mx1 = max((r for r in rows if r['d0'] >= 1), key=lambda r: r['Mprime'])
        mx0 = max((r['Mprime'] for r in rows if r['d0'] == 0), default=0)
        md = sum(r['mean_defect_deg'] for r in rows) / len(rows)
        res[lab] = dict(q=q, s=len(S), C=C, max_pure=mx0, best_d0ge1=mx1, best_ratio=mx,
                        mean_defect_deg=md)
        print(lab, 'C', C, 's', len(S), '| max pure dirs', mx0, '| best d0>=1:', mx1['Mprime'], 'of', mx1['n_dirs'],
              'd0', mx1['d0'], 'bound', mx1['bound'], '| max Mprime/bound', round(mx['Mprime'] / mx['bound'], 3),
              '| mean deg E_m', round(md, 2))
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'a2_defect_interp.json'), 'w'), indent=1, default=int)
