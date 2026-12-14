"""Exact (rational) check of the protection lemma for the CG closures of
   P(q,C) = {x in [0,1]^N : 1 <= s_L <= C for every line L}.

Type-(a,b) points (parameter r):  x_j = 1 on A, 0 on T, 1/r elsewhere, A and T disjoint,
|A| <= a, |T| <= b(r-1).  S_k = union of types with a+b <= k.
Lemma (memo §3): if S_{k+1} is contained in a convex set Q then S_k is contained in Q^(1).
Base: S_K is contained in P iff  (I_K) q+1+K(r-1) <= C r  and  (II_K) q+1-K(r-1) >= r
(worst cases: A or T inside one line; needs K(r-1) <= q+1 for (II) to be the worst case, else
T cannot sit in one line and the condition is only sufficient).
Hence (1/r)*1 lies in P^(K) and the CG rank is >= K+1 when the integer hull is empty.

This script
 (1) tabulates, for each (q,C), the largest K admitting an integer r (pure arithmetic);
 (2) on the real planes PG(2,q), q in {5,7,9,27}, tests the one-step construction of the lemma
     exactly (Fractions) on random integer objectives c and random points of S_k: the produced x
     must be of type (a+1,b), (a-1,b) or (a,b+1) and satisfy c.x >= ceil(c.x0);
 (3) checks S_K inside P exactly on random type-(a,b) points (all line sums), plus the worst cases."""
import sys, random, math
from fractions import Fraction as Fr
from plane import plane

def valid_r(q, C, K):
    return [r for r in range(2, q + 3) if K <= q + 1 and q + 1 + K * (r - 1) <= C * r and q + 1 - K * (r - 1) >= r]

def maxK(q, C):
    K = 0
    while K <= q + 1 and valid_r(q, C, K + 1):
        K += 1
    return K

def table():
    print("largest K with an integer r  (=> CG rank >= K+1);  floor((C-1)/2) shown for comparison")
    qs = [5, 7, 8, 9, 11, 13, 17, 27, 49, 101, 307, 1009, 10007]
    print("C\\q " + " ".join(f"{q:>5}" for q in qs))
    for C in range(3, 9):
        print(f"{C:>3} " + " ".join(f"{maxK(q, C):>5}" for q in qs) + f"   | {(C-1)//2}")
    for q, C in [(5, 3), (7, 3), (9, 3), (27, 3), (13, 4), (27, 4), (101, 4), (101, 5)]:
        r1 = valid_r(q, C, 1)
        N = q * q + q + 1
        print(f"q={q} C={C}: r valid for K=1: {r1}; k = N/r in "
              f"[{float(Fr(N, max(r1))):.2f}, {float(Fr(N, min(r1))):.2f}]" if r1 else f"q={q} C={C}: none")

def point(N, A, T, r):
    x = [Fr(1, r)] * N
    for j in A: x[j] = Fr(1)
    for j in T: x[j] = Fr(0)
    return x

def in_P(x, lines, C):
    return all(0 <= v <= 1 for v in x) and all(1 <= sum(x[P] for P in L) <= C for L in lines)

def step(x0, A, T, c, r):
    """the construction of the lemma; returns (x, A', T', case)."""
    N = len(x0)
    cx = sum(ci * xi for ci, xi in zip(c, x0))
    theta = math.ceil(cx) - cx
    if theta == 0:
        return x0, A, T, "integral"
    pos = [j for j in range(N) if j not in A and c[j] > 0]
    if pos:
        j = pos[0]
        return point(N, A | {j}, T - {j}, r), A | {j}, T - {j}, "raise"
    negA = [j for j in A if c[j] < 0]
    if negA:
        j = negA[0]
        return point(N, A - {j}, T, r), A - {j}, T, "lowerA"
    R = [j for j in range(N) if j not in A and j not in T and c[j] < 0]
    R.sort(key=lambda j: c[j])
    Tp, w = set(), 0
    for j in R:
        if w >= r - 1 or len(Tp) >= r - 1: break
        Tp.add(j); w += -c[j]
    return point(N, A, T | Tp, r), A, T | Tp, "lowerT"

def test_plane(q, C, K, r, trials, seed=1):
    F, pts, idx, norm, lines = plane(q)
    N = len(pts)
    rnd = random.Random(seed)
    bad = 0; cases = {}
    # (3) worst cases + random points of S_K inside P
    for L in lines[:3]:
        Ls = list(L)
        if K <= len(Ls):
            assert in_P(point(N, set(Ls[:K]), set(), r), lines, C), "worst A"
        tsz = min(K * (r - 1), len(Ls))
        assert in_P(point(N, set(), set(Ls[:tsz]), r), lines, C), "worst T"
    for _ in range(trials // 4):
        a = rnd.randint(0, K); b = K - a
        A = set(rnd.sample(range(N), a)); rest = [j for j in range(N) if j not in A]
        T = set(rnd.sample(rest, min(b * (r - 1), len(rest))))
        assert in_P(point(N, A, T, r), lines, C), "S_K not in P"
    # (2) one-step construction
    for _ in range(trials):
        k = rnd.randint(0, K - 1)
        a = rnd.randint(0, k); b = k - a
        A = set(rnd.sample(range(N), a)); rest = [j for j in range(N) if j not in A]
        T = set(rnd.sample(rest, rnd.randint(0, min(b * (r - 1), len(rest)))))
        x0 = point(N, A, T, r)
        mode = rnd.random()
        sup = rnd.sample(range(N), rnd.randint(1, min(N, 12)))
        c = [0] * N
        for j in sup:
            c[j] = rnd.choice([-3, -2, -1, -1, 1, 2]) if mode < 0.5 else rnd.choice([-2, -1, -1, -1])
        x, A2, T2, case = step(x0, A, T, c, r)
        cases[case] = cases.get(case, 0) + 1
        cx0 = sum(ci * xi for ci, xi in zip(c, x0)); cx = sum(ci * xi for ci, xi in zip(c, x))
        typ_ok = A2.isdisjoint(T2) and len(A2) + math.ceil(len(T2) / (r - 1) if r > 1 else 0) <= k + 1 \
            and len(A2) <= K and len(T2) <= (k + 1 - len(A2)) * (r - 1) if r > 1 else True
        if cx < math.ceil(cx0) or not typ_ok or not in_P(x, lines, C):
            bad += 1
    return N, bad, cases

if __name__ == "__main__":
    table()
    for q, C, K in [(5, 3, 1), (7, 3, 1), (9, 3, 1), (27, 3, 1), (7, 5, 2), (9, 5, 2), (13, 4, 1)]:
        rs = valid_r(q, C, K)
        if not rs:
            print(f"q={q} C={C} K={K}: no r"); continue
        r = rs[0]
        N, bad, cases = test_plane(q, C, K, r, trials=200 if q < 27 else 30)
        print(f"PG(2,{q}) C={C} K={K} r={r}: (1/{r})*1 in P^({K}) [k={float(Fr(N, r)):.3f}]; "
              f"exact random step tests: failures={bad}, cases={cases}")
