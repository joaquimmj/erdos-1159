# Encoding and proofs (PG(2,p), p prime, cap C)

Notation: S a set of s points, t_i the number of lines meeting S in exactly i points, N = p²+p+1.
"Cap-C blocking set": 1 ≤ |S ∩ ℓ| ≤ C for every line ℓ.

## 1. Count identities
Σ t_i = N,  Σ i t_i = (p+1)s (count point-line incidences),  Σ i(i−1) t_i = s(s−1) (ordered pairs of points
of S, each pair on exactly one line).

## 2. Quadratic bound and c ≥ 4 for q ≥ 5
Since 1 ≤ i ≤ C, Σ (i−1)(C−i) t_i ≥ 0. Expanding with §1: s² − (C(p+1)+1)s + C·N ≤ 0.
For C = 3 the discriminant is (3q+4)² − 12(q²+q+1) = −3q² + 12q + 4 < 0 for q ≥ 5 (any plane of order q):
**no cap-3 blocking set exists for q ≥ 5.** For C = 4, p = 13 this gives 20 ≤ s ≤ 37.
(The same bound is recorded, unreviewed, on plasma-ai/erdos L27; this is our own derivation.)

## 3. Minimal reduction
If S is a cap-C blocking set, so is any inclusion-minimal blocking subset S' ⊆ S (intersections only shrink and
stay ≥ 1). In a minimal blocking set every point P lies on a tangent (else S' \ {P} still blocks). All statements
below are about such a minimal S, so a cap-4 set exists iff a minimal one does.

## 4. Many 4-secants (p = 13, C = 4)
`src/gen_cube.py` enumerates all integer solutions (t1,…,t4) of §1 for each s in [20,37]. Every solution has
t4 ≥ 29 (exact table: `python3 src/gen_cube.py 13 --list`, and `t_solutions`). Let f(P) be the number of 4-secants
through P ∈ S. Then Σ_{P∈S} f(P) = 4 t4, so k := max f(P) ≥ 4 t4 / s, and also 4 t4 ≤ k s.

## 5. Normalisation (each step a collineation fixing everything fixed before)
1. Choose P0 ∈ S with f(P0) = k and a tangent L0 at P0 (exists by §3). PGL(3,p) is transitive on flags:
   P0 = (0,0,1), L0 = {x = 0}.
2. The flag stabiliser acts as AGL(1,p) on the p lines through P0 other than L0, transitively: a 4-secant
   L1 through P0 becomes {y = 0}.
3. Elations with centre P0 and axis L0, (x,y,z) ↦ (x,y,z+ax), fix every line through P0 and move (1,0,b) to
   (1,0,b+a): a point Q1 ∈ S ∩ L1 \ {P0} becomes (1,0,0).
4. Q1 has a tangent M1 (≠ L1). M1 meets L0 at (0,1,r); (x,y,z) ↦ (x,y,z−ry) (centre P0, axis L1) fixes all lines
   through P0 and sends M1 to {z = 0}.
5. k ≥ 2, so a second 4-secant L2 through P0, y = μx, exists; diag(1,1/μ,1) sends it to {y = x} and fixes P0, L0,
   L1, Q1, M1.
6. L1 is a 4-secant, so besides P0 and Q1 it has two more points of S; pick one, (1,0,t) with t ≠ 0; diag(1,1,1/t) sends it
   to R = (1,0,1) and fixes P0, L0, L1, Q1, M1, L2.
`src/test_cube.py` re-derives these maps by linear algebra for 72 of the 24,192 admissible choices (`test_known`) and a
random sample of 150 over all choices (`test_combined`) on the known PG(2,11)
cap-4 set and checks every image satisfies the CNF.

## 6. Constraints of a (k, s) cube
- per line: Sinz counter with full equivalence, ≥ 1 and ≤ 4; y_ℓ ⇔ |ℓ ∩ S| = 4
- units: P0, Q1, R ∈ S; other points of L0 and M1 ∉ S; y_{L1} = y_{L2} = 1
- exactly k of the lines through P0 have y = 1
- for every point P ≠ P0: x_P ⇒ Σ_{ℓ∋P} y_ℓ ≤ k (k is the maximum), and x_P ⇒ Σ_{ℓ∋P} y_ℓ ≥ s − 1 − 2p
  (P has a tangent, j lines with 3 further points, the other p − j lines ≤ 2 further: s − 1 ≤ 3j + 2(p − j))
- |S| = s exactly; t4 = Σ y_ℓ in the window of §4 restricted by 4 t4 ≤ k s
- cases kept only if 1 + 3k ≤ s ≤ 1 + 3k + 2(p − k)
Option `--drop pt,t4,size`: the per-point bounds, the t4 window and |S| = s are consequences of the case
definition, so omitting them only enlarges the solution set: an UNSAT verdict on the reduced CNF still proves the case.
Calibration (REVIEW.md): on the known-SAT q=11 case (4,21) the full CNF gets no verdict in 2 h, `--drop pt,t4` is
solved in 326 s. `cubes.yml` uses `--drop pt,t4` by default.
For p = 13 this leaves 37 cases (`results/cases_q13_cap4.txt`), k ∈ {6,…,12}. Cases are exhaustive: every
minimal cap-4 set falls in the case (k, s) = (max f, |S|).

**UNSAT for PG(2,13), cap 4, needs: all 37 cases UNSAT, each with a drat-trim `s VERIFIED` proof, plus this
document checked by a human.**

## 7. Comparison with the earlier cube split (pw/erdosproblemaday-verification, 1159)
Their cubes fix the largest and second-largest further-point counts (c1, c2) on lines through P0. By §4, every
P0 maximising f lies on ≥ 6 four-secants, so their open cubes (2,2) and (3,2) contain no such normalised
solution once P0 is chosen to maximise f; their (3,3) cube is what our 37 cases split further.

## 8. Split on the fourth point of L1 (`--l1 t`)
After §5, L1 = {y = 0} is a 4-secant whose points are P0 = (0,0,1) and (1,0,t), t ∈ F_p. S ∩ L1 contains P0,
Q1 = (1,0,0), R = (1,0,1) and exactly one more point (1,0,t) with t ∉ {0, 1}. Fixing t (unit x_(1,0,t), the
other (1,0,u), u ∉ {0,1,t}, negated) splits a (k, s) case into p − 2 subcases whose disjunction is the case.

Symmetry: diag(1,1,1/t) fixes P0, Q1, L0 = {x = 0}, L1, M1 = {z = 0}, L2 = {y = x} and sends (1,0,t) ↦ R and
R ↦ (1,0,1/t). So a solution of subcase t is mapped to a solution of subcase 1/t (the rest of the normal form is
untouched, and the image is still minimal, cap-4, with the same k and s). Hence it suffices to solve one t in each
pair {t, 1/t}: for p = 11, t ∈ {2, 3, 5, 7, 10}; for p = 13, t ∈ {2, 3, 4, 5, 6, 12}.
Checked: `test_cube.py` asserts that each normalised image of the known q = 7 and q = 11 sets satisfies exactly one
of the p − 2 subcases.

## 9. Split on S ∩ L2 (`--l2 a,b,c`)
L2 = {y = x} has the points P0 and (1,1,z), z ∈ F_p. (1,1,0) lies on M1 = {z = 0}, a tangent at Q1 ≠ (1,1,0), so it
is not in S. L2 is a 4-secant through P0, so S ∩ L2 = {P0} ∪ {(1,1,z) : z ∈ Z} for exactly one 3-subset
Z ⊆ {1, …, p − 1}. Fixing Z (three positive units, the other p − 4 points (1,1,z), z ≠ 0, negated) splits a case
into C(p − 1, 3) subcases (120 for p = 11, 220 for p = 13) whose disjunction is the case. It combines with §8
(fix t and Z). No further symmetry is used: after §8 no normalising freedom is left. The map diag(1,1,1/t) of §8 sends
(1,1,z) to (1,1,z/t), so it maps subcase (t, Z) to (1/t, Z/t): with t restricted to representatives, **all** C(p − 1, 3)
sets Z must be run for each representative t (p0batch.yml with l2=yes does so).
Checked: `test_cube.py` asserts that each normalised image of the known q = 7 and q = 11 sets satisfies exactly one
of the C(p − 1, 3) subcases.

## 10. Split on the 4-secants through P0 (`--p0 m1,…,m_{k−2}`)
The lines through P0 = (0,0,1) are L0 = {x = 0} and y = μx, μ ∈ F_p; L1 is μ = 0 and L2 is μ = 1. In a (k, s)
case exactly k of them are 4-secants (§6). L0 is a tangent and L1, L2 are 4-secants, so the other k − 2 are
y = μx for exactly one (k − 2)-subset M ⊆ {2, …, p − 1}. Fixing M (y_ℓ = 1 for ℓ: y = μx, μ ∈ M; y_ℓ = 0 for the
other μ ∈ {2, …, p − 1}) splits a case into C(p − 2, k − 2) subcases whose disjunction is the case. It combines with
§8 (fix t and M). No further symmetry is used. The t-reduction of §8 stays valid: diag(1,1,1/t) fixes every line
y = μx through P0, so it maps subcase (t, M) to (1/t, M); hence every representative t must be run with **all** M.
Checked: `test_cube.py` asserts that each normalised image of the known q = 7 and q = 11 sets satisfies exactly one
of the C(p − 2, k − 2) subcases.
Checked: `test_cube.py` (`test_combined`) samples all admissible normalisations of known cap-4 sets (q = 11 Klein set
with k = 4; q = 7 sets with k = 4, 5, 6 in `results/test_sets/`), maps t to its representative with diag(1,1,1/t),
asserts M is unchanged and Z ↦ Z/t, and checks that the image satisfies the CNF exactly as run
(`--drop pt,t4 --l1 rep --p0 M --l2 Z`).

## 11. q = 11: which (k, s) cases decide the minimum size
Blokhuis (Combinatorica 14 (1994) 111–114): a nontrivial blocking set of PG(2,p), p prime, has at least 3(p + 1)/2
points. A cap-4 set contains no line (a line has p + 1 > 4 points), so its minimal subset (§3) is nontrivial: for p = 11,
s ≥ 18. This excludes the counting case (k, s) = (5, 17), which `gen_cube.py 11 --list` keeps. A cap-4 set of size ≤ 20
therefore contains a minimal one of size 18, 19 or 20, and the cases of `gen_cube.py 11 --list` with 18 ≤ s ≤ 20 are
(5,18), (4,19), (5,19), (6,19), (4,20), (5,20), (6,20); there is no case with k < 2 there. For s ≤ 20 the per-point lower
bound s − 1 − 2p of §6 is ≤ 0, i.e. vacuous. If all seven are UNSAT, the minimum size is 21 (Klein's set).
(The classification of Blokhuis–Brouwer–Wilbrink 2003 likely excludes s = 18 as well; it is not used here, see
PRIOR_ART.md.)
