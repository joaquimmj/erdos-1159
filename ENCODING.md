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

## 12. Stronger normal form for the cube-and-conquer runs (`compute/w_cnc8/`, p = 13)
Setting of §§5–6: S a minimal cap-4 set in case (k, s), P0 ∈ S with f(P0) = k, L0 a tangent at P0. The lines through
P0 other than L0 are y = μx, μ ∈ F_p (the **pencil coordinate** μ). In the normal form, K := {μ : y = μx is a 4-secant},
|K| = k, 0, 1 ∈ K (L1, L2), M := K \ {0, 1} (the set fixed by `--p0`, §10).

**12.1 Normal-form data.** Call (L1, L2, Q1, R, M1) *admissible* if L1 ≠ L2 are 4-secants through P0, Q1 ≠ R are
points of S ∩ L1 \ {P0}, and M1 is a tangent at Q1. §5 shows: for every admissible choice there is g ∈ PGL(3,p) with
g(P0) = (0,0,1), g(L0) = {x = 0}, g(L1) = {y = 0}, g(Q1) = (1,0,0), g(M1) = {z = 0}, g(L2) = {y = x}, g(R) = (1,0,1),
and g(S) satisfies the units of §6. Every choice is available: Q1 has a tangent because S is minimal (§3), and steps 2, 3,
5, 6 of §5 accept any 4-secant L1, any Q1, any L2 ≠ L1, any R. The statements below say which choice is made.

**12.2 Lemma (action on the pencil).** An element h of PGL(3,p) fixing (0,0,1) and the line {x = 0} has a matrix
[[α,0,0],[β,δ,0],[ε,ζ,γ]] (αδγ ≠ 0): row 1 is (α,0,0) because {x = 0} is fixed, column 3 is (0,0,γ) because (0,0,1) is
fixed. It sends (1,μ,z) to (α, β + δμ, ε + ζμ + γz), so it maps the line y = μx to y = μ'x with
μ' = (β + δμ)/α: **h acts on pencil coordinates by an affine map of F_p.** The maps of steps 3, 4, 6 of §5
((x,y,z) ↦ (x,y,z+ax), (x,y,z) ↦ (x,y,z−ry), diag(1,1,c)) have β = 0, δ = α, so they fix **every** line through P0;
they also fix every point (1,0,z) of L1 except for the action z ↦ z + a (step 3) and z ↦ cz (step 6).

**12.3 Lemma R5 (canonical K; `canon_K`, `canon_X` in `gen2.py`).** For a k-subset K of F_p let
canon_K(K) = lexmin over ordered pairs a ≠ b in K of sorted((K − a)/(b − a)). Every case has a normal form whose K
satisfies canon_K(K) = K; equivalently M ∈ canon_X(p, k) = {M : canon_K({0,1} ∪ M) = {0,1} ∪ M}.
*Proof.* Fix any frame with P0 = (0,0,1), L0 = {x = 0} (step 1) and let K0 be the pencil coordinates of the k
4-secants through P0 in it. Choose L1, L2 with coordinates a, b ∈ K0. The composite of steps 2–6 fixes P0 and L0, so by
12.2 it acts on pencil coordinates by an affine map φ; it sends L1 to μ = 0 and L2 to μ = 1, and an affine map of F_p is
fixed by two values, so φ(μ) = (μ − a)/(b − a) and the final K is (K0 − a)/(b − a). Every ordered pair (a, b) is
available (12.1), so choose one that attains the minimum in canon_K(K0). For any affine φ,
(φ(x) − φ(a))/(φ(b) − φ(a)) = (x − a)/(b − a), so canon_K is constant on affine images: canon_K(K) = canon_K(K0) = K.
Since 0, 1 ∈ K, sorted K starts with (0, 1), so M = K \ {0,1} ∈ canon_X(p, k). ∎
Counts for p = 13 (`canon_X`): k = 6, …, 12 → 14, 14, 10, 7, 3, 1, 1 sets M.

**12.4 Lemma R4 (t up to the anharmonic group).** Every case has a normal form with t ∈ {3, 2, 4} (p = 13), and this
choice can be made after the choice of (L1, L2) in 12.3 without changing K.
*Proof.* After step 2 the points of S ∩ L1 \ {P0} are (1,0,q), (1,0,r), (1,0,w), q, r, w distinct. Choosing Q1 = (1,0,q),
R = (1,0,r): step 3 (a = −q) acts on L1 as z ↦ z − q, steps 4 and 5 fix every point of L1 = {y = 0} (step 4 has axis
L1, step 5 is diag(1,1/μ,1)), step 6 acts as z ↦ z/(r − q). So the fourth point is (1,0,t), t = (w − q)/(r − q). The six
orderings of {q, r, w} give the orbit {t, 1/t, 1 − t, 1/(1 − t), t/(t − 1), (t − 1)/t} of t under the anharmonic group.
For p = 13 the orbits on {2, …, 12} are {3,5,6,8,9,11}, {2,7,12}, {4,10} (`gen2.anh`, `reps_t(13)` = [3, 2, 4]); so
some ordering gives t ∈ {3, 2, 4}. Steps 3, 4, 6 fix every line through P0 (12.2) and step 5 is the one of 12.3, so K is
unchanged; M1 is then any tangent at Q1 (it exists, §3). ∎
This subsumes §8 (which uses only t ↔ 1/t).

**12.5 Lemma R9 (`--size2`, replaces the |S| = s counter).** Under the units of a (t, M) item,
|S| = s ⇔ #{(1, μ, z) ∈ S : μ ∉ K} = s − 1 − 3k.
*Proof.* The p + 1 lines through P0 partition the other points: L0 \ {P0} = {(0,1,z)} and (y = μx) \ {P0} = {(1,μ,z)}.
L0 is a tangent (units: no (0,1,z) in S). For μ ∈ K = {0,1} ∪ M the line y = μx has y = 1 (units on L1, L2 and the
`--p0` units), and y_ℓ ⇔ |ℓ ∩ S| = 4 (line counter of §6), so it has exactly 3 points (1,μ,z) in S. Hence
|S| = 1 + 3k + #{(1,μ,z) ∈ S : μ ∉ K}. ∎ (For s = 3k + 1, e.g. 8-25, the count is 0.) Only "S satisfies the clause" is
needed for soundness; the equivalence shows nothing is lost.

**12.6 Lemma R8 (`--elz`, used only with `--l2`; not used by `cnc_case.py`).** If Z = {z : (1,1,z) ∈ S} (§9), one may
also require: for every c ∉ Z with sorted(Z − c) <lex sorted(Z), the line z = cy (through Q1) is not a tangent, i.e.
the clause ∨_{x ∈ F_p} x_{(x,1,c)}.
*Proof.* The lines through Q1 = (1,0,0) are L1 and z = cy, c ∈ F_p, so the tangents at Q1 are among the z = cy. Choosing
M1 = {z = cy} instead of {z = 0} in step 4 composes the normalisation with e_c: (x,y,z) ↦ (x,y,z − cy), an elation with
axis L1 = {y = 0} and centre P0. e_c fixes P0, L0, every point of L1 (so Q1, R and t), every line through P0 (so K) and
the line {y = x}; it sends (1,1,z) to (1,1,z − c), so Z to Z − c. Choose the tangent z = cy giving the lexmin Z − c; then
no tangent gives a smaller one, which is the clause. (c ∈ Z needs no clause: z = cy then contains Q1 and (1,1,c).) ∎

**12.7 Split `--lx m:Zm` (not used by `cnc_case.py`).** For m ∈ M, y = mx is a 4-secant through P0, so
S ∩ {y = mx} = {P0} ∪ {(1,m,z) : z ∈ Zm} for exactly one 3-set Zm; (1,m,0) lies on M1 = {z = 0}, a tangent at
Q1 ≠ (1,m,0), so Zm ⊆ {1, …, p − 1}. The C(p − 1, 3) choices of Zm partition the item. No symmetry is used.

**12.8 Items.** By 12.3 + 12.4 every minimal cap-4 set of case (k, s) has a normal form in one of the items
(t, M) ∈ reps_t(13) × canon_X(13, k) (order: t = 3, 2, 4, then M in lexicographic order; 30 items for k = 8), and this
normal form satisfies the item CNF
F(t, M) = `gen2.py 13 k s --drop pt,t4 --l1 t --p0 M --size2`
(= `knuth.cnf_text(k, s, t, M, None, [])`, asserted clause-for-clause by `test_knuth.py`): §6 with `--drop pt,t4`
(dropping implied groups only enlarges the solution set), §8 units for the fourth point (1,0,t) of L1, §10 units for M,
the counter "exactly k 4-secants through P0", and 12.5 in place of |S| = s. `gen2.py` imports `gen_cube.py`, a byte copy
of `src/gen_cube.py` (`run.sh` aborts otherwise); its extra options `--out`, `--dc`, `--fmin`, `--min`, `--cls`,
`--l2min` are not used and not covered here.
Checked: `compute/w_cnc8/test_R45.py` (also in `compute/q13_8_25/`): on the four PG(2,7) sets of `results/test_sets/` and Klein's PG(2,11) set, for every P0 with
f(P0) = k and every tangent L0, all normal forms (all ordered (L1, L2), (Q1, R)) are computed by linear algebra; every
(P0, L0) admits one with t ∈ reps_t(p) and canon_K(K) = K, and each such image satisfies F(t, M) (unit propagation). For
p = 13 it checks exhaustively that canon_K(K) = (0,1,M) with M ∈ canon_X for every k-set K, k = 2, …, 12, that canon_K is
invariant under all affine maps (k = 8), and that every 3-subset of F_13 has an ordering with t ∈ {2,3,4}.

## 13. Cube-and-conquer for an item, and when a case counts as closed (`cnc_case.py`, `check_cnc.py`)
**13.1 Cubes.** A cube is a conjunction c of literals over the variables of F (march_cu may also use auxiliary
variables of the counters). Write ¬c for the clause of negated literals.
*Lemma.* Let F be a CNF and c_1, …, c_n cubes. If (a) F ∧ ¬c_1 ∧ … ∧ ¬c_n is UNSAT (`cover-F`), or (b) ¬c_1 ∧ … ∧ ¬c_n
alone is UNSAT (`cover-pure`; (b) implies (a)), and (c) each F ∧ c_j is UNSAT, then F is UNSAT.
*Proof.* A model of F satisfies some c_j by (a), hence is a model of F ∧ c_j, contradicting (c). ∎
Applied recursively: a node with literal list ℓ (CNF F ∧ ℓ) is closed if F ∧ ℓ is UNSAT, or if it was re-cubed into
d_1, …, d_m with a cover for F ∧ ℓ and every child ℓ ∧ d_j is closed. Note that a model of the item CNF built from a
real set S (the counter variables take the values forced by full equivalence) is a model of F, so the lemma applies
to it; nothing about the cubes themselves (their origin, determinism of march_cu, refuted leaves) is used.

**13.2 What `check_cnc.py k s <logs>` must verify for "CASE CLOSED".** All of:
1. *Item list.* Items are indexed by i over reps_t(13) × canon_X(13, k) in the order of 12.8, recomputed by the checker.
   For every i there is an `item` line (identical across all chunks and resume runs) with these t and M and with
   cnf = sha256 of F(t, M) regenerated by the checker; its cube list C_i is taken from that line.
2. *Cover of the item.* A `cover-pure` or `cover-F` line for i with `UNSATISFIABLE` and `[s VERIFIED]` whose cnf sha256
   equals the checker's own rebuild: for `cover-pure`, the header `p cnf nv |C_i|` and the clauses ¬c, c ∈ C_i; for
   `cover-F`, F(t, M) followed by the clauses ¬c.
3. *Nodes.* Top node i.j has ℓ = C_i[j]. A node is closed iff (a) a `cube` line for it has `UNSATISFIABLE`,
   `[s VERIFIED]`, lits = ℓ, and cnf = sha256 of F(t, M) + the unit clauses of ℓ (header recomputed), or (b) exactly one
   (distinct) `split` line for it has lits = ℓ, its sub-cube list D has a cover as in 2 (pure on D, or F(t, M) + units of
   ℓ + ¬D), and every child label.j with ℓ ∧ D[j] is closed. Any line whose lits differ from the recomputed ones is a
   LINK ERROR.
4. Every item closed; no `SATISFIABLE` line for the case; no error line (sha mismatch, LINK ERROR, inconsistent items).
Then 13.1 gives: every F(t, M) is UNSAT, and by 12.8 the case (k, s) has no minimal cap-4 set. Any `SAT` line comes
with a model file; it must be decoded (`src/extract_model.py`) and checked with `src/verify.py`.
What the check rests on: the drat-trim verdicts printed in the job logs (proofs are deleted after checking; only
their sha256 is logged), the integrity of those logs, and §§3–6, 8, 10, 12 above.

## 14. Case 6-27, t4 = 39: forced spectrum and point types (`compute/e627t39/`)
Hypothesis: S a minimal cap-4 set of PG(2,13), s = 27, max f = 6, t4 = 39. (The counting certificates in
`results/counting/` leave t4 ∈ {39, 40} for this case; t4 = 40 is not treated here.) v_i(P) = number of lines
through P meeting S in i points.
**14.1 Identities.** (E0) P ∈ S: Σ v_i = 14, Σ (i−1) v_i = s − 1 = 26; P ∉ S: Σ v_i = 14, Σ i v_i = 27.
(E1) Σ_{P∈S} v_i(P) = i t_i; Σ_{all P} v_i(P) = 14 t_i. (E2) Σ_P C(v_i(P), 2) = C(t_i, 2) (two i-secants meet in one
point). (E3) for a line l: Σ_{Q ∈ l} v_j(Q) = t_j + 13·[|l ∩ S| = j] (each j-secant ≠ l meets l once; l itself is counted
at its 14 points).
**14.2 Spectrum.** §1 with t4 = 39, s = 27, N = 183: t1 + t2 + t3 = 144, t1 + 2t2 + 3t3 = 222, 2t2 + 6t3 = 702 − 468;
so t2 + 2t3 = 78 and t3 = 39: **t = (105, 0, 39, 39)**, unique. Hence no line meets S in 2 points.
**14.3 Types.** P ∈ S: v2 = 0, 2v3 + 3v4 = 26, v4 ≤ 6 (k = 6): (v1,v2,v3,v4) ∈ {(1,0,13,0), (2,0,10,2), (3,0,7,4),
(4,0,4,6)} (v1 ≥ 1 holds automatically). P ∉ S: 2v3 + 3v4 = 13: u = (8,0,5,1) or w = (9,0,2,3).
**14.4 Counts.** a_j := #{P ∈ S : v4(P) = j}. a_0 + a_2 + a_4 + a_6 = 27; 2a_2 + 4a_4 + 6a_6 = 4·39 (E1); u + w = 156;
u + 3w + 156 = 14·39 (E1, all points); a_2 + 6a_4 + 15a_6 + 3w = C(39,2) = 741 (E2). So w = 117, u = 39,
3a_0 + 2a_2 + a_4 = 3 and 15a_0 + 14a_2 + 9a_4 = 15; the first has the solutions (1,0,0), (0,1,1), (0,0,3) for
(a_0, a_2, a_4), and only the first satisfies the second: **a_0 = 1, a_6 = 26**. So S = {P0} ∪ A, P0 of type
(1,0,13,0), the 26 points of A of type (4,0,4,6). P0 has one tangent L0; the other 13 lines through P0 are 3-secants.
**14.5 Points of L0.** (E3) on L0 (a tangent): Σ_{Q∈L0} v4(Q) = 39. P0 contributes 0, the other 13 points are outside
points with v4 ∈ {1, 3}: 13 + 2·#w = 39, so all 13 are of type w.
Checked: `tests/check_counts.py` (exact enumeration of the integer solutions; (E0)–(E3) asserted literally on Klein's
set, the PG(2,7) test sets and random sets).

## 15. Affine model and constraints C1–C5
PGL(3,13) is transitive on flags: P0 = (0,0,1), L0 = {x = 0}. Affine point (a,b) := (1,a,b), A ⊆ AG(2,13), |A| = 26.
Column a := the line y = ax (through P0, ≠ L0) minus P0 = {(a,b) : b ∈ F}. Line (m,c) := {z = my + cx} ∩ AG =
{(a, ma + c)}; it passes through the point (0,1,m) of L0 (slope m) and not through P0. Every line other than L0 is a
column or a line (m,c); through an affine point there is one column and one line of each slope.
- (C1) every column has exactly 2 points of A (a 3-secant through P0).
- (C2) |(m,c) ∩ A| ∈ {1,3,4}: (m,c) ∩ S = (m,c) ∩ A because its point at infinity is on the tangent L0, ≠ P0, not in S;
  and t2 = 0.
- (C3) for every m: 3 lines (m,c) of size 4, 2 of size 3, 8 of size 1. The lines through (0,1,m) are L0 (tangent) and the
  13 lines of slope m; (0,1,m) has type w (14.5).
- (C4) P ∈ A: among the 13 non-vertical lines through P, 6 have size 4, 3 size 3 (type (4,0,4,6) minus the column).
- (C5) affine P ∉ A: (#size 4, #size 3) = (1,4) (type u) or (3,1) (type w), again minus the column (a 3-secant).
Encoding (`gentomo.build` with `P13`): x_(a,b) for the 169 affine points; per column the counter of §6 with "exactly 2";
per line (m,c) a counter with ≤ 4, sizes 0 and 2 forbidden, and E(m,c,n) ⇔ |(m,c) ∩ A| = n for n ∈ {1,3,4};
"exactly 2 of the E(m,·,3), exactly 3 of the E(m,·,4)" per slope; for P ∈ A "exactly 3 / exactly 6" of the
E(m, b − ma, 3/4) over m; for P ∉ A a selector over the two profiles of (C5). Every auxiliary variable is defined from
the x's (full-equivalence counters, E, profile selectors), so A extends to a model.

## 16. Power-sum lemma
For a slope m let n_m(c) = |(m,c) ∩ A| and P_k(m) = Σ_c n_m(c) c^k ∈ F_13.
**Lemma.** If every column contains exactly 2 points of A, then for 1 ≤ k ≤ 11, m ↦ P_k(m) is a polynomial of degree
≤ k − 1; hence Δ^k P_k ≡ 0, i.e. Σ_{j=0}^{k} (−1)^{k−j} C(k,j) P_k(m + j) = 0 for every m.
*Proof.* Each point of A lies on exactly one line of slope m, with intercept c = b − ma, so
P_k(m) = Σ_{(a,b)∈A} (b − ma)^k = Σ_i C(k,i)(−m)^i Σ_A a^i b^{k−i}, a polynomial in m of degree ≤ k whose m^k coefficient
is (−1)^k Σ_A a^k = (−1)^k · 2 Σ_{a∈F_13} a^k by (C1), and Σ_{a∈F_q} a^k = 0 for 1 ≤ k ≤ q − 2. A difference operator
lowers the degree of a polynomial by at least one, so Δ^k kills degree ≤ k − 1. ∎
In particular P_1 is constant in m.
Encoding (`add_powers`, k = 1..11): for each (k, m) a chain of one-hot variables for the prefix sums Σ_{c'≤c} n_m(c') c'^k
(forward implications from the E's, at-most-one per position), then a chain for Σ_j (−1)^{k−j}C(k,j) P_k(m+j) whose
nonzero values are forbidden. Each chain position has exactly one value forced by its predecessor, so the new variables
are functions of the x's and the clauses hold for every A satisfying (C1)–(C2).
Checked: `tests/test_powers.py` (random 2- and 3-per-column sets for p = 5, 7, 11, 13 are models; random sets with
unequal columns, column constraint omitted, are rejected).

## 17. Symmetry and the 3,346 cubes (double lex)
**17.1 Group.** G = {(a,b) ↦ (αa + γ, μa + βb + δ) : α, β ≠ 0} = projectivities (x,y,z) ↦ (x, γx + αy, δx + μy + βz)
fixing P0 and L0. For g ∈ G, g(S) is again a minimal cap-4 set with s = 27, max f = 6, t4 = 39, with P0 its type-(1,0,13,0)
point and L0 its tangent there; so §§14–16 hold for g(S) in the same coordinates. g maps the line (m,c) to (m',c') with
m' = (μ + βm)/α, c' = βc + δ − m'γ.
**17.2 Configurations.** config(m) = (n_m(0), …, n_m(12)), an element of C = {vectors with eight 1s, two 3s, three 4s}
(|C| = 12,870) by (C3). H = {c ↦ βc + δ} acts on C (v ↦ v', v'(βc + δ) = v(c)); its orbits are listed with their lex-min
elements R[0] < … < R[84] (`orbits.py`: 85 orbits); ORB(v) = index of the orbit of v. TCL(v) = lex-min of the 13
translates of v (c ↦ c + g); KEY(v) = (ORB(v), TCL(v)), ordered lexicographically. By 17.1, g ∈ G sends config(m) to
config(m') with c ↦ βc + (δ − m'γ), an element of H; so the multiset of ORB values over the 13 slopes is G-invariant.
**17.3 Normalisation** (each step an element of G).
1. Let i = min_m ORB(config(m)), attained at m0. Shear (a,b) ↦ (a, b − m0 a): m' = m − m0, c' = c (configs move unchanged);
   slope m0 becomes slope 0.
2. (a,b) ↦ (a, βb + δ): m' = βm, c' = βc + δ. Choose (β, δ) with config(0) = R[i]. All slopes keep ORB ≥ i.
3. Let m1 ≠ 0 have minimal KEY among the slopes ≠ 0. (a,b) ↦ (m1 a, b): m' = m/m1, c' = c. Slope m1 becomes slope 1;
   slope 0 and all configs are unchanged (slopes permuted).
4. (a,b) ↦ (a + γ, b): m' = m, c' = c − mγ. Slope 0 is unchanged; slope 1 is translated, choose γ with
   config(1) = TCL(config(1)); every other slope is translated, so its KEY is unchanged.
After step 4: config(0) = R[i]; v1 := config(1) satisfies v1 = TCL(v1), ORB(v1) ≥ i, and by 16 (k = 1)
P_1(v1) = P_1(R[i]); every slope m ≥ 2 has config in Sel(i, v1) := {v ∈ C : ORB(v) ≥ i, KEY(v) ≥ KEY(v1)}
(KEY(v) ≥ KEY(v1) already implies ORB(v) ≥ ORB(v1) ≥ i).
**17.4 Exhaustiveness.** T1(i) := {TCL(v) : v ∈ C, ORB(v) ≥ i, P_1(v) = P_1(R[i])}, sorted by KEY (`mk39L.T1`). By 17.3,
v1 = TCL(v1) ∈ T1(i), say v1 = T1(i)[j]. **So the normalised A lies in cube (i, j)** for some 0 ≤ i ≤ 84,
0 ≤ j < |T1(i)|; Σ_i |T1(i)| = 3,346 (asserted in `cube39.py`; recomputed here). The cubes need not be disjoint.
**17.5 The CNF of cube (i, j)** (`cube39.py`; same clauses as `mk39L.py i j --pow 11 --sel`, only the comment line
differs): §15 (C1)–(C5); units E(0,c,R[i](c)) and E(1,c,v1(c)) for all c; §16 for k = 1, …, 11; for each slope m = 2..12
and each v ∈ Sel(i, v1) a selector s(m,v) ⇔ ∧_c E(m,c,v(c)), the clause ∨_{v∈Sel(i,v1)} s(m,v), and
s(m,v) ⇒ (P_k(m) = P_k(v)), k = 1..11. Not used: `forbid` (subsumed by the selector clause), `uline`, `units`, `rank`.
By 17.3, the normalised A satisfies all of these: the selector clause because config(m) ∈ Sel(i, v1), the implication
P_k(m) = P_k(v) because P_k(m) is computed from config(m) = v by the chain of 16.
**17.6 Conclusion.** S minimal cap-4, k = 6, s = 27, t4 = 39 ⇒ (14) S = {P0} ∪ A with the types above ⇒ (15) in
coordinates with P0 = (0,0,1), L0 = {x = 0}, A satisfies (C1)–(C5) ⇒ (16) the power-sum clauses ⇒ (17.3) some g ∈ G
gives g(A) in cube (i, j) ⇒ g(A) with its defined auxiliary variables is a model of the CNF of cube (i, j). Hence:
**if all 3,346 cube CNFs are UNSAT with drat-trim `s VERIFIED`, case 6-27 has no minimal cap-4 set with t4 = 39.**
A run counts only if every n = 0, …, 3345 has a `RESULT` line with `UNSAT` and `[s VERIFIED]` whose cnf_sha256 equals
the sha256 of the CNF rebuilt exactly as `cube39.py` writes it (comment line included).
Checked: `tests/test_gentomo.py` (15/15: generator + normalisation on the PG(2,7) sets and Klein's set, negative
control), `tests/test_lex2.py` (16/16: the double-lex normalisation of 17.3 on the PG(2,7) sets, the set is a model
with all forbids), `tests/test_sel.py` (12/12: selectors, with negative control), `tests/test_powers.py` (15/15).
These tests run at p = 7 and 11, where the columns are not uniform, so the combination "selectors + power chains +
P_1 filter of T1" is covered by the proofs of 16–17 only.

## 18. Review notes (2026-12-04)
§12–17 were reviewed by two independent readers, who re-derived the lemmas and tested them against real normal forms;
no soundness error was found. Points to keep in mind:
- §12.3 should be read as: for every minimal cap-4 set S of case (k, s) and every flag (P0, L0) with f(P0) = k, some
  normal form has t ∈ reps_t(p) and canonical K (this is what the proof shows).
- §13.2: `check_cnc.py` takes the variable count of a cover line from the log; the clause set and clause count are
  rebuilt exactly, which is what soundness needs. It only checks the cube lines its recursion visits.
- §17.4: the P_1 filter is well defined on translation classes because Σ_c n(c) = 26 ≡ 0 (mod 13), so a translation
  c ↦ c + g leaves P_1 unchanged (all 3,346 entries of T1 were checked to have P_1 = P_1(R[i])).
- §17.6: the acceptance rule (every cube 0..3345 present, UNSAT, `s VERIFIED`, and its cnf_sha256 equal to the sha256 of
  the CNF rebuilt exactly as `cube39.py` writes it, comment line included) needs a checker that rebuilds the 3,346 CNFs;
  `compute/e627t39/check627.py` implements it; its full run (Actions 47445502240) found all 3,346 hashes equal
  (`results/q13_627/`).
- `gen2.py --size2` would fail for k = p (empty pencil remainder); this cannot occur at p = 13 (k ≤ 12).
- DRAT proofs are deleted after drat-trim; closures rest on the drat-trim lines in the CI logs (sha256 recorded).

## 19. Case 9-28: the split (t, M) × Z × Zm and why it closes the case (`compute/q13_9_28_lx/`)
**19.1 Claim.** PG(2,13) has no minimal cap-4 blocking set in case (k, s) = (9, 28); since every cap-4 blocking set
contains a minimal one (§3) with the same cap, none in this case at all.

**19.2 Split.** Let S be a minimal cap-4 set of case (9, 28) and (P0, L0) a flag with f(P0) = 9.
1. *(t, M).* By 12.8 (lemmas 12.3 R5 and 12.4 R4) S has a normal form satisfying F(t, M) for some
   t ∈ reps_t(13) = {3, 2, 4} and M ∈ canon_X(13, 9) (7 sets; 21 items in all, `items.py`).
2. *Z (§9).* In that normal form S ∩ L2 = {P0} ∪ {(1,1,z) : z ∈ Z} for exactly one 3-set Z ⊆ {1, …, 12}. All 220 sets
   Z are run for every (t, M): R4 and R5 choose t and K without any condition on Z (§9 explains why diag(1,1,1/t) does
   not allow a reduction of Z either).
3. *R8 (12.6, `--elz`).* M1 is still free among the tangents at Q1 after the choices of 1 (12.4: "M1 is then any
   tangent at Q1"). The elations e_c of 12.6 fix P0, L0, every point of L1 (so Q1, R and t) and every line through P0
   (so K and L2), and send Z to Z − c. Choose the tangent giving the lexmin Z − c: the normal form keeps t and M and
   satisfies the R8 clauses of its Z. Steps 1–3 together: every S has a normal form satisfying the Z-item CNF
   `gen2.py 13 9 28 --drop pt,t4 --l1 t --p0 M --size2 --l2 Z --elz` (`--size2` = 12.5, an equivalence).
4. *Zm (12.7).* With m = min M, S ∩ {y = mx} \ {P0} = {(1,m,z) : z ∈ Zm} for exactly one 3-set Zm ⊆ {1, …, 12}: the
   220 leaves of a Z-item partition it. Leaf CNF = Z-item CNF + the 13 unit clauses of `units.py m Zm`, identical as a
   clause multiset to `gen2.py … --lx m:Zm` (`test_units.py`).
So 21 × 220 = 4,620 Z-items and 1,016,400 leaves; if every leaf CNF is UNSAT, case 9-28 is empty. Exhaustiveness of
steps 1–4 on real sets: `test_G.py` (`test_G.out`), as described in `compute/q13_9_28_lx/NOTE.md` §1.

**19.3 What was run and checked.** `item.sh` prints `ITEM <k-s-t-M-Z> UNSAT-VERIFIED leaves=220/220` only when all 220
leaves have CaDiCaL exit code 20 **and** drat-trim prints `s VERIFIED` on the leaf's CNF and proof; any other leaf
outcome makes the item `OPEN` (and a SAT leaf is decoded and checked with `src/verify.py`). Runs: Actions 47406114028
(chunks 0, 1) and 47441490578 (chunks 2–79), 80 chunks of 80, all logs collected on 2026-12-05.
Acceptance (`compute/q13_9_28_lx/check_base.py results/q13_928/items_done.txt`):
- the 4,620 items of `items.py all` each have exactly one `UNSAT-VERIFIED leaves=220/220` line, none is missing,
  no extra or conflicting line; every chunk summary reads `0 open, 0 SAT leaves, 0 not started`;
- every job log prints `gen_cube sha256 df71d9b2c88e2ca0 (expected df71d9b2c88e2ca0), gen2 810d49911b5e37f3`, the
  hashes of the files in the repository;
- the `base=` hash of every item equals sha256/16 of its Z-item CNF rebuilt locally with the flags of `item.sh`
  (result of the full rebuild in `results/q13_928/acceptance.txt`).
**19.4 What the closure rests on.** §§3–6, 9, 12 (reviewed, §18); `units.py` and the leaf assembly in `item.sh`
(`test_units.py`); the drat-trim verdicts in the CI job logs (proofs and per-leaf files are not kept: per-leaf lines
with CNF/proof sha256 were in the run artifacts, the job log keeps the digest `leafdigest=` of that file); the
integrity of the logs.

## 20. Case 8-26: one split for every t4 (`compute/c826_all/`)
**20.1 Claim.** PG(2,13) has no minimal cap-4 blocking set in case (k, s) = (8, 26), whatever t4; with §3, none at all.

**20.2 Why t4 can be dropped.** For P ∈ S the 14 lines through P partition S \ {P}: v1 + v2 + v3 + v4 = 14 and
v2 + 2v3 + 3v4 = s − 1. Take P0 with v4(P0) = k = 8 (§5 step 1): v2 + 2v3 = 1, so v3 = 0, v2 = 1, v1 = 5 and P0 has
type **(5,1,0,8)** with no use of t4, t3 or the types of the other points. The normal form (§5), the 10 lex-min
pencils (`pencilreps826.py 6 4 1 0`, 10 orbits of PGL(2,13) by Burnside and by union-find), Lemma R4 (12.4: t = l1 ∈
{2,3,4}) and the 220 sets Z (§9) use only that type and minimality (§3: step 4 takes M1 a tangent at Q1). So the 6,600
items (rep, t, Z), idx = ((rep − 1)·3 + pos(t))·220 + pos(Z), cover every minimal S of case 8-26 for every t4.

**20.3 Encoding.** `gen826all.py` = `compute/c826_t48/gen826.py` with `--t4` optional; without it no t4 or t3
cardinality constraint is added. For each item the CNF is a proper prefix of the c826_t48 CNF with `--t4 T --t3 144−3T`
for T = 48, 47, 43, 39, 36 (`test826all.py`): a relaxation of every t4 sub-case, so UNSAT here implies UNSAT for each.

**20.4 What was run and checked.** Actions run 47643074726 (24 chunks of 275 items): every item `s UNSATISFIABLE`
(kissat 4.0.4) and drat-trim `s VERIFIED`; `accept826all.py` ACCEPTED (6,600 distinct indices, each with the (rep, t,
Z) of the index map); `rehash826all.py` rebuilt all 6,600 CNFs from the repository, sha256/16 equal to the job logs.
**20.5 What the closure rests on.** §§3, 5, 9, 12.4; `compute/c826_t48/NOTE.md` §1–§3 (the split, reviewed by agents)
and `compute/c826_all/NOTE.md` §1 (the t4-free argument, reviewed by agents, programs, no human referee); the
drat-trim verdicts in the CI job logs (proofs are not kept); the integrity of the logs.
**20.6 Same type argument elsewhere.** It gives a unique P0 type whenever v2 + 2v3 = s − 1 − 3k ≤ 1: 9-29 gives (4,1,0,9),
7 pencils, 4,620 items; 10-32 gives (3,1,0,10), 3 pencils, 1,980 items. Cost probes only (`compute/probe_929_1032/`).
