#!/usr/bin/env python3
"""Exhaustiveness test for the part G reductions (NOTE.md): R4 (t in reps_t), R5 (K = {0,1} u M canonical
under re-choice of L1, L2), R8 (--elz), R9 (--size2), --lx.
For each known cap-4 set S (q = 7 sets in results/test_sets, the q = 11 Klein set), every point P0 with f(P0) = k = max f
and every tangent L0 at P0: enumerate ALL normal forms (all ordered pairs (L1, L2) of 4-secants through P0, all ordered
(Q1, R) in (S ∩ L1) minus {P0}, all tangents M1 at Q1), computed by linear algebra (own code, independent of gen2.py).
Assert: (a) at least one normal form is canonical (t in reps, K canonical, Z lexmin among the translates by tangents);
(b) the canonical ones (sampled) satisfy the CNF of gen2.py with exactly the flags used in the runs
    (--drop pt,t4 --l1 t --p0 M --size2 [--l2 Z --elz] [--lx m:Zm]); checked with CaDiCaL under unit assumptions.
(c) negative control: a normal form with t not in reps / K not canonical is rejected when the flags of its own (t, M)
    are replaced by a canonical one (sanity of the test, not of soundness).
usage: python3 test_G.py [maxcheck_per_flag]"""
import itertools, os, random, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen2 import build2, reps_t, canon_K
from gen_cube import cases, plane, norm
from pgl import pgl, canon_P

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
CAD = os.path.join(os.environ.get("TOOLS", "tools/bin"), "cadical")
SETS = [(REPO + "/results/test_sets/" + f, 7) for f in sorted(os.listdir(REPO + "/results/test_sets"))] \
     + [(REPO + "/results/q11_cap4.txt", 11)]

def read(path, p):
    return {norm(tuple(map(int, l.split())), p) for l in open(path) if l.strip() and not l.startswith("#")}

def on(L, P, p): return sum(a * b for a, b in zip(L, P)) % p == 0
def cross(u, v, p): return norm((u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]), p)

def inv3(A, p):  # inverse of a 3x3 matrix mod p
    d = (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1]) - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
         + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0])) % p
    assert d
    di = pow(d, -1, p)
    C = [[(A[(j+1)%3][(i+1)%3]*A[(j+2)%3][(i+2)%3] - A[(j+1)%3][(i+2)%3]*A[(j+2)%3][(i+1)%3]) * di % p for j in range(3)] for i in range(3)]
    return C

def app(T, P, p): return norm(tuple(sum(T[i][j]*P[j] for j in range(3)) for i in range(3)), p)

def normal_form(S, P0, L0, L1, Q1, M1, L2, R, p):
    A = cross(L0, M1, p)                       # -> (0,1,0)
    T0 = inv3([[Q1[i], A[i], P0[i]] for i in range(3)], p)   # columns Q1, A, P0 -> e1, e2, e3
    B = app(T0, cross(L2, M1, p), p)           # on z = 0: (a, b, 0) -> want (1, 1, 0)
    Rr = app(T0, R, p)                         # (c, 0, e) -> want (1, 0, 1)
    a, b, c, e = B[0], B[1], Rr[0], Rr[2]
    D = [1, a * pow(b, -1, p) % p, c * pow(e, -1, p) % p]
    T = [[D[i] * T0[i][j] % p for j in range(3)] for i in range(3)]
    S2 = {app(T, P, p) for P in S}
    assert app(T, P0, p) == (0, 0, 1) and app(T, Q1, p) == (1, 0, 0) and app(T, R, p) == (1, 0, 1)
    assert app(T, cross(L2, M1, p), p) == (1, 1, 0)
    return S2

def invariants(S2, p):
    t = [z for z in range(2, p) if (1, 0, z) in S2]; assert len(t) == 1
    K = tuple(sorted(m for m in range(p) if sum((1, m, z) in S2 for z in range(p)) == 3))
    Z = tuple(sorted(z for z in range(1, p) if (1, 1, z) in S2))
    return t[0], K, Z

def tangent_c(S2, p):  # c such that the line z = c y (through Q1) is a tangent
    return [c for c in range(p) if sum(norm((x, 1, c), p) in S2 for x in range(p)) == 0]

def canonical(S2, p):
    t, K, Z = invariants(S2, p)
    if t not in reps_t(p) or canon_K(K, p) != K: return False
    Tc = tangent_c(S2, p)
    return all(tuple(sorted((z - c) % p for z in Z)) >= Z for c in Tc)

def sat_with(S2, p, k, s, flags):
    pts, idx, lines = plane(p)
    lo, hi = [c[2:] for c in cases(p) if c[:2] == (k, s)][0]
    _, _, cnf = build2(p, k, s, lo, hi, drop=('pt', 't4'), **flags)
    with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as f:
        cl = cnf.cl + [[i + 1 if P in S2 else -(i + 1)] for i, P in enumerate(pts)]
        f.write(f"p cnf {cnf.n} {len(cl)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cl))
    r = subprocess.run([CAD, "-q", f.name], capture_output=True, text=True).stdout
    os.unlink(f.name)
    return "s SATISFIABLE" in r

def flagsets(S2, p):
    t, K, Z = invariants(S2, p)
    M = set(K) - {0, 1}
    out = [dict(l1=t, p0=M, size2=True), dict(l1=t, p0=M, size2=True, l2=set(Z), elz=True)]
    if M:
        m = min(M); Zm = {z for z in range(1, p) if (1, m, z) in S2}
        out.append(dict(l1=t, p0=M, size2=True, l2=set(Z), elz=True, lx=(m, Zm)))
    return out

def main():
    random.seed(1)
    maxc = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    negs = []
    for path, p in SETS:
        S = read(path, p)
        pts, idx, lines = plane(p)
        Ls = [L for L in pts]          # dual coordinates
        cnt = {L: sum(on(L, P, p) for P in S) for L in Ls}
        f = {P: sum(cnt[L] == 4 for L in Ls if on(L, P, p)) for P in S}
        k, s = max(f.values()), len(S)
        assert min(cnt.values()) >= 1 and max(cnt.values()) <= 4
        nfl, ncan, nchk = 0, 0, 0
        tight, GP, ntight = s == 3 * k + 1, pgl(p), 0
        for P0 in sorted(S):
            if f[P0] != k: continue
            canP = []   # R10 (tight cases): over all L0, normal forms with K = canon_P(K)
            for L0 in [L for L in Ls if on(L, P0, p) and cnt[L] == 1]:
                four = [L for L in Ls if on(L, P0, p) and cnt[L] == 4]
                can = []
                for L1, L2 in itertools.permutations(four, 2):
                    rest = [P for P in S if on(L1, P, p) and P != P0]
                    for Q1, R in itertools.permutations(rest, 2):
                        for M1 in [L for L in Ls if on(L, Q1, p) and cnt[L] == 1]:
                            S2 = normal_form(S, P0, L0, L1, Q1, M1, L2, R, p)
                            if canonical(S2, p): can.append(S2)
                            elif len(negs) < 20 and invariants(S2, p)[0] in reps_t(p) and canon_K(invariants(S2, p)[1], p) == invariants(S2, p)[1]:
                                negs.append((S2, p, k, s))
                nfl += 1
                assert can, f"(a) fails: {path} P0={P0} L0={L0}"
                ncan += len(can)
                canP += [S2 for S2 in can if tight and canon_P(invariants(S2, p)[1], p, GP) == invariants(S2, p)[1]]
                for S2 in random.sample(can, min(maxc, len(can))):
                    for fl in flagsets(S2, p):
                        assert sat_with(S2, p, k, s, fl), f"(b) fails: {path} {fl}"
                        nchk += 1
            if tight:
                assert canP, f"R10 fails: {path} P0={P0}"
                ntight += 1
        print(f"  R10 (tight s=3k+1): {ntight} points P0 each have a normal form with K = canon_P(K)" if tight else "  not tight")
        print(f"{os.path.basename(path)} p={p} k={k} s={s}: {nfl} flags (P0,L0), {ncan} canonical normal forms, every flag has >=1; {nchk} CNF checks SAT")
    # (c) negative control: t, K canonical but Z not lexmin among the translates: --elz must reject it
    rej = 0
    for S2, p, k, s in negs:
        t, K, Z = invariants(S2, p)
        assert sat_with(S2, p, k, s, dict(l1=t, p0=set(K) - {0, 1}, size2=True, l2=set(Z)))
        rej += not sat_with(S2, p, k, s, dict(l1=t, p0=set(K) - {0, 1}, size2=True, l2=set(Z), elz=True))
    print(f"negative control: {rej}/{len(negs)} non-lexmin-Z normal forms rejected by --elz (all accepted without it)")
    assert rej == len(negs) and negs

if __name__ == "__main__":
    main()
