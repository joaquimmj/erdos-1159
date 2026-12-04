# part E (theory): case 6-27 of PG(2,13), and strengthened SAT cases

## 0. Headline (2026-12-03, second session)
- **[proved, exhaustive exact search]** Case 6-27 with t4 = 39 is impossible (section 5): power-sum (Redei-type)
  lemma on the 13 parallel classes of the affine part, plus an exhaustive search over the per-direction line-size
  patterns; two independent implementations (tomo.py, tomo2.c) find no set. Tested against brute force on p = 5, 7.
  More generally: **no cap-4 blocking set of PG(2,13) with t2 = 0 has a point of type (1,0,13,0)**.
- With D's verified certificates (6-27 only has t4 in {39,40}) the case **6-27 reduces to t4 = 40** (not excluded).
- **[proved]** t4 = 40 structure (section 6): the 2-secants form a triangle or a 3-edge path with a middle 2-secant XY,
  X and Y of type (3,2,3,6); all S-points have v4 in {4,6} (triangle) or v4 = 6 except two with v4 = 5 (path).
  **[open]** SAT on the resulting affine frame (gen640.py, two cubes): no verdict in 1,700 s per cube (kissat).
- Nothing else excluded: the 26 remaining cases stay open (6-27 is now half done); q = 11 (5,20) not attacked.

Labels: **[proved]** = written derivation + exact integer check by a script here; **[solver]** = SAT verdict;
**[open]**. Nothing here was committed or pushed.

## 1. Setting and equations used
S is a minimal cap-4 blocking set of PG(2,13), |S| = s, t_i = #lines meeting S in i points, v_i(P) = #lines through P
meeting S in i points. A case (k, s) of `gen_cube.py 13 --list` means: max_{P in S} v_4(P) = k.
Equations (all double counting; they are D's (E0)-(E3), see results/counting/ (level-1) NOTE_trackD.md section 2):
- (E0) P in S: sum_i v_i = 14, sum_i (i-1) v_i = s-1, v_1 >= 1 (minimality). P not in S: sum_i v_i = 14, sum_i i v_i = s.
- (E1) sum_{all P} v_i(P) = 14 t_i; sum_{P in S} v_i(P) = i t_i.
- (E2) sum_P C(v_i(P), 2) = C(t_i, 2) (two distinct lines meet in exactly one point).
- (E3) for a line l with |l cap S| = i: sum_{Q in l} v_j(Q) = t_j + 13 [i = j].
`check_counts.py` asserts (E0)-(E3) literally on Klein's 21-set of PG(2,11), the four PG(2,7) sets in
`results/test_sets/`, and 10 random sets of PG(2,5), PG(2,7) (all pass).

## 2. Case 6-27, t4 = 39 [proved reduction; SAT part see section 4]
D's verified certificates (`results/counting/ (level-1) verify_out_p13.txt`) leave t4 in {39, 40} for 6-27. NB: the task text said the
t-vector of 6-27 is unique; it is not: t4 = 40, t = (104,3,36,40), is also left open (section 3).
For s = 27, t4 = 39 the identities of ENCODING.md section 1 force t = (105, 0, 39, 39) (`check_counts.py`).

**2.1 Types.** t2 = 0, so v_2 = 0 everywhere. P in S: v1+v3+v4 = 14, 2 v3 + 3 v4 = 26, v4 <= 6 (case k = 6):
v4 in {0,2,4,6}, types (1,0,13,0), (2,0,10,2), (3,0,7,4), (4,0,4,6). P not in S: v1+v3+v4 = 14, v1+3v3+4v4 = 27,
so 2 v3 + 3 v4 = 13: types (8,0,5,1) ("u") and (9,0,2,3) ("w").
**2.2 Counts.** a_0, a_2, a_4, a_6 = numbers of S-points with v4 = 0,2,4,6; u, w as above.
a_0+a_2+a_4+a_6 = 27; (E1, S) 2a_2+4a_4+6a_6 = 4*39 = 156; u + w = 183-27 = 156;
(E1, all) u + 3w + 156 = 14*39 = 546; (E2, i = 4) a_2 + 6a_4 + 15a_6 + 3w = C(39,2) = 741.
So w = 117, u = 39, 3a_0 + 2a_2 + a_4 = 3, and 15a_0 + 14a_2 + 9a_4 = 15, whose only solution is
**a_0 = 1, a_6 = 26** (`check_counts.py` enumerates all integer solutions: exactly one).
**2.3 Structure.** Let P0 be the S-point of type (1,0,13,0) and A = S \ {P0} (26 points of type (4,0,4,6)).
P0 has exactly one tangent L0 and the other 13 lines through P0 are 3-secants, so each contains exactly 2 points of A.
Every line meets S in 1, 3 or 4 points.
**2.4 Normalisation** (`test_norm627.py` checks the maps exhaustively). PGL(3,13) is transitive on flags:
P0 = (0,0,1), L0 = {x = 0}. The flag stabiliser contains (x,y,z) -> (x, y - mu x, z), which sends the line y = mu x
to y = 0: so L1 = {y = 0} is a line through P0, S cap L1 = {P0, (1,0,a), (1,0,b)}, a != b.
(x,y,z) -> (x, y, z - a x) then diag(1,1,1/(b-a)) send them to (1,0,0), (1,0,1), fixing P0 and L0 (as a set).
Take any S-point Q = (1, m, z0) with m != 0 (exists: 26 > 2). G(x,y,z) = (x, y/m, z - (z0/m) y) fixes P0, L0 (as a
set), (1,0,0), (1,0,1) and sends Q to (1,1,0).
**2.5 CNF** `gen627a.py [--v4] [--cube ...]`: x_P for the 183 points; units P0, (1,0,0), (1,0,1), (1,1,0) in S; the
other 13 points of L0 not in S; each line through P0 other than L0 meets S in exactly 3; every line meets S in
1..4 points and not exactly 2. (These imply |S| = 1 + 13*2 = 27.) Option `--v4` adds consequences of 2.1-2.2:
P in S, P != P0 => v4(P) = 6; P not in S => v4(P) in {1, 3}; P in L0 \ {P0} => v4(P) = 3 (by (E3) on L0:
sum_{Q in L0} v4(Q) = 39, P0 contributes 0, the other 13 points are u or w, so 13 + 2#w = 39, all 13 are w).
Cardinalities use the counter of `src/gen_cube.py` (full equivalence; `test_counter.py` checks by unit propagation
that g_j <-> (sum >= j) for 3000 random inputs).
**2.6 Cubes.** By 2.3, S cap {y = x} = {P0, (1,1,0), (1,1,c)} for exactly one c in {1..12}. `--cube "1:0,c"`,
c = 1..12, are exhaustive: the disjunction of the 12 cubes is implied by the CNF.

## 3. Case 6-27, t4 = 40 [proved reduction]
t = (104, 3, 36, 40). Sum_{P in S} v4 = 160 = 6*27 - 2 and v4 <= 6, so **every S-point lies on 4, 5 or 6 four-secants**.
Generic frame (used for every (s, t) with t2 >= 1), `gen_t.py p k s t4 [vlo]`: let l be a 2-secant, S cap l = {A, B};
tangents T_A at A and T_B at B exist (minimality), T_A, T_B != l. C = T_A cap T_B is not on l (else C = A = B) and
not in S. Any further S-point D is off l, T_A, T_B. No three of A, B, C, D are collinear, so a projectivity maps
them to (1,0,0), (0,1,0), (0,0,1), (1,1,1); then l = {z=0}, T_A = {y=0}, T_B = {x=0}.
CNF: those units; every line 1..4; exactly t2 lines with exactly 2 points; |S| = s; t4 4-secants; every S-point on
vlo..k 4-secants. Soundness test `test_gen_t.py`: for the PG(2,7) cap-4 sets in `results/test_sets/` (all have
t2 >= 1), 40 random frames each (all 34/36 frames for two of them) map the set to a model of the CNF (cadical: SAT).
vlo: max(0, s - 1 - 2p) (ENCODING.md section 6) and k - (k s - 4 t4) (as above). For 6-27/t4=40, vlo = 4.

## 4. SAT attempts of the previous session (no verdict)
`gen627a.py --v4 [--u]` (whole case and the 12 cubes of 2.6) and `gen_t.py` for t4 = 40: kissat gave no verdict in
300 s per cube (c1, c2, c3) and 900-1200 s for the uncubed CNFs (`a.out`, `a4.out`, `au.log`, `b.log`). Superseded for
t4 = 39 by section 5.

## 5. Case 6-27, t4 = 39 is impossible [proved: lemma + exhaustive exact search, two implementations]
**5.1 Affine model.** From 2.3: P0 has type (1,0,13,0) and t2 = 0. Take L0 (the unique tangent at P0) as the line at
infinity and P0 as the vertical direction. A := S \ {P0} lies in AG(2,13), |A| = 26.
(i) a vertical line x = a is a line through P0 other than L0, i.e. a 3-secant of S, so it has exactly 2 points of A;
(ii) a non-vertical affine line y = mx + c does not contain P0, so |l cap A| = |l cap S| is in {1,3,4}
(blocking, cap 4, and t2 = 0). Nothing else is used (in particular not the per-direction profile of 2.6; both
profiles (two 3-lines, three 4-lines) and (five 3-lines, one 4-line) are searched).
For slope m let n_m(c) = |A cap {y = mx + c}|, e_m := n_m - 1 in {0,2,3}, sum_c e_m(c) = 13 ("config" of m).
**5.2 Power-sum lemma.** For 1 <= k <= 11: P_k(m) := sum_c e_m(c) c^k (mod 13) is a polynomial in m of degree <= k-1.
Proof. Every point of A lies on exactly one line of slope m, so sum_c n_m(c) c^k = sum_{(a,b) in A} (b - m a)^k
= sum_i C(k,i) (-m)^i sum_A a^i b^(k-i), a polynomial of degree <= k in m whose m^k coefficient is (-1)^k sum_A a^k
= (-1)^k * 2 * sum_{a in GF(13)} a^k = 0 by (i), since sum_{x in GF(13)} x^k = 0 for 1 <= k <= 11 (12 does not
divide k). The same fact gives sum_c c^k = 0, so P_k(m) = sum_c n_m(c) c^k. QED.
Hence, once P_k is known on k distinct slopes, it is determined on all 13 (Lagrange over GF(13)).
**5.3 Symmetry.** For beta != 0, gamma, delta in GF(13), (a,b) -> (beta a + gamma, beta b + delta) maps vertical lines
to vertical lines and the line y = mx + c to y = mx + (beta c + delta - m gamma) (same slope). So it maps every A of
5.1 to another one, with e'_m(beta c + delta - m gamma) = e_m(c). First choose (beta, delta) so that the slope-0 config
becomes the minimum of its orbit under c -> beta c + delta; then gamma (which fixes slope 0) so that the slope-1 config
becomes the minimum of its 13 translates. So WLOG: config(0) is in REP0 and config(1) in CAN1 (tomo.py).
**5.4 Search** (`tomo.py 13`): slope 0 over REP0 (151 orbits of the 23,166 configs), slope 1 over CAN1, then the other
slopes one at a time; every candidate config must match the values of P_1..P_d predicted from the slopes already
chosen (d = number chosen, capped at 11); a node is cut only if some open slope has no matching config. At a leaf
(all 13 slopes) A is rebuilt (a point is in A iff its 13 configs sum to 24, every point must give 24 or 11: the 14
lines through an affine point P meet A in 26 + 13[P in A] points in total, 2 of them on the vertical line) and
checked line by line against all 13 configs and the columns.
**Result: no solution** (`tomo13.log`; nodes per depth 151, 20701, 2598055, 18760683, 164333, 957, 781, 151 x6).
The 151 leaves are the expected "virtual" solutions: all 13 configs equal (the moments of a weight concentrated on
the column x = 0 satisfy 5.2); each is rejected by the rebuild check.
**Second implementation** `tomo2.c` (C, written separately: configs as {0,2,3}^13 with sum 13; fixed slope order
0..12, no forward checking; slope 1 not symmetry-reduced): **no solution** (`tomo2.log`; 1963 = 151 x 13 leaves,
i.e. the virtual solutions concentrated on each of the 13 columns, all rejected).
**Tests.** `test_tomo.py p sizes` compares tomo.py with the independent brute force `bf_tomo.c` (all 2-per-column
sets, no power sums, no symmetry): p=5 sizes {1,2,3,4} (100 sets), {0,1,2,3} (1,100), {0,1,2,3,4} (75,450),
{1,3,4} (0); p=7 {1,2,3,4} (0): in every case tomo.py's output covers every brute-force solution up to the maps of
5.3 and contains no non-solution. The config generator used for p=13 equals the product generator for p=5,7,11.
`test_lemma.py` checks the lemma literally (degree <= k, exact top coefficient) on 40 random sets of AG(2,p),
p = 5,7,11,13, and on affine parts of Klein's PG(2,11) set and the PG(2,7) test sets (negative control: claiming
degree <= k-1 for arbitrary sets fails).
**Conclusion.** With D's certificates (t4 in {39,40} for 6-27), **case 6-27 reduces to t4 = 40**.
Dependencies: D's verified certificates; the counting of 2.2 (`check_counts.py`); lemma 5.2 (proof above);
correctness of tomo.py / tomo2.c (two implementations agree, tests above). Not a DRAT proof: a human should read
tomo.py (about 100 lines).

## 6. Case 6-27, t4 = 40: structure [proved] and SAT frame
t = (104, 3, 36, 40); sum_{P in S} (6 - v4(P)) = 6*27 - 4*40 = 2, so 4 <= v4 <= 6 on S.
**6.1 Lemma** (`check640.py`, exact enumeration). S-types (v1,v2,v3,v4) with sum 14, v2 + 2v3 + 3v4 = 26, v1 >= 1,
4 <= v4 <= 6 are the 10 listed by the script; v2 odd only for v4 = 5 (deficit 1); v2 = 2 only for (3,2,3,6) and
(2,2,6,4) (deficit 2); v2 = 0 only for (4,0,4,6), (3,0,7,4). The 2-secant graph G (vertices S, edges the three
2-secants; simple, deg = v2) has total deficit <= 2, hence at most two vertices of odd degree. Of all 3-edge graphs
only the triangle and the 3-edge path survive (script: all 3-edge graphs on 6 labelled vertices). Hence:
- path U-X-Y-V: U, V have type (3,1,5,5) (deficit 1 each), so every other S-point has v4 = 6; X, Y are (3,2,3,6);
- triangle XYZ: at most one vertex is (2,2,6,4), so two of them, X and Y, are (3,2,3,6); every S-point has
  v4 in {4,6} (no v2 = 0 type has v4 = 5).
In both cases L0 := XY is a 2-secant whose other 2-secants meet it in X or Y, so every line through a point
D in L0 \ {X,Y} other than L0 meets S in 1, 3 or 4 points (D is not in S). Outside points: v2 + 2v3 + 3v4 = 13, so
v4 <= 4.
**6.2 Frame** (`gen640.py`, builder `gen2sec.py`). L0 at infinity, X = vertical, Y = horizontal direction,
A = S \ {X,Y} (25 affine points). Lines through X other than L0 (columns) meet A in |l cap S| - 1 points: X's
pencil (3,2,3,6) minus L0 gives A-sizes {0,0,0, 1, 2,2,2, 3 x6}, the size-1 column being the other 2-secant through X;
same for rows and Y. Translations (a,b) -> (a+g, b+d) move that column to x = 0 and that row to y = 0. Triangle: both
contain only Z, so Z = (0,0). Path: column 0 = {U = (0,u)}, row 0 = {V = (v,0)}; u != 0 (else U is on row 0, U = V),
v != 0; scalings (a,b) -> (a/v, b/u) give U = (0,1), V = (1,0). Every other affine line has size in {1,3,4}.
4-secants: 6 columns + 6 rows of A-size 3, and 40 - 12 = 28 other lines. v4 rules as in 6.1.
**Soundness test** `test_gen2sec.py`: on the four PG(2,7) cap-4 sets of `results/test_sets/`, for 12 choices of a
2-secant XY and random frames, the builder with parameters read off the real set accepts it (all x fixed, unit
propagation, no conflict); negative controls (t4 + 1; true v4 forbidden at one point) conflict.
**6.3 SAT runs** (`t40/`, `runc.sh`: kissat with DRAT proof, drat-trim if UNSAT): path cube **no verdict in
1,700 s**; triangle cube **no verdict in 1,700 s** (`t40/path.res`, `t40/tri.res`). sha256 (first 16 hex): path.cnf b12b5e1e3c9c4172, tri.cnf
6a218ea34032950b.

## 7. Why the tomography search does not extend cheaply
The t4 = 39 search is fast because the vertical pencil is uniform (2 points per column), so sum_A a^k = 0 and the k-th
power sum has only k unknown coefficients. In the t4 = 40 frame the columns have sizes {0,1,2,3}: either the column
pattern is enumerated (~2,300 classes, each a full search) or every power sum has one more unknown; estimated
10^10-10^11 nodes, not attempted. A uniform pencil needs a point of type (1,0,13,0) (s = 27, P0 in S) or an outside
point on 13 two-secants; neither is forced in the other open cases (for 8-27 with t4 = 39 the integer type counts
allow no (1,0,13,0) point, since the count solution with one is the k = 6 one).
