# R8 (`--elz`) and R9 (`--size2`): soundness

## R8 (`--elz`, needs `--l2 Z`). M1 = the tangent at Q1 that makes Z lexmin
The elations E_c: (x, y, z) -> (x, y, z - c y) (centre P0, axis L1) fix P0, L0 = {x=0}, every point of L1 (so Q1, R,
t) and every line through P0 (so L2 and M); they map the line {z = c y} through Q1 to M1 = {z = 0} and the point
(1,1,z) of L2 to (1,1,z-c). So for fixed (P0, L0, L1, Q1, R, L2) the normal forms obtained from the different tangents
{z = c y} at Q1 (c in the tangent set T, 0 in T) have L2-sets Z - c, c in T, and nothing else changes. Choose the
tangent with lexmin Z - c (sorted tuples). Then in subcase Z: for every c in {1..p-1} \ Z with sorted(Z - c) <lex Z,
the line {z = c y} is not a tangent: clause OR_{x in F_p} x_{(x:1:c)}. (c in Z needs nothing: (1,1,c) in S.)
Sound for any solution; the 220 Z-subcases stay, but the subcase of rank j in its translation orbit gets j such
clauses (j = 0..9, 22 subsets each), and each solution normal form now lies in exactly one Z-subcase per
(P0, L0, L1, Q1, R, L2) instead of in |T| of them. Test: `test_elz.py` (normal forms of the q = 7 / 11 sets built
from every tangent at Q1: their Z's are translates of each other; the lexmin one is accepted by the --elz CNF).

## R9 (`--size2`, needs `--p0 M`). |S| = s counted on the pencil of P0
The 14 lines through P0 partition S \ {P0}. In a (k, s, t, M) subcase L0 carries no further point, each of the k
4-secants y = mu x (mu in K = {0, 1} ∪ M) carries exactly 3 (already forced by the line counters), so
|S| = s  <=>  #{points (1, mu, z) in S : mu not in K} = s - 1 - 3k.  `--size2` replaces the 183-input |S| counter
by this (13(13-k)-input) one. Equivalent given the other clauses, hence sound. Checked in `test_elz.py`.
Tight cases s = 3k + 1 ((7,22), (8,25), (9,28), (10,31), (11,34)): every non-4-secant line through P0 is a tangent.
