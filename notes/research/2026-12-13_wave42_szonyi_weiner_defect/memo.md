# Wave 42 — Szőnyi–Weiner stability on the defect-weighted 2/3-secant multiset (lens `szonyi-weiner-defect`)

Status: research memo, reviewed (review.md; deepening in deepen.md, reviewed in review_deepen.md); no route at
primes: Theorem C3 is a characteristic-3-only structure theorem, conditional on Szőnyi–Weiner Thm 4.3 (q = 3^h,
h ≥ 4), realised by S_A(3^r), and the prime-side forms (t-fold, k mod p, and the deepening's H_p) are vacuous or
fail at random level. Review edits R1–R8 applied here; the corrected statements and the follow-up work are in
deepen.md.

Result: **no route at primes**. The stability step is available only in characteristic 3. There it yields a rigid
structure theorem for (1..4)-sets, and that structure is realised by S_A(3^r). At primes the step has no hypothesis
to start from.

Date 2026-12-13, branch dev. Lens: TRIED_LOG W39-mixed-order, untried variant 2 ("prime-field t-fold stability
(Szőnyi–Weiner type) on the 2/3-secant multiset weighted by defect, in the k = 0 branch; compare with S_A(3^r)").
Inputs read: BARRIERS_INDEX (all rows; rows W28-p1, W28-p6, W37-mine-polynomial, W37-recombine, W39-mixed-order and
W40-defect-ilp are the relevant ones), TRIED_LOG entries W1-A05, W28-p1-mod3stab, W37-recombine (A4),
W39-mixed-order (memo, deepen.md), W40-defect-ilp; Szőnyi–Weiner, arXiv:1901.09649 (= JCTA 157 (2018)), full text
read for Thms 1.1, 1.2, 3.6, 4.2, 4.3, 4.8 and Cor 4.9/4.10.

Labels: **solid** (proved here, or a cited theorem applied inside its stated hypotheses), **solid mod SW** (uses
Szőnyi–Weiner Thm 4.3 as stated in arXiv:1901.09649), **data**, **heuristic**, **refuted**.

Compute: about 17 CPU-minutes, one core, nice 19 (char-3 runs about 7 min, CP-SAT about 7.5 min, the rest under 1 min).

## 0. Summary

Setting: S is a (1..4)-set in PG(2,q), x_L = |L ∩ S|, s = |S| = 2q + u, F = t2 + t3 = (6q + 5u − 4 − u²)/2 (moments).
The defect weight is w(2) = 2, w(3) = 1, w(1) = w(4) = 0. For a point X, e_X = 2n2(X) + n3(X) and d_X = n2(X) + n3(X).
The defect multiset in the dual plane is M_e = Σ_L w(x_L)[L]. r = (−T) mod 3 with T = s − q − 1. The "k = 0 branch"
is the case where some Q ∉ S has e_Q = r (W39 deepening).

1. **Reduction (solid, elementary).** Every dual multiset defined by loads, M_g = Σ g(x_L)[L], has dual-line
   intersections G(X) ≡ const + γ1·n1(X) + γ3·n3(X) (mod p) in PG(2,q), q = p^h. In particular

   e_X = 4(q+1) − s − q[X ∈ S] − 3 n1(X)

   holds in every projective plane. So M_e is a "k mod p" multiset (Szőnyi–Weiner sense) **for free exactly when
   p = 3**. For p ≠ 3 the hypothesis is the statement "the tangent counts n1(X) are constant mod p off δ points",
   which nothing forces.
2. **Prime side: every prime-field stability tool is vacuous on M_e (solid + data).**
   - Prior work (review R5): the vacuity of SW/Blokhuis on cap-4 objects at primes is W1-A05 Prop V and W28-p1
     Props 1–2; Ball t-fold on dual objects is W28-p6 / W39-mixed-order. Prop 2 and the δ data below are a
     refinement (defect weighting, k = 0 branch), i.e. a partial repeat.
   - t-fold form (Ball / Blokhuis, even granting a multiset version). In the k = 0 branch the fold of M_e is at most
     r ≤ 2. Its mass is
     2F − t3 ≥ F. Throughout the central band, where (u − 5/2)² ≤ p − 11/4, this mass is at least (r + ½)(p+1), so no
     dual line is forced. Data: 27 prime-field sets, p = 5, 7, 11. The fold is 0–2 and the mass 22–37, against
     (t + ½)(p+1) = 3–20. There is never a hit.
   - k mod p form (SW Thm 1.1, threshold (√p/2)(p+1)). Take the minimum over all nonlinear load functions and all k
     of δ = #{X : G(X) ≢ k}. It is 0.37–0.67·N on every set, against thresholds of 0.12–0.19·N. One exception has
     δ = 0: the p = 11 21-point set with loads {1, 3, 4}. There the load function is affine on the loads that occur,
     so this is a trivial identity.
3. **Characteristic 3: the stability step works and forces three pencils (solid mod SW; data at q = 9, 27, 81).** If
   q = 3^h, the vector v_L = (1 − x_L) mod 3 equals 𝟙 − Σ_{P∈S} P* and is therefore a codeword of the ternary code
   of dual lines. Its weight is exactly F ≤ 3q + 1. For q ≥ 81, SW Thm 4.3 makes v a combination of exactly
   ⌈F/(q+1)⌉ pencils. Consequences (Theorem C3 below):
   - |S| ∈ [2q, 2q+5] for every (1..4)-set of PG(2,3^h), h ≥ 4. This excludes 38 of the 44 moment-window sizes at
     q = 81 and 3566 of 3572 at q = 3^12.
   - There are three centres, each either "type A" (in S, every other line through it a 3-secant) or "type B" (not
     in S, every line through it a 2-secant). Every line through no centre is a tangent or a 4-secant. There are
     8 configuration types; each fixes u except collinear BBB, where u = x_m ∈ {1, 4} (review R1; deepen.md splits
     that row, giving 9 rows).
   - Every point off the triangle formed by the centres (or off the line, if the centres are collinear) lies on
     exactly 3 defect lines and has e_X = #A + 2#B. Every k = 0 point lies on a side (automatic: off the sides
   e ≥ 3 > r).
   - S plus the three centres with weights λ_j is a 1 mod 3 multiset.
4. **The structure is realised in characteristic 3 (data).** S_A(9), S_A(27), S_A(81) (Q = 3, 27), S_A(27, Q = 9)
   and all 10 annealed (1..4)-sets of PG(2,9) with |S| ∈ {18, 19, 22, 23} (3 + 2 + 2 + 3; sets of equal size have
   identical line-type vectors and are very probably equivalent, so this is one example per type) have exactly
   this structure. The configurations seen are the triangle types AAB (u = 0), AAA (u = 1), BBB (u = 4) and ABB
   (u = 5). k = 0 points per set (review R3): S_A(9) 16; annealed s = 18: 3 × 16; s = 23: 3 × 15; s = 19 and
   s = 22: none; S_A(27) 52; S_A(27, Q=9) 52; S_A(81, Q=3) 160; S_A(81, Q=27) 160 (total 674; 109 at q = 9). All
   lie on sides, as (d) forces. q = 9 is outside SW's range and has one extra pattern: an annealed 20-point set whose 28
   defect lines (all 2-secants) form a (1,4)-set of the dual plane, i.e. a dual unital.
5. **Separation (solid), in the wrong direction.** (Mechanism = W28-p1 Prop 1 / W1-A05 Lemma 0; only the
   Hamming-distance corollary is new to the repo, review R5.) In every projective plane of order q ≢ 0 (mod 3), the
   mod-3 defect vector of a (1..4)-set is never a combination of few pencils. Robustly, it is at Hamming distance ≳ q/2 from any
   such combination when 3 ∤ q+1. So the three-pencil structure separates characteristic 3 from primes perfectly.
   But it is a structure that characteristic 3 *must* have and that exists there. A NO proof at primes would need
   the converse: a forced prime-field structure. The only candidate is "bounded loads ⇒ near-codeword", which is
   W37-recombine A4 (weight 0.55–1.0·N at primes) and the standing missing step.

**ROUTE TO PROOF: no.** The defect multiset is Szőnyi–Weiner-stable only when 3 = char. There the conclusion
(three pencils, |S| ∈ [2q, 2q+5]) is realised by S_A, which is the Tarski barrier again. At primes neither the t-fold
form nor the k mod p form has a valid hypothesis.

## 1. The reduction (Prop 1, solid)

For X a point, let n_j(X) = #{L ∋ X : x_L = j}, j = 1..4. Then

  Σ_j n_j(X) = q + 1,  Σ_j j·n_j(X) = s + q[X ∈ S].

Hence 3n1 + 2n2 + n3 = 4(q+1) − s − q[X] (four times the first identity minus the second), i.e.
e_X = 4(q+1) − s − q[X] − 3n1(X). Any g: {1..4} → Z is affine plus a combination of [x = 1] and [x = 3] (the
affine functions together with these two span all functions on {1, 2, 3, 4}). So

  G(X) = Σ_{L∋X} g(x_L) ≡ α + γ1 n1(X) + γ3 n3(X) (mod p)

with α independent of X, because q ≡ 0 (mod p).

- **p = 3**: e_X ≡ 4 − s (mod 3) for every X. M_e is an exact k mod 3 multiset, with δ = 0. (This is the W1-A05 /
  W28-p1 mod-3 identity. The new point is only that in characteristic 3 it is a congruence modulo the
  characteristic.)
- **p ≠ 3**: e_X ≡ k (mod p) ⟺ n1(X) ≡ k' (mod p). Since 0 ≤ n1 ≤ q + 1 and the moments put the mean of n1 at about
  2q/3 off S, the hypothesis "δ small" is a strong unforced regularity statement about tangents. This is the same
  object as W37-recombine A4, there phrased as codewords in point coordinates.

## 2. Prime side (Prop 2, solid; data)

**Prop 2 (t-fold form, solid; partial repeat of W1-A05 Prop V / W28-p1 Prop 2, review R5).** Let p be prime,
s = 2p + u, and suppose S is in the k = 0 branch. Then the fold of M_e, min_X e_X, is at most r ≤ 2. Ball's t-fold
theorem and Blokhuis's theorem are stated for point sets (review R6); even granting a multiset version, it would force
a full dual line only if |M_e| < (t + ½)(p+1) ≤ 2.5(p+1). But |M_e| = 2t2 + t3 = 2F − t3 ≥ F, and F ≥ 2.5(p+1) ⟺ p ≥ u² − 5u + 9 ⟺
(u − 5/2)² ≤ p − 11/4. So the bound is vacuous throughout the central band. In the k = 1 branch the fold is r + 3 ≤ 5
and the comparison is W39 Lemma 2 again (t3 ≥ p/2 + O(1) needed), already recorded.

**Data** (`scripts/prime_side.py` → `data/prime_side.json`). Sets: the repo witnesses q7_cap4, q11_cap4,
q13/q17/q19_cap5, the four results/test_sets q7 files, and 18 annealed (1..4)-sets at p = 5 (s = 10..13) and
p = 7 (s = 14..19).

| set | N | δ_min (all nonlinear g, all k) | SW 1.1 bound (√p/2)(p+1) | M_e fold / mass / (t+½)(p+1) | max d_X / (p+1) |
|---|---|---|---|---|---|
| q7_cap4 (16) | 57 | 26 | 10.6 | 1 / 31 / 12 | 6/8 |
| q11_cap4 (21, loads {1,3,4}) | 133 | 0 (trivial, see below); next 49 | 19.9 | 0 / 28 / 6 | 4/12 |
| q13_cap5 (29) | 183 | 100 | 25.2 | – | 12/14 |
| q17_cap5 (44) | 307 | 195 | 37.1 | – | 15/18 |
| q19_cap5 (50) | 381 | 254 | 43.6 | – | 16/20 |
| p = 5 anneal (8 sets) | 31 | 13–18 | 6.7 | 0–2 / 22–28 / 3–15 | 5–6/6 |
| p = 7 anneal (10 sets) + test_sets (4) | 57 | 21–34 | 10.6 | 0–2 / 26–37 / 4–20 | 5–7/8 |

- The δ = 0 at p = 11 is the identity n1 + 4n3 ≡ 9 (mod 11). It holds because t2 = 0, so the load function
  [x=1] + 4[x=3] is affine on {1, 3, 4}. Every 3-valued set has such a trivial identity, and it carries no
  information. Every nontrivial g gives δ = 49.
- SW Thm 1.1 needs q > 17, so for p ≤ 17 the comparison is only indicative. At p = 19 (cap 5) δ_min / bound ≈ 5.8.
- Mod 3 at primes (solid; this is W28-p1 Prop 1 / W1-A05 Lemma 0): the F_3-rank of the incidence matrix is N for p = 7, 13, 19 and N − 1
  for p = 5, 11, 17 (3 | p+1). So the ternary "line code" of PG(2,p) is everything or a hyperplane, and a ternary
  weight ≈ 3p carries no rigidity.

## 3. Characteristic 3 (Theorem C3, solid mod SW)

**Lemma 3.1 (solid).** Let q ≡ 0 (mod 3) and S be a (1..4)-set of a projective plane of order q (for the code
statements, PG(2,q)). Then v = ((1 − x_L) mod 3)_L = 𝟙 − Σ_{P∈S} P* + 3(…), where P* is the pencil of P as a
0/1 vector on lines. Moreover 𝟙 ≡ Σ_{X∈ℓ0} X* (mod 3) for any line ℓ0, since ℓ0 itself gets q + 1 ≡ 1. Hence v lies
in the F_3-span of the dual lines (the code C_1(2,q) of the dual plane). Its weight is
#{L : x_L ∈ {2, 3}} = F. Checked on all char-3 sets: the line sums of v are constant (`line_sums_mod3`).

**SW Thm 4.3 (arXiv:1901.09649, as stated).** q = p^h, 27 < q, h > 2: a codeword c of C_1(2,q) with
w(c) < (⌊√q⌋+1)(q+1−⌊√q⌋) is a linear combination of exactly ⌈w(c)/(q+1)⌉ different lines. For q = 3^h this
covers h ≥ 4, i.e. q ≥ 81. Here F ≤ 3q + 1 < (⌊√q⌋+1)(q+1−⌊√q⌋) (`size_table.py`: 244 < 730 at q = 81).

**Supports of F_3-combinations of c ≤ 3 distinct lines (solid).**
- c = 1: q + 1.
- c = 2: 2q + 1, or 2q if λ1 + λ2 ≡ 0.
- c = 3, concurrent lines (in the original plane: three collinear centres on a line m): 3q + 1, or 3q if Σλ ≡ 0.
- c = 3, a triangle: 3q − 3 + #{sides with λi = λj}. With λ ∈ {1, 2}, the number of such sides is 3 or 1, so the
  support is 3q or 3q − 2.

**Theorem C3 (solid mod SW).** Let q = 3^h, h ≥ 4, and S a (1..4)-set of PG(2,q), |S| = 2q + u.

(a) 0 ≤ u ≤ 5.

(b) There are centres P1, P2, P3 and λ_j ∈ {1, 2} with v = Σ λ_j P_j* (mod 3). Equivalently, the multiset
    S + Σ λ_j P_j meets every line in 1 (mod 3) points.

(c) Each centre is of type A (P ∈ S, λ = 1, every line through P and no other centre is a 3-secant) or type B
    (P ∉ S, λ = 2, every such line is a 2-secant). Every line through no centre has load 1 or 4. The configuration
    determines u, except collinear BBB, where u = x_m ∈ {1, 4} (review R1):

| centres | sides / line m | u |
|---|---|---|
| triangle AAA | AA-sides load 2 | 1 |
| triangle AAB (S_A) | AA side 2, AB sides 1 | 0 |
| triangle ABB | AB sides 4, BB side 3 | 5 |
| triangle BBB | BB sides 3 | 4 |
| collinear AAA | x_m = 4 | 4 |
| collinear AAB | x_m = 3 | 3 |
| collinear ABB | x_m = 2 | 2 |
| collinear BBB | x_m ∈ {1, 4} | 1 or 4 |

(d) A point off the sides (resp. off m) lies on exactly 3 defect lines and has e_X = #A + 2#B. Hence the k = 0
    points (e_Q = r), if any, lie on the sides, and d_X ∈ {0, 1, 2, 3} away from the centres.

*Proof.*
- (a): F = 3q + (5u − 4 − u²)/2 must be one of the supports above, with c = ⌈F/(q+1)⌉.
  - F ∈ {3q+1, 3q, 3q−2} ⟺ u ∈ {2, 3}, {1, 4}, {0, 5}.
  - (Corrected in review R2.) F = 2q + 1 needs 8q + 1 to be a square, F = 2q needs 8q + 9 to be a square,
    F = q + 1 needs 16q + 1 to be a square, and F = 0 needs 24q + 9 to be a square. By factorisation
    (deepen.md §1): F = q + 1 and F = 2q + 1 occur only at q = 3; F = 2q only at q ∈ {9, 27} (s = 16, 25 and 49,
    64); F = 0 only at q ∈ {3, 9}. The conclusion for h ≥ 4 is unaffected.
  - Every other F lies strictly between two support values for its c.
- (b): direct from Thm 4.3 (c = 3) and Lemma 3.1. Rewriting gives Σ_{P∈S} P* + Σ λ_j P_j* ≡ 𝟙.
- (c): v_L = 0 ⟺ x_L ∈ {1, 4}, v_L = 1 ⟺ x_L = 3, v_L = 2 ⟺ x_L = 2. A line through exactly one centre P_j has
  v = λ_j. Counting S through the pencil of a centre gives s = ε + (q−1)(x − ε) + Σ_sides(x_side − ε) for a triangle
  and s = q(x − ε) + x_m for collinear centres (ε = [P ∈ S]). With s ∈ [2q, 2q+5] and q ≥ 81 this forces x − ε = 2,
  i.e. type A or B. Side loads are fixed mod 3 by λ_i + λ_j, and lie in {1..4} and contain the A-centres on them.
  Equating the three pencil counts gives the table. For example, AAB: 2q − 1 + x13 = 2q − 1 + x23 = 2q − 2 + x13 + x23
  gives x13 = x23 = 1 and s = 2q. ABB gives x12 = x13 = 4 and s = 2q + 5. The values of u agree with (a) in every
  row.
- (d): X off the sides lies on the three distinct lines XP_j, each with v = λ_j ≠ 0, and every other line through X
  has v = 0. ∎

`scripts/size_table.py` → `data/size_table.json`: allowed sizes per q = 3^h, h = 2..12.
- h ≥ 4: exactly {2q, …, 2q+5}.
- Outside the theorem's range, the weight argument would allow {13, 16, 18–23, 25, 28} at q = 9 and
  {49, 54–59, 64} at q = 27. This is only a heuristic below SW's range. (Later: deepen.md Theorem 27, SOLID mod SW
  Thm 4.2, shows 53 ≤ |S| ≤ 60 at q = 27, so 49 and 64 are excluded.)

**Data** (`scripts/char3_codeword.py` → `data/char3_codeword.json`).
- S_A(9), S_A(27), S_A(27, Q=9), S_A(81, Q=3), S_A(81, Q=27): each is triangle AAB with centres (0,0,1), (0,1,0)
  (type A) and (1,0,0) (type B). Further: d_X = 3 and e_X = 4 off the sides, the multiset S + centres is 1 mod 3, and
  the k = 0 points lie on the sides (16/16, 52/52, 52/52, 160/160, 160/160).
- S_A(81, Q=9) is not a (1..4)-set (loads up to 10), as expected.
- Annealed PG(2,9) sets: s = 18 (3 sets, AAB), 19 (2, AAA), 22 (2, BBB), 23 (3, ABB). All have exactly the predicted
  centres, the predicted λ and the side loads in the table. Sets of equal size have identical line-type vectors and
  are very probably projectively equivalent, so this is one example per type (up to apparent equivalence), not 10
  independent confirmations (review R7). S_A(27, Q=9) has the same t-vector as S_A(27); equivalence not tested.
- Baer(9) (13) and unital(9) (28): F = 0, the q = 9 exceptional sizes.
- Annealed s = 20 at q = 9 (2 sets, t = (36, 28, 0, 27)): v is **not a combination of ≤ 3 pencils** (indeed of any
  few pencils: max d_X = 4 < q − 1). It is in the ternary span of the pencils by Lemma 3.1 (rank-confirmed in the
  review); `defect.pencil_combination` searches only high-d candidates, so its None is evidence for "no few-pencil
  combination", not for "no combination" (review R4). The 28 defect lines
  form a (1,4)-set of the dual plane (d_X ∈ {1, 4}, 28 and 63 points), i.e. a dual unital. This is the small-q
  exception that Thm 4.3 does not cover (q = 9 = p², and SW Remark 1.4 shows that unital-type sets make their bound
  sharp at squares).
- No set was found for s ∈ {16, 17, 21, 24, 25} at q = 9 (4 annealing seeds each). CP-SAT with symmetry breaking:
  UNKNOWN at 90 s for each of the five (`data/sat_sizes.txt`; `data/sat_sizes.out` is a byte-identical copy of the
  same log, kept because both are referenced), so there is no evidence either way. (Later: deepen.md realises
  s = 21 at q = 9, type collinear AAB; 16, 17, 24, 25 remain undecided.) At q = 27 annealing
  at s = 55 failed (1.5·10⁶ steps).

**Novelty.** Theorem C3 and the type table were not found in the repo or in the literature read (SW 2018; W33/W41
literature rows). They follow in a few lines from SW Thm 4.3, so they may be known to specialists. The
characteristic-3 upper bound c(PG(2,3^r)) = 4 (W33) is untouched. C3 only says where such sets can live.

## 4. Separation (Prop 4, solid) and why it points the wrong way

**Prop 4 (solid, any projective plane of order q ≢ 0 mod 3).** Let A be the line–point incidence matrix and S a
(1..4)-set.

- Mechanism: W28-p1 Prop 1 / W1-A05 Lemma 0 (A invertible mod 3 iff 3 ∤ q(q+1); the 𝟙ᵀA obstruction when
  3 | q+1). Only the Hamming-distance corollary in (ii) is new to the repo (review R5).
- (i) If 3 | q + 1, then v = 𝟙 − A1_S is not in the column space of A over F_3: 𝟙ᵀA = (q+1)𝟙ᵀ ≡ 0, while
  𝟙ᵀ𝟙 = N ≡ 1. So v is not a combination of pencils at all.
- (ii) If 3 ∤ q(q+1), A is invertible mod 3, with A⁻¹ = q⁻¹(Aᵀ − (q+1)⁻¹J). If v agrees with Σ_{j≤c} λ_j P_j* outside
  a set E of δ lines, then 1_S is constant mod 3 on all points outside the δ lines of E and the c centres. A constant 1
  gives s ≥ N − δ(q+1) − c. A constant 0 gives S ⊆ ∪E ∪ {P_j}, so s ≤ 4δ + c. A constant 2 is impossible. Hence
  δ ≥ min((s − c)/4, (N − s − c)/(q+1)) ≈ q/2 for s ≈ 2q.

So "the defect lines are (close to) a few pencils" is impossible in every plane of order prime to 3 (in particular at
every prime p ≥ 5) and forced in PG(2,3^h), h ≥ 4. That is a perfect separator, but of the wrong kind:
- It does not produce a contradiction at primes. A prime set simply has spread defect lines. The first two moments of
  d_X are fixed by counting (Σd = F(q+1), Σd² = F(q+1) + F(F−1)) and are the same in both characteristics. Only the
  shape differs: three spikes plus a constant 3 in characteristic 3, against max d_X / (p+1) = 0.33 at the p = 11
  witness and a unimodal histogram.
- To use it for NO one would need a prime-field theorem "bounded loads ⇒ M_e near a k mod p multiset". By Prop 1 that
  is a near-constancy of the tangent counts n1 mod p. The data show δ ≥ 0.37N for every nontrivial load function.
  This is the W37-recombine A4 dead end, and an instance of the standing missing step
  "bounded loads ⇒ intermediate-scale structure".

Answer to the brief's question: **yes**, the k = 0 branch combined with stability forces a line substructure of the
defect lines: three full pencils (three dual lines), with the k = 0 points on the sides. **No**, it does not separate
in a usable direction. It is forced and realised exactly in characteristic 3 (S_A(3^r) is triangle AAB). At primes the
stability hypothesis is absent, so nothing is forced.

## 5. Files

- `scripts/pg.py` (GF(q), PG(2,q)), `scripts/sets.py` (S_A, Baer, unital, fixed-size annealing), `scripts/defect.py`
  (defect statistics, pencil-combination solver).
- `scripts/char3_codeword.py` → `data/char3_codeword.json`, `.log`.
- `scripts/prime_side.py` → `data/prime_side.json`, `.log`.
- `scripts/size_table.py` → `data/size_table.json`.
- `scripts/sat_sizes.py` → `data/sat_sizes.txt`, `.out`.

Run from `scripts/` with `nice -n 19 python3 <script>`. Repo witness files are read relative to the repository root.

## 6. Untried variants

- Characteristic-2 analogue: for (1..C)-sets with C odd, v = (1 − x_L) mod 2 is a binary codeword in PG(2,2^h) of
  weight #{x_L even}. This may confine cap-3 / cap-5 sets of PG(2,2^h) (c ≤ 6 there, ≤ 5 at 4^s). The weight is not
  fixed by the moments for C = 5.
- Classify which of the 8 types of Theorem C3 exist (only triangle AAB is known for q ≥ 27; AAA, BBB, ABB exist at
  q = 9). (Later: deepen.md realises all 9 rows at q = 9 and tAAA = S_A(q) plus its B-centre for every h.) The AAB type is equivalent to a 2-regular "3-net transversal" in (F_q^*)² with all other lines meeting in
  1 or 4 points.
- Decide s ∈ {16, 17, 21, 24, 25} at q = 9 with longer exact runs. That tests whether the weight argument extends
  below SW's range; q = 9 already has the dual-unital exception at s = 20.

## TRIED_LOG entry draft

### W42-szonyi-weiner-defect — Szőnyi–Weiner / Ball stability on the defect-weighted 2/3-secant multiset; characteristic-3 codeword structure
- **Wave / dir:** wave 42, `2026-12-13_wave42_szonyi_weiner_defect/` (memo.md; scripts/pg.py, sets.py, defect.py,
  char3_codeword.py, prime_side.py, size_table.py, sat_sizes.py; data/)
- **Direction:** NO (attempted); barrier + characteristic-3 structure theorem
- **Method & exact parameters:**
  - Load-function reduction e_X = 4(q+1) − s − q[X] − 3n1(X).
  - Ball/Blokhuis t-fold on M_e = Σ w(x_L)[L] in the k = 0 branch.
  - SW Thm 1.1 hypothesis (min δ over all nonlinear load functions and k) on 27 prime-field sets (p = 5, 7, 11 cap 4;
    13, 17, 19 cap 5).
  - Characteristic 3: v = (1 − x_L) mod 3 as a ternary dual-line codeword of weight F; SW Thm 4.3 (q = 3^h ≥ 81);
    support classification of ≤ 3-line combinations.
  - Data on S_A(9, 27, 81), S_A(27, Q=9), S_A(81, Q=27), Baer(9), unital(9) and 12 annealed PG(2,9) sets; CP-SAT for
    q = 9, s ∈ {16, 17, 21, 24, 25} (90 s each); F_3-ranks for p ≤ 19.
  - About 17 CPU-min.
- **Outcome:**
  - SOLID: the reduction. M_e is k mod p for free only when p = 3.
  - SOLID: in the k = 0 branch the t-fold bound is vacuous for (u − 5/2)² ≤ p − 11/4 (fold ≤ 2, mass ≥ F).
  - DATA: δ_min = 0.37–0.67·N against the SW 1.1 bound 0.12–0.19·N; the only δ = 0 is the trivial affine identity
    of the 3-valued p = 11 set.
  - SOLID mod SW (Theorem C3): every (1..4)-set of PG(2,3^h), h ≥ 4, has |S| ∈ [2q, 2q+5] (38 of 44 window sizes
    excluded at q = 81). Its defect lines are exactly the pencils of three centres of type A (in S, 3-secant pencil)
    or B (outside, 2-secant pencil), and all other lines are tangents or 4-secants. There are 8 configuration types,
    each fixing u except collinear BBB (u = x_m ∈ {1, 4}). Points off the sides lie on exactly 3 defect lines and
    have e = #A + 2#B; k = 0 points lie on the sides; S + Σλ_j P_j is 1 mod 3.
  - DATA: realised by every S_A (triangle AAB) and by the annealed q = 9 sets of sizes 18, 19, 22, 23 (one example
    per type: AAB, AAA, BBB, ABB). q = 9 exception: a 20-point set whose 28 defect lines form a dual unital. Sizes 16, 17, 21, 24,
    25 at q = 9 are undecided (CP-SAT UNKNOWN at 90 s).
  - SOLID: Prop 4. In any plane of order ≢ 0 mod 3 the mod-3 defect vector is never a few-pencil combination
    (distance ≳ q/2 when 3 ∤ q+1); mechanism = W28-p1 Prop 1, only the distance corollary is new to the repo.
  - Prime side is a partial repeat of W1-A05 Prop V / W28-p1 Props 1–2 / W28-p6 / W39-mixed-order.
  - Novelty: Theorem C3 not found in the repo or the literature read; short corollary of SW Thm 4.3.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the defect multiset is stable only when 3 is the characteristic. There the forced structure
  (three pencils, |S| ∈ [2q, 2q+5]) is realised by S_A(3^r) (Tarski barrier). At primes neither the t-fold form
  (fold ≤ 2 vs mass ≈ 6p) nor the k mod p form (δ ≈ 0.4–0.7N) has its hypothesis. The needed prime statement "tangent
  counts nearly constant mod p" is W37-recombine A4 / "bounded loads ⇒ structure".
- **Untried variants:** char-2 binary-codeword analogue for odd C; existence of the 7 other Theorem-C3 types for
  q ≥ 27; exact decision of s ∈ {16, 17, 21, 24, 25} at q = 9.
