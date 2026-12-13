# Wave 42 deepening — W42-szonyi-weiner-defect: Theorem C3, the range below it, the types, and H_p

Status: research memo, reviewed (review_deepen.md); NO-GO as a route: Theorem 27, the type equivalences and
S_A(q) + B-centre are characteristic-3 results (Theorem C3 conditional on SW Thm 4.3, Theorem 27 on SW Thm 4.2), and
the prime-side hypothesis H_p is killed at DATA level (witnesses at random level). Review edits E1–E6 applied.

Date 2026-12-13, branch dev. Inputs: memo.md and review.md of this directory; BARRIERS_INDEX (all rows); TRIED_LOG
entries W1-A05, W28-p1-mod3stab, W28-p6-cap4prime, W37-recombine, W39-mixed-order; Szőnyi–Weiner,
arXiv:1901.09649 (Thms 1.1, 1.2, 4.2, 4.3, 4.8, Example 4.6/4.7, Result 4.5). memo.md is not modified. This file
carries the corrected statements (Section 1) and the new work (Sections 2–5).

Labels: **SOLID** (proved here, or a cited theorem applied inside its stated hypotheses; "SOLID mod SW 4.x" =
uses that theorem of arXiv:1901.09649 as stated), **DATA** (computation, verified witness or solver status),
**HEURISTIC**.

Compute: about 37 CPU-minutes, one core, nice 19. Most of it went into full-plane SAT at q = 9, which gave no
answer; see 2.1.

## 0. Summary

1. **Review edits R1–R8 applied** (Section 1). Corrected Theorem C3 statement and type table. Collinear BBB allows
   u ∈ {1, 4}. Exception list: F = q+1 and F = 2q+1 only at q = 3, F = 2q only at q ∈ {9, 27}, F = 0 only at
   q ∈ {3, 9}. Per-set k = 0 counts (674 in total, 109 at q = 9). The s = 20 dual-unital set is "not a combination
   of ≤ 3 pencils". Citations for the prime side are added.
2. **New structural facts about the 8 types (SOLID, elementary).**
   - Adding or removing an A-centre turns one type into another. This gives tAAA ⟺ tAAB, tABB ⟺ tBBB and
     cAAA ⟺ cAAB ⟺ cABB ⟺ cBBB(x_m = 1).
   - In a triangle type all three sides carry the same number k ∈ {0, 3} of non-centre points of S.
   - Consequently **S_A(q) ∪ {its B-centre} is a (1..4)-set of size 2q+1 for every q = 3^h**, so the tAAA type is
     realised for every h. A direct proof for every h that S_A(q) is a (1..4)-set is in Section 3 (review E2).
   - The exact size list for h ≥ 4 is therefore {2q, 2q+1} ∪ (2q+2, 2q+3 iff the collinear chain exists)
     ∪ (2q+4 iff tBBB, the chain or cBBB4 exists) ∪ (2q+5 iff tBBB exists).
3. **q = 27 below Theorem C3 (SOLID mod SW Thm 4.2, which needs only q > 17).** Every (1..4)-set of PG(2,27) has
   |S| ∈ [53, 60]. This excludes 18 of the 26 moment-window sizes (44–52 and 61–69, including the "exceptional"
   49 and 64 that memo.md left open).
   - Ingredients: (a) Thm 4.2 covers the defect lines by ≤ 3 pencils once F ≤ 72. (b) A functional-equation lemma:
     in the triangle case the pencil values are constant because 3 ∤ q − 1. In the collinear case they are
     constant up to an F_3-linear functional φ, which is the characteristic-3 analogue of SW Example 4.7.
     (c) An F_3 rank test: the φ-vector is **not** in the code (rank 217 → 218). The review tested every nonzero
     F_3-functional (8 at q = 9, 26 at q = 27): none is in the code (E5).
   - Realised at q = 27: 54 (S_A) and 55 (S_A + B-centre). Open: 53, 56–60.
4. **q = 9 (DATA).**
   - All 9 type rows are realised (CP-SAT witnesses, loads verified; one example per type below). Size 21 is
     therefore **decided: it exists** (collinear AAB). Size 20 exists in two forms: dual unital (memo.md) and
     collinear ABB.
   - Sizes 16, 24 and 25 remain undecided: CaDiCaL with valid symmetry breaking gave UNKNOWN at 240 / 110 / 110 s.
     There is no DRAT certificate. Size 17 was not run.
5. **q = 27 types (DATA).** CP-SAT with the type imposed, 100 s per type: tBBB (s = 58), cAAB (s = 57) and
   cBBB4 (s = 58) all UNKNOWN. cBBB1 with the translation-invariance seen at q = 9, 25 s × 5 directions: UNKNOWN. So
   only the k = 0 triangle class is known at q = 27, and no construction for the other classes at h ≥ 4 was found
   (task 3 open beyond 2.).
6. **H_p is KILLED at DATA level (SOLID lower bound + DATA; relabelled in review E4).**
   - Distance of n1 mod p to κ + (combination of c lines) is ≥ δ_0 − c(p+1). On all 11 repo witnesses
     (p = 7..61, caps 4–6), δ_0 = 0.37–0.81·N, i.e. Θ(p²).
   - Matching H_p would need c ≥ δ_0/(p+1) ≈ 0.7p lines (49.7 at p = 61; random sets of the same size: 50.8).
   - The witnesses sit at the random level: δ_0/N 0.37–0.81 (0.65–0.81 excluding the 3-valued p = 11 set) against
     random 0.60–0.85; below random at p = 11, 13 and 23–41 (also just below the random range at p = 47, 61). The random controls are unconstrained subsets of the
     same size, not (1..C)-sets, so the comparison is heuristic. In characteristic 3 the integer version is exactly 0
     off the 3 sides (S_A(9), S_A(27)).
   - This refutes H_p at every tested p (p ≤ 61, any ε(p) ≤ 0.6p, c ≤ 3), not asymptotically: H_p is a statement
     about (1..C)-sets and would hold vacuously if such sets stop existing for large p, which is the NO question.

**ROUTE TO PROOF: no** — the q = 27 size exclusion and the type equivalences are characteristic-3 facts. The only
prime-side hypothesis suggested by Theorem C3 (H_p: n1 nearly a few-line combination mod p) fails on every known
witness by a factor Θ(p), at the level of random sets (a DATA-level kill).

## 1. Corrected statements (review edits R1–R8)

**Theorem C3 (SOLID mod SW Thm 4.3; hypotheses q = 3^h, h ≥ 4, verified against the arXiv text by the review).**
Let S be a (1..4)-set of PG(2,q), |S| = 2q + u, F = t2 + t3 = (6q + 5u − 4 − u²)/2.

(a) 0 ≤ u ≤ 5.

(b) v = ((1 − x_L) mod 3)_L = Σ_{j=1}^3 λ_j P_j* with λ_j ∈ {1, 2}. Equivalently, S + Σ λ_j P_j is a 1 mod 3 multiset.

(c) The type table, with R1 applied. There are 8 configuration types. Each fixes u except collinear BBB, where
u = x_m ∈ {1, 4}; that row is split below, giving 9 rows. k is the number of non-centre points of S on each side
(Lemma 3.2).

| type | centres | sides / line m | k | u |
|---|---|---|---|---|
| tAAA | triangle, all in S | sides load 2 | 0 | 1 |
| tAAB | triangle (S_A) | AA side 2, AB sides 1 | 0 | 0 |
| tABB | triangle | AB sides 4, BB side 3 | 3 | 5 |
| tBBB | triangle | sides 3 | 3 | 4 |
| cAAA | collinear on m | x_m = 4 | – | 4 |
| cAAB | collinear | x_m = 3 | – | 3 |
| cABB | collinear | x_m = 2 | – | 2 |
| cBBB1 | collinear | x_m = 1 | – | 1 |
| cBBB4 | collinear | x_m = 4 | – | 4 |

(d) A point off the sides (resp. off m) lies on exactly 3 defect lines and has e_X = #A + 2#B. Off the sides
e_X ≥ 3 > r, so every k = 0 point lies on a side automatically (R3).

**Proof of (a), corrected (R2).**
- F = 3q + (5u − 4 − u²)/2 must equal a support size of ≤ 3 lines with c = ⌈F/(q+1)⌉:
  - F ∈ {3q+1, 3q, 3q−2} ⟺ u ∈ {2,3}, {1,4}, {0,5}.
  - F = q + 1 needs 16q + 1 to be a square. With m² − 1 = 16·3^h, write {m−1, m+1} = {2a, 2b} with ab = 4·3^h,
    gcd(a, b) = 1 and |a − b| = 1. Only (a, b) = (3, 4) works, so q = 3.
  - F = 2q + 1 needs 8q + 1 to be a square. Then ab = 2·3^h with b = a + 1, so q = 3.
  - F = 2q needs 8q + 9 to be a square: (m−3)(m+3) = 8·3^h, a(a+3) = 2·3^h, so a ∈ {3, 6} and q ∈ {9, 27}.
    The sizes are s = 16, 25 at q = 9 and s = 49, 64 at q = 27.
  - F = 0 needs 24q + 9 to be a square, i.e. 8·3^{h−1} + 1 a square, so q ∈ {3, 9}. The sizes are 13 and 28 at
    q = 9 (Baer subplane, unital).
- Every other F lies strictly between two support values for its c. ∎ (The rest of the proof is unchanged from
  memo.md §3 and was re-derived row by row in review.md.)

**Data corrections (R3, R4, R7).**
- The annealed q = 9 sets in memo.md number 10 with |S| ∈ {18, 19, 22, 23} (3 + 2 + 2 + 3), and 12 in total
  including the two s = 20 sets. Sets of equal size have identical line-type vectors and are very probably
  projectively equivalent, so the honest count is **one example per type**. S_A(27, Q=9) has the same t-vector
  as S_A(27); its equivalence was not tested.
- k = 0 points per set:
  - S_A(9): 16.
  - Annealed s = 18: 3 × 16. Annealed s = 23: 3 × 15. The s = 19 and s = 22 sets have none.
  - S_A(27): 52. S_A(27, Q=9): 52. S_A(81, Q=3): 160. S_A(81, Q=27): 160.
  - Total 674; at q = 9, 109. All lie on sides, as (d) forces.
- s = 20 dual-unital set: "v is not a combination of ≤ 3 pencils (max d_X = 4 < q − 1)". v is in the ternary span
  of the pencils by Lemma 3.1 (rank-confirmed in review.md). defect.pencil_combination searches only
  high-d candidates.
- **One example per type, q = 9** (coordinates in the pg.py encoding of GF(9); all loads verified in
  `deepen_types.py`; full point lists in `data/deepen_types.jsonl`):
  - tAAB s = 18 and tAAA s = 19: the S_A-like set T = {(1,1),(1,2),(2,4),(2,8),(3,1),(3,2),(4,5),(4,7),(5,3),
    (5,6),(6,4),(6,8),(7,5),(7,7),(8,3),(8,6)} plus (0,1,0), (1,0,0), plus (0,0,1) for tAAA.
  - tBBB s = 22 (|T| = 13, three points on each side) and tABB s = 23 (the same set plus (1,0,0)).
  - cBBB1 s = 19, cABB s = 20, cAAB s = 21, cAAA s = 22: one 18-point affine set T plus (2,1,0), then adding the
    centres (1,0,0), (0,1,0), (1,1,0) one at a time.
  - cBBB4 s = 22: a different T with four points of m.

**Prior work (R5, R6).**
- Prime-side vacuity of SW/Blokhuis on cap-4 objects: W1-A05 Prop V and W28-p1 Props 1–2. Ball t-fold on dual
  objects: W28-p6 / W39-mixed-order. memo.md Prop 2 and the δ data are a refinement (defect weighting, k = 0
  branch), i.e. a partial repeat.
- Prop 4's mechanism (A invertible mod 3 iff 3 ∤ q(q+1); 𝟙ᵀA obstruction when 3 | q+1) is W28-p1 Prop 1 /
  W1-A05 Lemma 0. Only the Hamming-distance corollary is new to the repo.
- Prop 2 wording: Ball's and Blokhuis' theorems are for point sets. Even granting a multiset version, the size
  hypothesis fails.

**Hygiene (R8).** data/sat_sizes.txt and data/sat_sizes.out are byte-identical copies of the same log (the .out
file is stdout). Both are kept because memo.md refers to them. The review status is: reviewed, see review.md; this
deepening, see deepen.md.

## 2. q = 9 (DATA)

### 2.1 Full-plane SAT, sizes 16, 17, 24, 25

Encoding (`scripts/deepen_sat9.py`): 91 point variables; per line ≥ 1 and ≤ 4 (sequential counter); |S| = s
(totaliser); CaDiCaL 3.1.0 with DRAT output, drat-trim on UNSAT.

Symmetry breaking (SOLID).
- No (1..3)-set exists in a plane of order q ≥ 5: s² − (3q+4)s + 3(q²+q+1) ≤ 0 has discriminant −3q² + 12q + 4 < 0.
  Hence t4 ≥ 1.
- The moments give t4 = (s(s−1)/2 − 10s + 91 − t3)/3 with t3 ≤ F. This yields t4 ≥ 11, 12, 21, 35, 41 for
  s = 16, 17, 21, 24, 25. So 4t4 > s, and some P ∈ S lies on two 4-secants L1, L2.
- The stabiliser of (P, L1, L2) in PGL(3,q) is {(x,y,z) ↦ (ax, by, cx + dy + z)}. It acts independently and
  2-transitively on L1 − {P} and on L2 − {P}.
- Normal form: P = (0,0,1), L1: y = 0 and L2: x = 0, each with exactly 4 points, and (1,0,1), (1,0,0), (0,1,1),
  (0,1,0) ∈ S.

Result:
- s = 16: UNKNOWN at 240 s. s = 25: UNKNOWN at 110 s. s = 24: UNKNOWN at 110 s.
- An earlier weaker encoding (frame on a 4-secant plus origin) ran about 9 CPU-min on s = 16 without an answer.
- s = 17 was not run for budget reasons.
- **No DRAT certificate was obtained; sizes 16, 17, 24, 25 stay undecided.** (memo.md's CP-SAT 90 s runs were
  UNKNOWN too.)

### 2.2 Size 21 is realised

CP-SAT with the type imposed (`scripts/deepen_types.py`, ≤ 2.3 s per type) finds every one of the 9 rows of the
table at q = 9. This includes cAAB with s = 21, so **21 is a (1..4)-set size of PG(2,9)**. memo.md's "no set found
for s = 21" was an annealing failure.

Known q = 9 spectrum: {13, 18, 19, 20, 21, 22, 23, 28} realised; {16, 17, 24, 25} undecided. The q = 9 values
14, 15, 26 and 27 were not examined here.

## 3. The types: equivalences and constructions (task 3)

**Lemma 3.1 (SOLID, adding/removing a centre).** Let S be of some type and P a B-centre. Adding P raises every line
through P by one: its non-side lines go 2 → 3 (as for an A-centre), and its sides (or m) gain one point. The result
is again a (1..4)-set of a type in the table exactly when the new side loads match the table. That holds for
- tAAB → tAAA (sides 1 → 2);
- tBBB → tABB (BB sides 3 → 4);
- cBBB1 → cABB → cAAB → cAAA (x_m 1 → 2 → 3 → 4).

It fails for a B-centre of tABB, whose AB side would go 4 → 5. So the move is allowed exactly in the cases listed
above (duplicate list removed, review E3).

The converse (removing an A-centre) inverts each move. Hence tAAA ⟺ tAAB, tABB ⟺ tBBB and the collinear chain
cBBB1 ⟺ cABB ⟺ cAAB ⟺ cAAA (existence of one ⟺ existence of all).

**Lemma 3.2 (SOLID, triangle k).** Put the centres at X = (1,0,0), Y = (0,1,0), Z = (0,0,1), and let
T = S ∩ {(x,y,1) : xy ≠ 0}, σ_YZ = {c : (0,c,1) ∈ S, c ≠ 0}, and similarly σ_XZ, σ_XY.
- The row y = c (through X only) has load ε_X + [c ∈ σ_YZ] + |T ∩ row| = 2 + ε_X. So |T ∩ row c| = 2 − [c ∈ σ_YZ],
  and likewise for columns and for the lines y = mx.
- Hence |T| = 2(q−1) − |σ_YZ| = 2(q−1) − |σ_XZ| = 2(q−1) − |σ_XY|, so all three sides carry k = |σ| non-centre
  points.
- The side loads ε_i + ε_j + k ∈ {2 (AA), 1 or 4 (AB), 3 (BB)} force k = 0 for tAAA/tAAB and k = 3 for
  tABB/tBBB.

In the collinear types, T = S − m is an affine set of exactly 2q points. Every line in the three centre directions
contains exactly 2 points of T. Every other line contains 1 or 4 points of T (direction ∉ S) or 0 or 3 points
(direction ∈ S). The number of directions in S is |σ| = x_m − #A ∈ {1, 4}, consistent with the mod-3 coefficient
identity |σ| ≡ 1 (mod 3) obtained from the power sums Σ_t (y_t − d x_t)^{q−1}.

**Constructions for q = 3^h, every h (SOLID).** S_A(q) = Γ(x³) ∪ Γ(νx³) ∪ {(0,1,0)}, ν a non-square, is tAAB
(memo.md; verified for q = 9, 27, 81).

*Proof that S_A(q) is a (1..4)-set for every h (added in review E2).* The map x ↦ x³ − mx is F_3-linear, with
kernel {0} ∪ {x : x² = m}, of size 3 iff m is a nonzero square and size 1 otherwise. A line y = mx + b with m ≠ 0
meets Γ(x³) in the solutions of x³ − mx = b and Γ(νx³) in those of x³ − (m/ν)x = b/ν. Exactly one of m, m/ν is a
square, so one graph is met in exactly 1 point and the other in 0 or 3 points: the load is 1 or 4, or 3 when b = 0
(the origin lies on both graphs). Horizontal lines y = b meet each graph once (Frobenius is bijective): load 2, or 1
for b = 0. Vertical lines x = a carry (a, a³), (a, νa³) and (0,1,0): load 3, or 2 for a = 0. The line z = 0 carries
only (0,1,0): load 1. So all loads lie in [1, 4]. (Review counts: q = 9, 27, 81 give 19, 55, 163 points for
S_A ∪ {(1,0,0)}, max load 4.)

By Lemma 3.1, S_A(q) ∪ {(1,0,0)} is tAAA, a (1..4)-set of size 2q + 1. Explicitly: adding (1,0,0) raises the
horizontal lines y = c ≠ 0 from 2 to 3, the line y = 0 from 1 to 2 and z = 0 from 1 to 2. All other loads are
unchanged.

**Remaining types (DATA, open).**

| class | q = 9 | q = 27 (CP-SAT, type imposed) |
|---|---|---|
| tABB / tBBB | exists (22, 23) | tBBB s = 58: UNKNOWN, 100 s |
| chain cBBB1 … cAAA | exists (19–22) | cAAB s = 57: UNKNOWN, 100 s; cBBB1 + order-3 translation invariance, 5 directions × 25 s: UNKNOWN (calibration at q = 9: invariance direction a = 2 OPTIMAL, a = 3 INFEASIBLE; review E6) |
| cBBB4 | exists (22) | s = 58: UNKNOWN, 100 s |

The q = 9 chain witnesses are invariant under translation by an order-3 subgroup in the direction of the
σ-point, and that direction is harmonic to the three centre directions ({0, ∞, 1, −1}) (DATA). This suggested
the invariance hypothesis, which did not produce a q = 27 witness within the budget. **No algebraic construction
of tBBB, of the chain or of cBBB4 for h ≥ 3 was found.** The exact size list for h ≥ 4 is therefore known only
conditionally:

  spectrum = {2q, 2q+1} ∪ {2q+2, 2q+3 : chain exists} ∪ {2q+4 : chain, tBBB or cBBB4 exists} ∪ {2q+5 : tBBB exists}.

In particular, 2q+2 is a size ⟺ 2q+3 is a size (SOLID mod SW 4.3).

## 4. q = 27: sizes outside [53, 60] are impossible (SOLID mod SW Thm 4.2)

**Theorem 27.** Every (1..4)-set of PG(2,27) has 53 ≤ |S| ≤ 60.

*Proof.*
- **Step 1 (window and threshold).** The moment window is u ∈ [−10, 15] (F ≥ 0). By Lemma 3.1 of memo.md, v is a
  codeword of the ternary pencil code (C_1 of the dual plane) of weight F = (158 + 5u − u²)/2. SW Thm 4.2
  (hypothesis 17 < q only) covers the support of any codeword of weight < (√q/2)(q+1) = 72.75 by ⌈w/(q+1)⌉ lines.
  F ≤ 72 ⟺ u ≤ −2 or u ≥ 7. In that range all defect lines pass through c ≤ 3 points (centres).
- **Step 2 (point sums).** For every point X, Σ_{L∋X} v_L ≡ (q+1) − s − q[X ∈ S] ≡ 1 − s =: κ (mod 3).
- **Step 3, case 1: the centres can be completed to a triangle** (c ≤ 2, or c = 3 non-collinear). Put the centres
  at (1,0,0), (0,1,0), (0,0,1). Let α(b), β(a), γ(m) be the values of v on y = b, x = a and y = mx
  (a, b, m ≠ 0). A point (x, y, 1) with xy ≠ 0 lies on no side, and its only possible defect lines are these three.
  So α(y) + β(x) + γ(y/x) = κ for all x, y ∈ F*.
  - Taking x = 1 eliminates γ. This gives α(xz) − α(z) = β(1) − β(x) =: g(x) for all x, z. So g: F* → Z/3 is a
    homomorphism.
  - Since 3 ∤ q − 1 = 26, g = 0, and α, β, γ are constant.
  - Then v − Σ λ_j P_j* is a codeword supported on the ≤ 3 sides, of weight ≤ 3 < q + 1 (Assmus–Key), hence 0.
  - So v is an exact combination of ≤ 3 pencils, and F ∈ {0, q+1, 2q, 2q+1, 3q−2, 3q}. In the range u ≤ −2 or
    u ≥ 7 only F = 2q (u ∈ {−5, 10}) is possible (Section 1, (a)).
  - F = 2q means v = P1* − P2*. On the lines through P1 other than P1P2, x = 3; on those through P2 other than
    P1P2, x = 2; the line m = P1P2 has v = 0, so x_m ∈ {1, 4}. (Corrected in review E1.) Since
    Σ_{L∋P}|L∩S| = s + q·[P ∈ S], counting S over the pencil of P1 gives s = 3q + x_m − qε_1, and over the pencil
    of P2 gives 2q + x_m = s + qε_2. Together these force ε_1 = 1, ε_2 = 0 and s = 2q + x_m ∈ {55, 58}, never 49
    or 64. Contradiction.
- **Step 3, case 2: three collinear centres** (1,0,0), (0,1,0), (1,1,0) on m: z = 0. Here
  α(y) + β(x) + γ(y − x) = κ for all x, y ∈ F_q. This forces α = φ + a0, β = −φ + b0, γ = −φ + c0 with
  φ: F_q → F_3 additive (put x = 0, then x = y).
  - If φ = 0, v is an exact pencil combination, as in case 1. A leftover on the single coordinate m has weight 1,
    so it is 0. The supports are 3q, 3q + 1 or fewer lines, giving u ∈ {1, 2, 3, 4} or the case-1 values, all
    excluded in the range.
  - If φ ≠ 0, then v + (constant combination of the three pencils) is a homothety image of the vector v_φ
    (v_φ = φ(b) on y = b, −φ(a) on x = a, −φ(c) on y − x = c), possibly plus μ·e_m. Every nonzero F_3-functional
    is φ(t·) for some t ∈ F_q*, and homotheties fix the centres and preserve the code.
  - v_φ + μ e_m has point sums 0 off m and μ on m. Codewords have constant point sums, so μ = 0.
  - v_φ itself is **not** in the code: `scripts/deepen_phi27.py` gives F_3-rank 217 for the incidence matrix and
    218 after appending v_φ. (The same holds at q = 9: 37 → 38.) The review tested **every** nonzero
    F_3-functional with its own code, all 8 at q = 9 and all 26 at q = 27: each v_φ has weight 2q and point sums
    ≡ 0, and each raises the rank by 1 (review E5). This removes any dependence on the homothety-orbit step.
  - So φ ≠ 0 is impossible.
- Hence u ∈ [−1, 6], i.e. 53 ≤ s ≤ 60. ∎

Remarks.
- (SOLID) v_φ is the characteristic-3 analogue of SW Example 4.7, the concurrent-lines codeword that exists at
  primes. At q = 3^h it has constant point sums but lies outside C_1. That is why case 2 closes. At primes the
  analogous example is in the code, and Thm 4.8 lists it as an exception.
- (DATA) Realised at q = 27: 54 (S_A, also Q = 9) and 55 (S_A + B-centre, by Lemma 3.1). Undecided: 53, 56, 57, 58,
  59, 60.
- By Theorem C3's argument, 53 and 60 (F = 76) would have to be non-pencil codewords of weight 76. Thm 4.3 is not
  available at q = 27, and 76 > 72.75 puts them outside Thm 4.2.
- This corrects memo.md's q = 27 list {49, 54–59, 64}. That list was a weight heuristic valid only under Thm 4.3.
  The rigorous list is ⊆ {53, …, 60}.
- Novelty: not found in the repo or the literature read.

## 5. The prime-side hypothesis H_p (KILLED at DATA level)

**H_p (precise).** There are absolute constants c, and a function ε(p) → 0, such that for every (1..C)-set S of
PG(2,p) there exist lines ℓ_1..ℓ_c, μ_j ∈ F_p and κ ∈ F_p with

  #{X : n1(X) ≢ κ + Σ_j μ_j 1_{ℓ_j}(X) (mod p)} ≤ ε(p)·p,

where n1(X) is the number of tangent lines through X. This is the prime transcription of Theorem C3(d) via
memo.md Prop 1, e_X = 4(q+1) − s − q[X ∈ S] − 3n1(X). In characteristic 3, n1 is exactly constant off the three
sides, separately on S and off S (S_A(9): 3 and 6; S_A(27): 9 and 18).

**Lower bound (SOLID).** Points off the c lines must have n1 ≡ κ. So the distance is ≥ δ_0 − c(p+1), with
δ_0 = N − max_κ #{X : n1(X) ≡ κ}. The integer version (with a free β·1_S term) has the analogous bound
δ_0^Z − c(p+1).

**Data** (`scripts/deepen_hp.py` → `data/deepen_hp.json`; random = 5 uniform subsets of the same size,
unconstrained, i.e. not (1..C)-sets):

| p | set (cap) | s | δ_0 / N | random δ_0 / N | (δ_0 − 3(p+1)) / p | random | lines needed δ_0/(p+1) |
|---|---|---|---|---|---|---|---|
| 7 | q7_cap4 (4) | 16 | 0.649 | 0.60–0.68 | 1.86 | 1.4–2.1 | 4.6 |
| 11 | q11_cap4 (4) | 21 | 0.368 | 0.68–0.76 | 1.18 | 5.0–5.9 | 4.1 |
| 13 | q13_cap5 (5) | 29 | 0.667 | 0.73–0.78 | 6.15 | 7.1–7.8 | 8.7 |
| 17 | q17_cap5 | 44 | 0.746 | 0.74–0.77 | 10.3 | 10.2–10.7 | 12.7 |
| 19 | q19_cap5 | 50 | 0.756 | 0.72–0.78 | 12.0 | 11.3–12.5 | 14.4 |
| 23 | PG2_23 cap5 | 56 | 0.696 | 0.77–0.80 | 13.6 | 15.4–16.0 | 16.0 |
| 29 | PG2_29 cap5 | 78 | 0.687 | 0.79–0.81 | 17.5 | 20.6–21.3 | 19.9 |
| 37 | PG2_37 cap5 | 77 | 0.701 | 0.84–0.85 | 23.6 | 28.8–29.2 | 26.0 |
| 41 | p41_K5 | 99 | 0.782 | 0.84–0.85 | 29.8 | 32.0–32.6 | 32.1 |
| 47 | PG2_47 cap6 | 129 | 0.782 | 0.83–0.85 | 34.5 | 36.9–37.5 | 36.7 |
| 61 | PG2_61 cap6 | 195 | 0.814 | 0.82–0.84 | 47.5 | 48.1–48.9 | 49.7 |

- (DATA; relabelled from SOLID in review E4) H_p fails on every known witness. The distance to any 3-line
  combination is ≥ 1.18p at p = 11 and ≥ 47p at p = 61, and it grows like 0.75·p². Matching H_p would need ≈ 0.8p
  lines, not O(1). This refutes H_p at every tested p, not asymptotically: H_p would hold vacuously if (1..C)-sets
  stop existing for large p.
- (DATA) The witnesses sit at the random level. δ_0/N is 0.37–0.81 (0.65–0.81 excluding p = 11) against random
  0.60–0.85. The 3-valued p = 11 set, with its affine identity (memo.md §2), is the clearest outlier. The random
  controls are unconstrained subsets, so the comparison is heuristic.
- (HEURISTIC) n1 is concentrated below random at p = 11, 13 and 23–41 (about 0.70 vs 0.80 at p = 23–41; just
  below the random range also at p = 47, 61). It is
  consistent with bounded loads lowering the variance of n1, not with any line structure.
- This is the outcome memo.md Prop 4 predicts (distance ≳ q/2 lines for the mod-3 defect vector). **KILL (DATA
  level).**

## 6. Files

- `scripts/deepen_sat9.py` (q = 9 full-plane CNF + CaDiCaL + drat-trim; solver paths via the CADICAL and DRATTRIM
  environment variables, per-run timeout via TL) → `data/deepen_sat9.txt`.
- `scripts/deepen_types.py` (CP-SAT with a C3 type imposed) and `scripts/deepen_types_inv.py` (chain type with
  translation invariance) → `data/deepen_types.jsonl` (status lines plus witnesses).
- `scripts/deepen_phi27.py` (F_3 rank test of the φ-vector; output recorded in `data/deepen_sat9.txt`).
- `scripts/deepen_hp.py` → `data/deepen_hp.json`.

Run from `scripts/` with `nice -n 19 python3 <script> …`.

## 7. Untried variants

- q = 9 sizes 16, 17, 24, 25: use the hull structure. When s ≡ 1 (mod 3), v is in C ∩ C^⊥ (point sums 0). No point
  then lies on exactly one defect line, and in that case v has weight 18 or 22. Enumerating the weight-18/22 words
  of the 36-dimensional hull of PG(2,9) would give a certifiable case split. Alternatively, run CaDiCaL for 20+
  minutes per size.
- q = 27 sizes 53, 56–60 and the three open type classes. Try longer CP-SAT, or more symmetry: Frobenius, or an
  order-3 subgroup of the torus for tBBB.
- An algebraic model for the q = 9 chain witness: 6 cosets of an F_3-line in the harmonic fourth direction.
- The φ-vector test explains why char-3 case 2 closes. A prime analogue would need SW Example 4.7, which does lie
  in the code at primes: no route.

## TRIED_LOG entry draft

### W42-szonyi-weiner-defect (deepening) — Theorem C3 corrected; type equivalences; q = 27 size theorem; q = 9 sizes; H_p killed
- **Wave / dir:** wave 42 deepening, `2026-12-13_wave42_szonyi_weiner_defect/` (deepen.md; scripts/deepen_sat9.py,
  deepen_types.py, deepen_types_inv.py, deepen_phi27.py, deepen_hp.py; data/deepen_*.)
- **Direction:** NO (prime-side hypothesis tested) + characteristic-3 structure
- **Method & exact parameters:**
  - Review edits R1–R8 applied.
  - Add/remove-centre lemma and the triangle side count k ∈ {0, 3}.
  - SW Thm 4.2 (q > 17) at q = 27, plus a functional equation on the centre pencils (3 ∤ q−1 for triangles; an
    F_3-functional φ for collinear centres), plus an F_3 rank test of the φ-vector (217 → 218).
  - CP-SAT with the 9 type rows imposed at q = 9 (≤ 2.3 s each) and q = 27 (100 s, 3 classes; plus 5 × 25 s with
    translation invariance).
  - CaDiCaL/DRAT on q = 9, s = 16, 24, 25, with symmetry breaking via a point on two 4-secants (240 / 110 / 110 s).
  - H_p measured on 11 witnesses p = 7..61 plus 55 random controls.
  - About 37 CPU-min.
- **Outcome:**
  - SOLID: tAAA ⟺ tAAB, tABB ⟺ tBBB, cAAA ⟺ cAAB ⟺ cABB ⟺ cBBB1. S_A(q) ∪ {B-centre} is a (1..4)-set of size
    2q+1 for every q = 3^h (general-h proof added in review). For h ≥ 4 the spectrum is {2q, 2q+1} ∪ conditional terms; 2q+2 is a size ⟺ 2q+3 is.
  - SOLID mod SW 4.2: every (1..4)-set of PG(2,27) has 53 ≤ |S| ≤ 60 (18 window sizes excluded, including 49 and
    64; the F = 2q case uses s = 2q + x_m ∈ {55, 58}, corrected in review). 54 and 55 are realised. v_φ ∉ C_1 for
    all nonzero φ (8 at q = 9, 26 at q = 27; review).
  - DATA: all 9 type rows realised at q = 9; s = 21 exists at q = 9 (collinear AAB). s = 16, 24, 25 UNKNOWN (no
    certificate); s = 17 not run. At q = 27 the classes tBBB, chain and cBBB4 are UNKNOWN.
  - DATA (with a SOLID lower bound): H_p false on every known witness (distance ≥ δ_0 − 3(p+1) = 1.2p … 47p;
    δ_0/N 0.37–0.81, 0.65–0.81 excluding p = 11, vs random unconstrained subsets 0.60–0.85). KILL at DATA level:
    refutes H_p at every tested p, not asymptotically.
  - Novelty: the type equivalences, Theorem 27 and the H_p measurement were not found in the repo or the
    literature read.
  - ROUTE TO PROOF: no.
- **Why it stopped:** everything solid here is characteristic-3 (it uses 3 | q, 3 ∤ q−1, and v_φ ∉ C_1). The prime
  transcription H_p fails on the witnesses by a factor Θ(p), at the random level. The missing step remains
  "bounded loads ⇒ structure".
- **Untried variants:** hull-codeword enumeration for q = 9 sizes 16/17/24/25; longer or more symmetric CP-SAT for
  the q = 27 classes and sizes 53, 56–60; an algebraic model of the q = 9 chain witness.
