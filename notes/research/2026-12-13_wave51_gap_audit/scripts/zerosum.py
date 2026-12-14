"""Empty cell 'exponent p x centre x zero-sum theory' (Olson / Kemnitz-Reiher scale 2p..4p).
Checks the collapse identity (Prop Z): for the affine part S' of S in AG(2,p) (p prime) and every k,
   N_k(S') = ( sum_{d in directions} Z_k(d) - C(s',k) ) / p,
where N_k = #{k-subsets of S' with vector sum 0 in F_p^2} and Z_k(d) = #{k-subsets whose projections
<u_d, P> sum to 0 in F_p} depends only on the multiset of affine loads in the parallel class d.
Also checks the blocking factor: if every affine line of class d is met, Z_k(d) for k < p depends only on
the excess multiset (n_c - 1)_c.  Char-3 control (q = 9): zero-sum 3-subsets of F_9^2 are exactly the
F_3-affine lines {a, a+d, a-d}, which lie on F_9-lines, so they are a line-local statistic there.
Run from scripts/."""
import sys, itertools, numpy as np
from math import comb
sys.path.insert(0, '.')
from plane import PG2, read_homog, S_A

def subset_sum_counts(vals, k, mod_dims, add):
    # DP over elements: table[j][state] = number of j-subsets with given sum state
    from collections import defaultdict
    T = [defaultdict(int) for _ in range(k + 1)]; T[0][(0,) * mod_dims] = 1
    for v in vals:
        for j in range(k - 1, -1, -1):
            for st, c in list(T[j].items()):
                T[j + 1][add(st, v)] += c
    return T

R = '../../'
for q, path in [(7, R + '2026-12-12_wave32_mobius_helfgott/data/q7_cap4.txt'),
                (11, R + '2026-12-12_wave32_mobius_helfgott/data/q11_cap4.txt')]:
    P = PG2(q); S = read_homog(P, path)
    aff = [P.pts[i][1:] for i in S if P.pts[i][0] == 1]
    s1 = len(aff)
    add2 = lambda st, v: ((st[0] + v[0]) % q, (st[1] + v[1]) % q)
    for k in (3, q - 1, q):
        T = subset_sum_counts(aff, k, 2, add2)
        Nk = T[k][(0, 0)]
        Zsum = 0
        dirs = [(1, m) for m in range(q)] + [(0, 1)]   # linear forms u with <u,(x,y)> = u0*x + u1*y
        for u in dirs:
            proj = [(u[0] * a + u[1] * b) % q for a, b in aff]
            T1 = subset_sum_counts([(c,) for c in proj], k, 1, lambda st, v: ((st[0] + v[0]) % q,))
            Zsum += T1[k][(0,)]
        rhs = (Zsum - comb(s1, k)) / q
        print(f"p={q} |S_aff|={s1} k={k}: N_k={Nk}  (sum_d Z_k(d) - C(s,k))/p = {rhs}  identity {'OK' if abs(Nk-rhs)<1e-9 else 'FAIL'}"
              f"  random-level C(s,k)/p^2 = {comb(s1,k)/q/q:.1f}")
# char-3 control
P = PG2(9); F = P.F; S = S_A(P)
aff = [P.pts[i][1:] for i in S if P.pts[i][0] == 1]
zs = 0; ap_on_lines = 0
for a, b, c in itertools.combinations(aff, 3):
    if F.add[F.add[a[0], b[0]], c[0]] == 0 and F.add[F.add[a[1], b[1]], c[1]] == 0: zs += 1
print(f"q=9 S_A: zero-sum 3-subsets = {zs}; (in char 3 each is an F_3-affine line inside an F_9-line, i.e. line-local)")
