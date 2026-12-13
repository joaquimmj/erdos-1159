#!/usr/bin/env python3
"""CNF of the D-frame tomography problem of case 6-27, t4 = 40 of PG(2,13) (Lemma 640red of the paper,
compute/e640d/DISPATCH.md), and of the same problem with parameters read off a given set (positive controls).

Affine point (x, y) of AG(2,p) is variable x*p + y + 1 (x = column, y = ordinate). Line (m, c) = {(x, m x + c)} for
slopes m = 0..p-1; column x = {(x, y)}.

Constraints (all on the point variables; every auxiliary variable is a function of them):
  (D1) column x has exactly cols[x] points (direct encoding: all (c+1)-subsets negative, all (p+1-c)-subsets positive);
  (D2/D3) line (m, c) has a size in sizes[m] (sequential counter with full equivalence, as in compute/e627t39/gentomo.py),
       indicator E(m,c,n) <-> |line cap A| = n for n in sizes[m]; for every m with prof[m] given, exactly prof[m][n]
       lines of slope m have size n (counters over the E);
  (D5) power sums (Lemma powersum(a) of the paper): for k = 1..K and every m, the k-th cyclic difference of
       P_k(m) = sum_c n_m(c) c^k is the constant sum_j (-1)^(k-j) C(k,j) (-(m+j))^k Sigma_k, Sigma_k = sum_x cols[x] x^k
       (Q_k(m) = P_k(m) - (-m)^k Sigma_k has degree <= k-1, and the kernel of (shift - 1)^k on functions GF(p) -> GF(p)
       is exactly the polynomials of degree <= k-1, k <= p-1). One-hot prefix chains; functionally defined.
  (D6) for P in A: lo <= v4(P) <= hi, v4(P) = number of 4-secants of S through P (6-27: 4 <= v4 <= 6);
  (D7) the slopes 2..12 carry exactly 24 lines with 4 points of A (sum of v4 over the 11 points (1,m,0), m >= 2);
  (D8) the S-type (v2, v3, v4) of every affine point is in a given list (in A / not in A), and the weighted deficit
       sum over A, sum (6 - v4(P)), equals 2; selector variables, one per listed type.
  units: points forced into A (normalisation), cfg: exact size vectors of some slopes (cubes).
  Every one-hot chain also gets its at-least-one clause (exactly one value; the chain variables are functions of the
  point variables, so the clause holds in the extension of every set A).
  Derivations of (D6)-(D8) for case 6-27, t4 = 40: README.md section 2.

usage:
  gen640.py F [--cube2 IDX] [--K K]        the 6-27/t4=40 CNF for frame F = 0..6 (DISPATCH.md, in_d.py FREPS).
                                            Without --cube2: normalisation unit (x0, 0), x0 = min of the complement of F.
                                            --cube2 IDX: no unit; the slope-2 size vector is number IDX (0..1176) of the
                                            lex-min translates (normalisation (D4) of Lemma 640red).
  As a module: build(p, cols, sizes, prof, K, ...) -> CNF; params627(F) -> keyword arguments."""
import itertools, os, sys
from math import comb
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'e627t39'))
from gen_cube import CNF          # counter(lits, K): g[j-1] <-> sum lits >= j (full equivalence), reviewed

P = 13
FREPS = [(0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 2, 5), (0, 1, 2, 6), (0, 1, 3, 4), (0, 1, 3, 9), (0, 1, 3, 11)]


def params627(F):
    """Lemma 640red: (D1) columns 4 on F, 1 elsewhere; (D2) slopes 0, 1: {0^3, 1, 2^3, 3^6}; (D3) slopes 2..12: sizes
    {1, 3, 4} (the three profiles of (D3) are exactly the size-{1,3,4} vectors with sum 25, which (D1) forces);
    normalisation (instead of (D4)): y -> y + delta puts the single point of column x0 at y = 0."""
    p = P
    F = FREPS[F]
    cols = [4 if x in F else 1 for x in range(p)]
    x0 = min(set(range(p)) - set(F))
    sizes = [(0, 1, 2, 3)] * 2 + [(1, 3, 4)] * (p - 2)
    prof = [{0: 3, 1: 1, 2: 3, 3: 6}] * 2 + [None] * (p - 2)
    return dict(p=p, cols=cols, sizes=sizes, prof=prof, units=[(x0, 0)], sel=list(range(2, p)),
                ptv4=(4, 6, [1, 1] + [0] * (p - 2), [1 if x in F else 0 for x in range(p)]), t4sum=(list(range(2, p)), 24),
                types=([(0, 4, 6), (2, 3, 6), (1, 5, 5), (0, 7, 4), (2, 6, 4)],
                       [(0, 5, 1), (0, 2, 3), (1, 6, 0), (1, 3, 2), (1, 0, 4), (2, 4, 1), (2, 1, 3)],
                       [1, 1] + [0] * (p - 2), [4 if x in F else 1 for x in range(p)], [0, 0, 1, 2, 2], 2))


def vectors(sz, p, tot):
    """all size vectors (n_0..n_{p-1}) with entries in sz and sum tot, lex order"""
    out = []
    def rec(pre, left):
        if len(pre) == p:
            if left == 0: out.append(tuple(pre))
            return
        for n in sorted(sz):
            if n <= left and left - n <= max(sz) * (p - len(pre) - 1): rec(pre + [n], left - n)
    rec([], tot)
    return out


ALO = True


def onehot(cnf, p):
    v = [cnf.new() for _ in range(p)]
    for i in range(p):
        for j in range(i): cnf.add([-v[i], -v[j]])
    if ALO: cnf.add(v)               # exactly one (every chain variable is a function of the point variables)
    return v


def build(p, cols, sizes, prof, K=11, units=(), cfg=None, forbid=(), sel=(), ptv4=None, t4sum=None, types=None):
    X = lambda x, y: (x % p) * p + (y % p) + 1
    cnf = CNF(p * p)
    C = lambda r: itertools.combinations(range(p), r)
    for x in range(p):                                   # (D1), direct
        L = [X(x, y) for y in range(p)]
        for s in C(cols[x] + 1): cnf.add([-L[i] for i in s])
        if cols[x] >= 1:
            for s in C(p + 1 - cols[x]): cnf.add([L[i] for i in s])
    E = {}
    for m in range(p):                                   # (D2/D3) sizes
        smax = max(sizes[m])
        for c in range(p):
            g = cnf.counter([X(a, m * a + c) for a in range(p)], smax + 1)
            ge = lambda j: None if j == 0 else g[j - 1]
            cnf.add([-g[smax]])
            for k in range(smax + 1):
                lo, hi = ge(k), g[k]
                if k not in sizes[m]:
                    cnf.add(([-lo] if lo else []) + [hi]); continue
                e = cnf.new(); E[(m, c, k)] = e
                if lo: cnf.add([-e, lo])
                cnf.add([-e, -hi]); cnf.add(([-lo] if lo else []) + [hi, e])
    for m in range(p):                                   # slope profiles
        if prof[m]:
            for k, n in sorted(prof[m].items()):
                g = cnf.counter([E[(m, c, k)] for c in range(p)], n + 1)
                if n > 0: cnf.add([g[n - 1]])
                cnf.add([-g[n]])
    Sig = [sum(cols[x] * pow(x, k, p) for x in range(p)) % p for k in range(p)]
    PS = {}
    for k in range(1, K + 1):                            # (D5) power sums
        Pk = {}
        for m in range(p):
            st = None
            for c in range(p):
                nx = onehot(cnf, p)
                for i in (range(p) if st else [0]):
                    for s in sizes[m]:
                        cnf.add(([-st[i]] if st else []) + [-E[(m, c, s)], nx[(i + s * pow(c, k, p)) % p]])
                st = nx
            Pk[m] = st
        co = [(-1) ** (k - j) * comb(k, j) % p for j in range(k + 1)]
        for m in range(p):
            target = sum(co[j] * pow(-(m + j), k, p) * Sig[k] for j in range(k + 1)) % p
            W = None
            for j in range(k + 1):
                nx = onehot(cnf, p)
                for w in (range(p) if W else [0]):
                    for v in range(p):
                        cnf.add(([-W[w]] if W else []) + [-Pk[(m + j) % p][v], nx[(w + co[j] * v) % p]])
                W = nx
            for w in range(p):
                if w != target: cnf.add([-W[w]])
        PS[k] = Pk
    if sel:                                              # selectors: s(m,v) <-> slope m has size vector v
        for m in sel:
            big = []
            for v in vectors(sizes[m], p, sum(cols)):
                s = cnf.new(); big.append(s)
                for c, n in enumerate(v): cnf.add([-s, E[(m, c, n)]])
                cnf.add([s] + [-E[(m, c, n)] for c, n in enumerate(v)])
                for k in range(1, K + 1):
                    cnf.add([-s, PS[k][m][sum(n * pow(c, k, p) for c, n in enumerate(v)) % p]])
            cnf.add(big)
    if ptv4:                                             # (D6) P in A -> lo <= #S-4-secants through P <= hi
        lo4, hi4, shift, colsec = ptv4
        for a in range(p):
            for b in range(p):
                lits = [E[(m, (b - m * a) % p, 4 - shift[m])] for m in range(p) if (m, 0, 4 - shift[m]) in E]
                base = colsec[a]
                g = cnf.counter(lits, hi4 - base + 1)
                if lo4 - base >= 1: cnf.add([-X(a, b), g[lo4 - base - 1]])
                cnf.add([-X(a, b), -g[hi4 - base]])
    if types:                                            # (D8) S-types (v2, v3, v4) of affine points, implied by counting
        tin, tout, shift, colS, wts, wtot = types
        selin = []
        KT = {j: max(t[j - 2] for t in tin + tout) + 1 for j in (2, 3, 4)}     # counters up to max listed value + 1
        for a in range(p):
            for b in range(p):
                L = {j: [] for j in (2, 3, 4)}
                base = {j: int(colS[a] == j) for j in (2, 3, 4)}
                for m in range(p):
                    for j in (2, 3, 4):
                        if (m, (b - m * a) % p, j - shift[m]) in E: L[j].append(E[(m, (b - m * a) % p, j - shift[m])])
                G = {j: cnf.counter(L[j], KT[j]) for j in (2, 3, 4)}
                def eq(j, n, cond):              # cond (list of literals, conjunction) -> #j-secants through (a,b) == n
                    n -= base[j]
                    if n < 0 or n > len(L[j]): cnf.add([-c for c in cond]); return
                    if n > 0: cnf.add([-c for c in cond] + [G[j][n - 1]])
                    cnf.add([-c for c in cond] + [-G[j][n]])
                for sign, tl in ((1, tin), (-1, tout)):
                    big = [-sign * X(a, b)]
                    for t in tl:
                        s = cnf.new(); big.append(s)
                        for j, n in zip((2, 3, 4), t): eq(j, n, [s])
                        if sign == 1: selin.append((s, wts[tl.index(t)]))
                    cnf.add(big)
        if wtot is not None:
            lits = [s for s, w in selin for _ in range(w)]
            if not lits:
                if wtot > 0: cnf.add([])
            else:
                g = cnf.counter(lits, wtot + 1)
                if wtot > 0: cnf.add([g[wtot - 1]])
                cnf.add([-g[wtot]])
    if t4sum:                                          # (D7) sum over slopes in t4sum[0] of #4-lines = t4sum[1]
        ms, tot = t4sum
        g = cnf.counter([E[(m, c, 4)] for m in ms for c in range(p)], tot + 1)
        if tot > 0: cnf.add([g[tot - 1]])
        cnf.add([-g[tot]])
    for (a, b) in units: cnf.add([X(a, b)])
    if cfg:
        for m, vec in sorted(cfg.items()):
            for c, k in enumerate(vec): cnf.add([E[(m, c, k)]])
    for m, vec in forbid: cnf.add([-E[(m, c, k)] for c, k in enumerate(vec)])
    cnf.E = E
    return cnf


def text(cnf, comment):
    out = [f"c {comment}\n", f"p cnf {cnf.n} {len(cnf.cl)}\n"]
    out.extend(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl)
    return ''.join(out)


def slope2_cubes():
    """(D4): the size vectors of slope 2 that are lex-min among their 13 translates, in lex order (1,177 vectors)"""
    return sorted(v for v in vectors((1, 3, 4), P, 25) if all(v <= v[d:] + v[:d] for d in range(1, P)))


def main(a):
    F = int(a[0])
    K = int(a[a.index('--K') + 1]) if '--K' in a else 11
    kw = params627(F)
    cfg, tag = None, ''
    if '--cube2' in a:
        i = int(a[a.index('--cube2') + 1]); v = slope2_cubes()[i]; cfg = {2: v}; kw['units'] = []
        tag = f' cube2={i} slope2={"".join(map(str, v))}'
    cnf = build(K=K, cfg=cfg, **kw)
    sys.stdout.write(text(cnf, f'PG(2,13) 6-27 t4=40 D-frame F={FREPS[F]} K={K}{tag} (gen640.py)'))


if __name__ == '__main__':
    main(sys.argv[1:])
