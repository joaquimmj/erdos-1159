"""Checks of the structural statements of the memo (Prop E, Prop C3, Prop F).
 (a) Prop C3 (char p | k): on the q = 9, 27 sets (k = 3), for every clean direction psi_j(m) = sum eps c^j equals
     pi_j(m) = sum (n-1) c^j, and pi_j(m) = sum_{(a,b) in A} (b - a m)^j (degree <= j in m), j = 1..q-2.
 (b) Prop E (p prime, p not | k): on every cofactor-free aligned set M' found by s3 (|M'| >= 3), the C-line
     polynomials prod_{n_m(c)=C}(X - c) also have coefficient i of degree <= i in m for all i (and conversely).
 (c) Prop F (free weights, j = 1): on each line with >= 4 clean directions, the space of (alpha,beta,gamma) in F_p^3
     with m -> sum_c (alpha [n=2] + beta [n=3] + gamma [n=4]) c affine on the clean directions; it always contains
     (1,2,3) (the weight n-1); reported: #lines where its dimension is >= 2.
Writes ../data/s7_identities.json."""
import os, sys, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import common
from s3_align import max_fit, line_data

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
res = {}
W = common.witnesses()
for f in sorted(os.listdir(OUT)):
    if f.startswith('nearmiss_p') and f.endswith('.txt'):
        q = int(f.split('_')[1][1:]); W.append((f[:-4], q, common.load_coords(os.path.join(OUT, f), q), 4))
S3 = json.load(open(os.path.join(OUT, 's3_align.json')))


def fits(Fd, xs, ys, deg):
    if len(xs) <= deg + 1:
        return True
    from s3_align import lagrange_basis
    L = lagrange_basis(Fd, xs[:deg + 1], xs)
    val = np.zeros(len(xs), dtype=np.int64)
    for t in range(deg + 1):
        val = Fd.add[val, Fd.mul[L[t], ys[t]]]
    return all(int(v) == int(y) for v, y in zip(val, ys))


for label, q, S, C in W:
    G = common.plane(q); k = C - 1
    r = dict()
    if q in (9, 27):
        bad = 0; checked = 0
        for l in range(0, G.N, 7):
            ld = line_data(q, S, l, C)
            if ld is None:
                continue
            D, dd = ld; Fd = D['Fd']
            A = D['A']
            for j in range(1, q - 1):
                xs, ys = [], []
                for m in dd:
                    n = D['n'][m]
                    psi = 0; pi = 0
                    for c in range(q):
                        psi = Fd.add[psi, Fd.mul[((int(n[c]) - 1) % k) % Fd.p, Fd.pw[c, j]]]
                        pi = Fd.add[pi, Fd.mul[(int(n[c]) - 1) % Fd.p, Fd.pw[c, j]]]
                    direct = 0
                    for a, b in A:
                        direct = Fd.add[direct, Fd.pw[Fd.sub[b, Fd.mul[a, m]], j]]
                    checked += 1
                    bad += int(psi != pi) + int(pi != direct)
                    xs.append(m); ys.append(int(pi))
                bad += int(not fits(Fd, xs, ys, j))
        r['C3_checked'] = checked; r['C3_failures'] = bad
    else:
        # (b) Prop E on s3 aligned sets
        okE = badE = 0
        for row in S3.get(label, {}).get('lines', []):
            for d0, (sz, Ms) in row['cf'].items():
                if sz < 3 or int(d0) == 0:
                    continue
                ld = line_data(q, S, row['l'], C); D, dd = ld; Fd = D['Fd']
                items = []
                for m in Ms:
                    roots = [c for c in range(q) if D['n'][m][c] == C]
                    items.append((m, common.poly_from_roots(Fd, roots)))
                f = len(items[0][1]) - 1
                if any(len(it[1]) - 1 != f for it in items) or f >= q:
                    badE += 1; continue
                sz2, _ = max_fit(Fd, items, 1, f)
                if sz2 == len(items):
                    okE += 1
                else:
                    badE += 1
        r['E_aligned_sets'] = okE; r['E_failures'] = badE
        # (c) free weights j = 1 (space of (alpha,beta,gamma) on [n=2],[n=3],[n=4]; n-1 always free)
        nz = tot = 0
        for l in range(G.N):
            ld = line_data(q, S, l, C)
            if ld is None:
                continue
            D, dd = ld; Fd = D['Fd']
            M = sorted(dd)
            if len(M) < 4 or C != 4:
                continue
            tot += 1
            W = [[sum(c for c in range(q) if D['n'][m][c] == t) % q for t in (2, 3, 4)] for m in M]
            # rows: for each m beyond the first two, value(m) - affine interpolation from M[0], M[1] = 0
            from s3_align import lagrange_basis
            from s4_bezout_hmin import rank
            L = lagrange_basis(Fd, M[:2], M)
            rows = []
            for j in range(2, len(M)):
                rows.append([(W[j][t] - L[0][j] * W[0][t] - L[1][j] * W[1][t]) % q for t in range(3)])
            nullity = 3 - rank(Fd, np.array(rows, dtype=np.int64))
            found = nullity >= 2
            nz += int(found)
        r['F_lines'] = tot; r['F_lines_with_free_weight_beyond_n_minus_1'] = nz
    res[label] = r
    print(label, r, flush=True)
json.dump(res, open(os.path.join(OUT, 's7_identities.json'), 'w'), indent=1)
