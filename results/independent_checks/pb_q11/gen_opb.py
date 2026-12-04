#!/usr/bin/env python3
"""OPB (pseudo-Boolean) version of src/gen_cube.py, same normal form, same case/split options.

usage: python3 gen_opb.py p k s [--drop pt,t4,size] [--l1 t] [--l2 a,b,c] [--p0 m1,..] [--t4 v] [--ext [--no-t3] [--e2] [--lem]] > cube.opb   (--e2 needs --t4)

Variables: x1..xN = points (same index as gen_cube.py / verify.py), x{N+1+li} = y_L (L is a 4-secant).
Plain encoding (transcription of gen_cube.build, constraint by constraint, see NOTE.md §2):
  per line  sum_L x >= 1,  sum_L x - 4 y_L >= 0,  sum_L x - y_L <= 3      (so 1 <= |L∩S| <= 4, y_L <-> |L∩S| = 4)
  units / splits exactly as gen_cube; sum_{L∋P0} y = k;  pt: x_P -> k >= sum_{L∋P} y >= s-1-2p;  |S| = s;  t4 window.
--t4 v : sum_L y_L = v (split of the t4 window; one OPB per v; the case is the disjunction over the window).
--ext  : adds, per line, one-hot z_{L,1..3} (z_{L,4} = y_L) with sum_L x = z1+2z2+3z3+4y, and the theorems
  (T1) sum_L (z2 + 3 z3 + 6 y) = C(s,2)                    (each pair of points of S is on exactly one line)
  (T2) for every point P: sum_{L∋P} sum_i i z_{L,i} = s + p x_P   (each other point of S is on one line through P)
  (T3) for every point P: sum_{L∋P} z_{L,1} >= x_P          (S minimal: every point of S is on a tangent)
  All three hold for every normalised minimal cap-4 set with |S| = s (ENCODING.md §3), so they only remove non-solutions.
"""
import itertools, os, sys
from itertools import combinations
sys.path.insert(0, os.environ.get("ERDOS_SRC", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../src")))
from gen_cube import plane, norm, cases


def build_opb(p, k, s, lo, hi, drop=(), l1=None, l2=None, p0=None, t4=None, ext=False, minimal=True, e2=False, lem=False):
    pts, idx, lines = plane(p)
    N = len(pts)
    X = lambda i: i + 1
    Y = lambda li: N + 1 + li
    nv = 2 * N
    Z = {}
    if ext:
        for li in range(N):
            for i in (1, 2, 3):
                nv += 1; Z[li, i] = nv
    cons = []  # (terms [(coef, var)], op in {'>=','='}, rhs)
    ge = lambda t, r: cons.append((t, '>=', r))
    eq = lambda t, r: cons.append((t, '=', r))
    unit = lambda v, b: eq([(1, v)], 1 if b else 0)
    through = [[] for _ in range(N)]
    for li, L in enumerate(lines):
        for P in L: through[P].append(li)
        xs = [(1, X(P)) for P in L]
        if ext:
            eq([(1, Z[li, 1]), (1, Z[li, 2]), (1, Z[li, 3]), (1, Y(li))], 1)
            eq(xs + [(-1, Z[li, 1]), (-2, Z[li, 2]), (-3, Z[li, 3]), (-4, Y(li))], 0)
        else:
            ge(xs, 1)
            ge(xs + [(-4, Y(li))], 0)
            ge([(-c, v) for c, v in xs] + [(1, Y(li))], -3)
    lid = lambda u: idx[norm(u, p)]
    P0, Q1, R = idx[(0, 0, 1)], idx[(1, 0, 0)], idx[norm((1, 0, 1), p)]
    L0, L1, M1, L2 = lid((1, 0, 0)), lid((0, 1, 0)), lid((0, 0, 1)), lid((1, p - 1, 0))
    for v in (P0, Q1, R): unit(X(v), 1)
    for i in lines[L0]:
        if i != P0: unit(X(i), 0)
    for i in lines[M1]:
        if i != Q1: unit(X(i), 0)
    unit(Y(L1), 1); unit(Y(L2), 1)
    if l1 is not None:
        assert 2 <= l1 < p
        for i in lines[L1]:
            if pts[i][0] == 1 and pts[i][2] not in (0, 1): unit(X(i), pts[i][2] == l1)
    if l2 is not None:
        assert len(set(l2)) == 3 and all(1 <= z < p for z in l2)
        for i in lines[L2]:
            if pts[i][0] == 1 and pts[i][2] != 0: unit(X(i), pts[i][2] in l2)
    if p0 is not None:
        assert len(p0) == k - 2 and all(2 <= m < p for m in p0)
        for m in range(2, p): unit(Y(lid((m, p - 1, 0))), m in p0)
    eq([(1, Y(li)) for li in through[P0]], k)
    lo_pt = max(0, s - 1 - 2 * p)
    if 'pt' not in drop:
        for P in range(N):
            if P == P0: continue
            ys = [(1, Y(li)) for li in through[P]]
            ge([(-c, v) for c, v in ys] + [(-(p + 1 - k), X(P))], -(p + 1))  # x_P -> sum y <= k
            if lo_pt >= 1: ge(ys + [(-lo_pt, X(P))], 0)                       # x_P -> sum y >= lo_pt
    if 'size' not in drop:
        eq([(1, X(i)) for i in range(N)], s)
    ally = [(1, Y(li)) for li in range(N)]
    if t4 is not None:
        assert lo <= t4 <= hi
        eq(ally, t4)
    elif 't4' not in drop:
        ge(ally, lo); ge([(-1, v) for _, v in ally], -hi)
    if ext:
        eq([t for li in range(N) for t in ((1, Z[li, 2]), (3, Z[li, 3]), (6, Y(li)))], s * (s - 1) // 2)  # T1
        for P in range(N):
            eq([t for li in through[P] for t in ((1, Z[li, 1]), (2, Z[li, 2]), (3, Z[li, 3]), (4, Y(li)))]
               + [(-p, X(P))], s)                                                                         # T2
            if minimal: ge([(1, Z[li, 1]) for li in through[P]] + [(-1, X(P))], 0)                      # T3
    if e2:  # needs ext and t4 (which fixes t = (t1,t2,t3,t4)); see NOTE.md §2 (T4)-(T6)
        assert ext and t4 is not None
        t3 = s * (s - 1) // 2 - 6 * t4 - (((p + 1) * s - 4 * t4) - (N - t4))  # from the three identities
        t2 = ((p + 1) * s - 4 * t4) - (N - t4) - 2 * t3
        t1 = N - t4 - t3 - t2
        T = (None, t1, t2, t3, t4)
        assert min(T[1:]) >= 0 and t1 + 2 * t2 + 3 * t3 + 4 * t4 == (p + 1) * s
        zi = lambda li, i: Y(li) if i == 4 else Z[li, i]
        for i in (1, 2, 3, 4): eq([(1, zi(li, i)) for li in range(N)], T[i])                       # T4
        types = [(1, v) for v in itertools.product(range(p + 2), repeat=4) if sum(v) == p + 1 and v[0] >= 1
                 and v[1] + 2 * v[2] + 3 * v[3] == s - 1 and v[3] <= k] + \
                [(0, v) for v in itertools.product(range(p + 2), repeat=4) if sum(v) == p + 1
                 and v[0] + 2 * v[1] + 3 * v[2] + 4 * v[3] == s]
        W = {}
        for P in range(N):
            for tau in types:
                nv += 1; W[P, tau] = nv; Z['w', P, tau] = nv
            eq([(1, W[P, tau]) for tau in types], 1)                                                   # T5
            eq([(1, W[P, tau]) for tau in types if tau[0]] + [(-1, X(P))], 0)
            for i in (1, 2, 3, 4):
                eq([(1, zi(li, i)) for li in through[P]] + [(-tau[1][i - 1], W[P, tau]) for tau in types if tau[1][i - 1]], 0)
        for i in (1, 2, 3, 4):                                                                          # T6 (E2), (E1)
            for j in range(i, 5):
                f = (lambda v: v[i - 1] * v[j - 1]) if i != j else (lambda v: v[i - 1] * (v[i - 1] - 1) // 2)
                eq([(f(tau[1]), W[P, tau]) for P in range(N) for tau in types if f(tau[1])],
                   T[i] * T[j] if i != j else T[i] * (T[i] - 1) // 2)
            eq([(tau[1][i - 1], W[P, tau]) for P in range(N) for tau in types if tau[0] and tau[1][i - 1]], i * T[i])
    if lem:  # Lemma P (P1-P3) and Lemma Delta of results/counting/polynomial/NOTE.md, needs ext, minimal, t4; see NOTE.md (T7)-(T8)
        assert ext and minimal and t4 is not None
        t3 = s * (s - 1) // 2 - 6 * t4 - (((p + 1) * s - 4 * t4) - (N - t4))
        e = s - p - 1
        for P in range(N):
            if 2 * p + 1 - s >= 2:                                                                        # (P1) v1 >= 2p+1-s
                ge([(1, Z[li, 1]) for li in through[P]] + [(-(2 * p + 1 - s), X(P))], 0)
            if e >= 0 and e % p and e < p + 1:                                                            # (P2) v3+v4 <= e
                ge([(-1, v) for li in through[P] for v in (Z[li, 3], Y(li))] + [(-(p + 1 - e), X(P))], -(p + 1))
            if e >= 1 and (e * (e - 1)) % p and e - 1 < p + 1:                                            # (P3) v4 <= e-1
                ge([(-1, Y(li)) for li in through[P]] + [(-(p + 2 - e), X(P))], -(p + 1))
        for Q in range(N):  # a_{Q,L} <= x_Q and z_{L,1}: L is the tangent of S at Q
            for li in through[Q]:
                nv += 1; Z['a', Q, li] = nv
                ge([(1, X(Q)), (-1, nv)], 0); ge([(1, Z[li, 1]), (-1, nv)], 0)
        for w in (1, 2, 3, 4):
            ew = s - w - p
            if not (0 <= ew <= p - 2 and s < 3 * p + 3 - 2 * w): continue
            beta = t3 + 2 * t4 + (w - 1) * (w - 2) - w * (s - p - 2) - ew * (ew - 1)
            if beta <= 0: continue
            zw = lambda li: Y(li) if w == 4 else Z[li, w]
            for l in range(N):                                                                            # (Delta_w) per line
                ge([(1, Z['a', Q, li]) for Q in lines[l] for li in through[Q]] + [(-beta, zw(l))], 0)
            if e2:  # (Delta_w) summed over the w-lines, in the point-type variables: sum_{P in S} v_w v1 >= t_w beta_w
                ge([(tau[1][w - 1] * tau[1][0], W[P, tau]) for P in range(N) for tau in types
                    if tau[0] and tau[1][w - 1] * tau[1][0]], T[w] * beta)
                if w == 1:  # a tangent at P is a 1-line: v1(P) >= beta_1 for P in S
                    for P in range(N):
                        for tau in types:
                            if tau[0] and tau[1][0] < beta: unit(W[P, tau], 0)
        if e2:  # Lemma P as type restrictions (same conditions as the rows above)
            for tau in types:
                v1, v2, v3, v4 = tau[1]
                bad = tau[0] and ((2 * p + 1 - s >= 2 and v1 < 2 * p + 1 - s) or (e >= 0 and e % p and v3 + v4 > e)
                                  or (e >= 1 and (e * (e - 1)) % p and v4 > e - 1))
                if bad:
                    for P in range(N): unit(W[P, tau], 0)
    return pts, lines, nv, cons, Z


def assignment(pts, lines, Z, Sset):
    """natural values of all variables for a point set Sset (of normalised points)"""
    N = len(pts)
    val = {i + 1: int(P in Sset) for i, P in enumerate(pts)}
    for li, L in enumerate(lines):
        m = sum(pts[P] in Sset for P in L)
        val[N + 1 + li] = int(m == 4)
        for i in (1, 2, 3):
            if (li, i) in Z: val[Z[li, i]] = int(m == i)
    for key, var in Z.items():
        if key[0] == 'a':
            Q, li = key[1], key[2]
            val[var] = int(pts[Q] in Sset and sum(pts[R] in Sset for R in lines[li]) == 1)
    ptype = {}
    for key, var in Z.items():
        if key[0] == 'w':
            P, tau = key[1], key[2]
            if P not in ptype:
                ms = [sum(pts[Q] in Sset for Q in L) for L in lines if P in L]
                ptype[P] = (int(pts[P] in Sset), tuple(ms.count(i) for i in (1, 2, 3, 4)))
            val[var] = int(ptype[P] == tau)
    return val


def check(cons, val):
    for t, op, r in cons:
        lhs = sum(c * val[v] for c, v in t)
        if (op == '=' and lhs != r) or (op == '>=' and lhs < r): return False
    return True


def write(nv, cons, out, comment=""):
    neq = sum(op == '=' for _, op, _ in cons)
    isz = max(sum(abs(c) for c, _ in t) + abs(r) for t, _, r in cons).bit_length()
    out.write(f"* #variable= {nv} #constraint= {len(cons)} #equal= {neq} intsize= {isz}\n")  # full header: RoundingSat's proof logger needs it
    if comment: out.write(f"* {comment}\n")
    for t, op, r in cons:
        out.write(" ".join(f"{c:+d} x{v}" for c, v in t) + f" {op} {r} ;\n")


def main():
    a = sys.argv[1:]
    p, k, s = int(a[0]), int(a[1]), int(a[2])
    match = [c for c in cases(p) if c[0] == k and c[1] == s]
    if k < 2 or not match: sys.exit("case not covered / excluded (see gen_cube.py)")
    _, _, lo, hi = match[0]
    opt = lambda f: a[a.index(f) + 1] if f in a else None
    drop = opt('--drop').split(',') if opt('--drop') else ()
    l1 = int(opt('--l1')) if opt('--l1') else None
    l2 = set(map(int, opt('--l2').split(','))) if opt('--l2') else None
    p0 = set(map(int, opt('--p0').split(','))) if opt('--p0') else None
    t4 = int(opt('--t4')) if opt('--t4') else None
    pts, lines, nv, cons, _ = build_opb(p, k, s, lo, hi, drop, l1, l2, p0, t4, '--ext' in a, '--no-t3' not in a, '--e2' in a, '--lem' in a)
    write(nv, cons, sys.stdout, f"PG(2,{p}) cap 4 k={k} s={s} t4 in [{lo},{hi}] args {' '.join(a[3:])} (gen_opb.py)")


if __name__ == "__main__":
    main()
