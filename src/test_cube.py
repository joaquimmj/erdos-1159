#!/usr/bin/env python3
"""Soundness test for gen_cube.py on the known PG(2,11) cap-4 set (Klein's 21 points).

For every admissible choice (P0 with f(P0)=k, tangent L0, 4-secants L1 != L2 through P0, Q1 != P0 and
R on L1 ∩ S, tangent M1 at Q1) we solve for the projectivity T of step (C) by linear algebra mod p and
check that T(S) satisfies the CNF. One success shows the normalisation and encoding accept a real
solution. test_known checks a sample of the choices (one P0, one tangent L0 and one tangent M1; 72 of the
24,192 admissible choices for q=11), test_combined a random sample over ALL choices, with the CNFs as they
are actually run (--drop pt,t4, --l1 at the representative of {t,1/t}, --p0 M, --l2 Z).
Also: the cap-5 set of PG(2,13) must be rejected by every (k,s) cube of PG(2,13).
"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen_cube import plane, norm, cases, build

def nullspace_mod(A, p):
    A = [r[:] for r in A]; m, n = len(A), len(A[0]); piv = []; r = 0
    for c in range(n):
        pr = next((i for i in range(r, m) if A[i][c] % p), None)
        if pr is None: continue
        A[r], A[pr] = A[pr], A[r]; inv = pow(A[r][c], -1, p)
        A[r] = [x * inv % p for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] % p:
                f = A[i][c]; A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * n; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = (-A[i][fc]) % p
        basis.append(v)
    return basis

def det3(M, p):
    a = M
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])) % p

def apply(T, P, p):
    return norm([sum(T[i][j] * P[j] for j in range(3)) for i in range(3)], p)

def find_T(p, P0, L0pt, Q1, R, M1pt, L2pt):
    """T with T(P0)~(0,0,1), T(Q1)~(1,0,0), T(R)~(1,0,1), T(L0pt) on x=0, T(M1pt) on z=0, T(L2pt) on x=y.
    Unknowns t_ij row-major. Linear conditions on rows: row_i . P."""
    eqs = []
    row = lambda i, P: [P[j] if r == i else 0 for r in range(3) for j in range(3)]
    add = lambda vec: eqs.append(vec)
    add(row(0, P0)); add(row(1, P0))                      # (0,0,*)
    add(row(1, Q1)); add(row(2, Q1))                      # (*,0,0)
    add(row(1, R)); add([a - b for a, b in zip(row(0, R), row(2, R))])   # y=0, x=z
    add(row(0, L0pt))                                     # x=0
    add(row(2, M1pt))                                     # z=0
    add([a - b for a, b in zip(row(0, L2pt), row(1, L2pt))])           # x=y
    for v in nullspace_mod(eqs, p):
        T = [v[0:3], v[3:6], v[6:9]]
        if det3(T, p):
            return T
    return None

def satisfied(cnf, xs):
    val = {i + 1: b for i, b in enumerate(xs)}
    changed = True
    while changed:
        changed = False
        for c in cnf.cl:
            if any(val.get(abs(l)) == (l > 0) for l in c): continue
            free = [l for l in c if abs(l) not in val]
            if len(free) == 1:
                val[abs(free[0])] = free[0] > 0; changed = True
    for v in range(1, cnf.n + 1): val.setdefault(v, False)
    return all(any(val[abs(l)] == (l > 0) for l in c) for c in cnf.cl)

def load(path, p):
    return [norm(list(map(int, l.split())), p) for l in open(path) if l.strip() and not l.startswith("#")]

def test_known(p, fname):
    here = os.path.join(os.path.dirname(__file__), "..", "results")
    S = set(load(f"{here}/{fname}", p))
    pts, idx, lines = plane(p)
    Lpts = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S)
    f = {P: sum(1 for L in Lpts if P in L and sec(L) == 4) for P in S}
    k, s = max(f.values()), len(S)
    print(f"q={p} known set: s={s}, f-values={sorted(set(f.values()))}, k={k}")
    cs = [c for c in cases(p) if c[0] == k and c[1] == s]
    assert cs, "known set's (k,s) wrongly excluded by counting!"
    _, _, lo, hi = cs[0]
    t4 = sum(1 for L in Lpts if sec(L) == 4)
    assert lo <= t4 <= hi
    _, _, cnf = build(p, k, s, lo, hi)
    sub = [build(p, k, s, lo, hi, l1=t)[2] for t in range(2, p)]  # the --l1 split
    sub2 = [build(p, k, s, lo, hi, l2=set(z))[2] for z in itertools.combinations(range(1, p), 3)]  # the --l2 split
    sub3 = [build(p, k, s, lo, hi, p0=set(m))[2] for m in itertools.combinations(range(2, p), k - 2)]  # the --p0 split
    tried = ok = 0
    for P0 in S:
        if f[P0] != k: continue
        tang = [L for L in Lpts if P0 in L and sec(L) == 1]
        four = [L for L in Lpts if P0 in L and sec(L) == 4]
        for L0 in tang[:1]:
            for L1, L2 in itertools.permutations(four, 2):
                for Q1 in (L1 & S) - {P0}:
                    for R in (L1 & S) - {P0, Q1}:
                        for M1 in [L for L in Lpts if Q1 in L and sec(L) == 1][:1]:
                            L0pt = next(P for P in L0 if P != P0)
                            M1pt = next(P for P in M1 if P != Q1)
                            L2pt = next(P for P in L2 if P != P0)
                            T = find_T(p, P0, L0pt, Q1, R, M1pt, L2pt)
                            assert T is not None
                            TS = {apply(T, P, p) for P in S}
                            tried += 1
                            xs = [P in TS for P in pts]
                            ok += satisfied(cnf, xs)
                            assert sum(satisfied(c, xs) for c in sub) == 1  # exactly one --l1 subcase
                            assert sum(satisfied(c, xs) for c in sub2) == 1  # exactly one --l2 subcase
                            assert sum(satisfied(c, xs) for c in sub3) == 1  # exactly one --p0 subcase
            break
        if tried >= 40: break
    print(f"q={p}: {ok}/{tried} normalisations accepted by the cube CNF")
    assert tried > 0 and ok == tried

def test_combined(p, fname, cap):
    """Sample ALL admissible normalisations of a known set; map t to its representative min(t, 1/t) with
    diag(1,1,1/t) (ENCODING.md §8: keeps M, sends Z to Z/t); check the image satisfies exactly the CNF that
    the runs solve: build(drop=pt,t4, l1=rep, p0=M, l2=Z)."""
    import random
    here = os.path.join(os.path.dirname(__file__), "..", "results")
    S = set(load(f"{here}/{fname}", p))
    pts, idx, lines = plane(p)
    Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S)
    assert all(1 <= sec(L) <= 4 for L in Lp)
    f = {P: sum(1 for L in Lp if P in L and sec(L) == 4) for P in S}
    k, s = max(f.values()), len(S)
    _, _, lo, hi = [c for c in cases(p) if c[:2] == (k, s)][0]
    def key(TS):  # (t, M, Z) read off a normalised set
        t = [P[2] for P in TS if P[:2] == (1, 0) and P[2] not in (0, 1)]
        M = tuple(m for m in range(2, p) if sum(1 for P in TS if P[:2] == (1, m)) == 3)
        Z = tuple(sorted(P[2] for P in TS if P[:2] == (1, 1) and P[2] != 0))
        assert len(t) == 1 and len(M) == k - 2 and len(Z) == 3
        return t[0], M, Z
    choices = [(P0, L0, L1, L2, Q1, R, M1) for P0 in S if f[P0] == k
               for L0 in Lp if P0 in L0 and sec(L0) == 1
               for L1, L2 in itertools.permutations([L for L in Lp if P0 in L and sec(L) == 4], 2)
               for Q1 in (L1 & S) - {P0} for R in (L1 & S) - {P0, Q1}
               for M1 in Lp if Q1 in M1 and sec(M1) == 1]
    random.seed(1); random.shuffle(choices)
    cache, mapped = {}, 0
    for P0, L0, L1, L2, Q1, R, M1 in choices[:cap]:
        T = find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1),
                   next(P for P in L2 if P != P0))
        TS = {apply(T, P, p) for P in S}
        t, M, Z = key(TS)
        rep = min(t, pow(t, -1, p))
        if t != rep:  # diag(1,1,1/t)
            c = pow(t, -1, p); mapped += 1
            TS = {norm((P[0], P[1], P[2] * c), p) for P in TS}
            t2, M2, Z2 = key(TS)
            assert t2 == rep and M2 == M and Z2 == tuple(sorted(z * c % p for z in Z))
            t, Z = t2, Z2
        if (t, M, Z) not in cache:
            cache[t, M, Z] = build(p, k, s, lo, hi, drop=('pt', 't4'), l1=t, p0=set(M), l2=set(Z))[2]
        assert satisfied(cache[t, M, Z], [P in TS for P in pts]), (t, M, Z)
    n = min(cap, len(choices))
    print(f"q={p} k={k} s={s}: {n} of {len(choices)} normalisations accepted by the combined run CNF "
          f"({mapped} mapped to the representative t)")

def test_q13_reject():
    p = 13
    here = os.path.join(os.path.dirname(__file__), "..", "results")
    S = set(load(f"{here}/q13_cap5.txt", p))
    pts, _, _ = plane(p)
    k, s, lo, hi = cases(p)[0]
    _, _, cnf = build(p, k, s, lo, hi)
    assert not satisfied(cnf, [P in S for P in pts])
    print("q=13 cap-5 set rejected by a cube CNF (as it must)")

if __name__ == "__main__":
    test_known(11, "q11_cap4.txt")
    test_known(7, "q7_cap4.txt")
    test_q13_reject()
    test_combined(11, "q11_cap4.txt", 150)
    for f in ("q7_cap4.txt", "test_sets/q7_cap4_k5_s16.txt", "test_sets/q7_cap4_k5_s17.txt",
              "test_sets/q7_cap4_k6_s19.txt", "test_sets/q7_cap4_k6_s20.txt"):
        test_combined(7, f, 200)
    print("cube tests passed")
