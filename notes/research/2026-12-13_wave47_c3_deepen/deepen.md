# Wave 47 deepening of W47-C3-deepen: the q = 9 sizes 16, 17, 24 and 25 via small-weight words of the ternary code

Status: research memo, reviewed (review_deepen.md: SURVIVES as a finite result, no route); full (1..4)-spectrum of PG(2,9) = {13, 18, 19, 20, 21, 22, 23, 28}, resting on exhaustive weight counts (two methods, reproduced by the reviewer), not certified.

Date 2026-12-13, branch dev. Inputs: memo.md and review.md in this directory (neither was modified), the wave-42
deepen.md (spectrum data, read only), Lavrauw–Storme–Van de Voorde arXiv:1201.3290 (as quoted in review.md: Thm 4 is
the gap ]q+1, 2q[ for q = p², Lemma 4 is C ∩ C⊥ = ⟨ℓ1 − ℓ2⟩, Thm 5 gives minimum weight 2q for C ∩ C⊥).

Labels: **SOLID** (proved here), **COMPUTED** (exhaustive computer enumeration with two programs, reproduced by an
independent reviewer program; not certified: no DRAT or other formal proof certificate), **DATA** (randomised, not exhaustive), **HEURISTIC**, **REFUTED**.

Compute: about 15 CPU-minutes, one core, nice 19 (two exhaustive runs on the hull 2.1 min, exhaustive run on C up to
weight 18 3.6 min, frame-normalised run on C up to weight 22 4.7 min, ISD 2.8 min, the rest < 1 min).

## 0. Summary

1. **Lemma A (SOLID).** Let S be a (1..4)-set of PG(2,9), and let v_L = (1 − x_L) mod 3 on the lines. Then v lies in the
   ternary code C* spanned by the pencils, and wt(v) = F(s) = (−s(s−1) + 40s − 364)/2. Also v ∈ C* ∩ (C*)⊥ ⟺ s ≡ 1 (mod 3).
   For s = 16 and s = 25, v is a weight-18 word of the hull.
2. **Hull classification at q = 9 (COMPUTED: exhaustive computation, two methods plus randomised ISD, reproduced by the
   reviewer; not certified).** The hull C ∩ C⊥ of the ternary
   code of PG(2,9) (a [91, 36] code) has **no nonzero word of weight < 18**. It has **exactly 8190 words of weight 18**,
   and every one of them is ℓ1 − ℓ2 for an ordered pair of distinct lines. They form one PΓL(3,9)-orbit, with
   stabiliser of order 84,913,920/8190 = 10368. The kill condition is not met: no other type of word exists.
3. **Exclusion of 16 and 25 (SOLID given 2).** If v = P1* − P2*, pencil counting forces s = 18 + x_m ∈ {19, 22}. So
   **PG(2,9) has no (1..4)-set of size 16 or 25.**
4. **Step (4), sizes 17 and 24, decided by a stronger route than the planned CNF (COMPUTED).** By Lemma A, wt(v) = F = 22 at
   s = 17 and at s = 24, and v is a word of C* (the hull is not needed). A frame-normalised exhaustive enumeration of the
   full code C ([91, 37]) up to weight 22 finds only scalar multiples of lines (weight 10), ℓ1 − ℓ2 (weight 18) and ℓ1 + ℓ2
   (weight 19). With Method 2 (exhaustive up to weight 18, which gives weights 11–17; review nit N2), **C has no words
   of weight 11–17 or 20–22.** So **no (1..4)-set of size 17 or 24 exists** (COMPUTED, not certified). The planned
   CNF/DRAT step was therefore not run (Section 4).
5. **Corollary (SOLID given the COMPUTED weight counts; exhaustive computation, not certified): the full (1..4)-spectrum
   of PG(2,9) is {13, 18, 19, 20, 21, 22, 23, 28}.**
   - Sizes outside 13..28 give F < 0.
   - Sizes 14, 15, 26, 27 give F ∈ {7, 13}, which is not a weight of C.
   - Sizes 16, 17, 24, 25 are excluded above.
   - The other sizes are realised: Baer subplane (13), Hermitian unital (28), and the wave-42 witnesses for 18–23.
6. **Review edits E1–E7** are listed below as errata to memo.md (Section 1). They have since also been applied in place
   in memo.md.

**ROUTE TO PROOF: no.** This closes a finite characteristic-3 question: the q = 9 window of the side theorem C3. The
method is "v = 𝟙 − A·1_S is a codeword of weight F(s), so F(s) must be a weight of the p-ary code". That is the
characteristic-3 congruence 4 ≡ 1 (mod 3) again (χ1). At primes p ≥ C, Prop 3.1 / BARRIERS rows 35 and 121 say that no
load codeword has small weight. So nothing here transfers to prime orders.

## 1. Errata to memo.md (review edits E1–E7)

- **E1 (χ4 added; claim dropped).** The proof of C3 uses four characteristic-3 inputs, not three:
  - χ1: 4 ≡ 1 (mod 3);
  - χ2: p | q;
  - χ3: SW Thm 4.3;
  - **χ4: F_3-coefficient arithmetic.** This covers:
    - residue decoding of the loads (v = 1 ⟺ x = 3, v = 2 ⟺ x = 2);
    - |F_3^*| = 2 in the triangle-support count 3q − 3 + #{sides with λi = λj};
    - the cancellations λ1 + λ2 ≡ 0 and Σλ ≡ 0;
    - the A/B split of the centres (λ = 1 versus λ = 2).
  The sentence "everything else (support sizes, the type table, the size arithmetic) holds in any characteristic" is
  withdrawn. Only the pencil-counting identities and the moment formulas for F and K are characteristic-free.
- **E2.** "H_χ is false for every (1..C)-set at every prime p ≥ C" becomes "false for p ≥ max(C, p0(C, c))", with
  p0(4) = 11 against the SW 4.2 constant. "Equivalent to C ≥ p + 1" is replaced by the one-way statement: Prop 3.1 gives
  ¬H_χ for p ≥ max(C, p0). Nothing shows that C ≥ p + 1 implies H_χ.
- **E3.** The gap ]q+1, 2q[ at q = p² is Lavrauw–Storme–Van de Voorde (arXiv:1201.3290), Thm 4 / Remark 1. It is not
  Chouinard's thesis, which treats q prime. LSV Remark 2 also classifies weight-2q words of C ∩ C⊥ only for q prime.
  The open question of §1 was "classify the minimum-weight words of C ∩ C⊥ for ternary PG(2,9)". It is answered in
  Section 3 below.
- **E4.** Prop 3.1 proof, missing step: Var = (sq/N)(1 − s/N) is symmetric under s ↔ N − s. For C ≤ q, the complement
  of S is also a blocking set that contains no line, so Blokhuis gives N − s ≥ 3(p+1)/2. Hence Var ≥ 1 on the whole
  feasible range, including s > N/2. In `data/variance_bound.txt`, the rows p = 5, C = 5, s = 26 and p = 7, C = 6, s = 43
  violate s(q+1) ≤ CN and are infeasible-s artefacts. The C = 4 headline is unaffected. (variance_bound.py was not
  edited.)
- **E5.** Prop 3.1 is an elementary second-moment bound on N − max_j t_j. It is the quantitative form of wave-42 Prop 1
  and BARRIERS rows 35 and 121, i.e. a partial repeat, and it is not a new obstruction.
- **E6.** Remark 3.2: the "{0, 3}" slope class has affine counts 3, 3, 0. It is admissible only when the direction
  point at infinity is in S, which turns the counts into 4, 4, 1.
- **E7.** Lead summary: χ3 needs h ≥ 3 **and** q > 27, so h ≥ 4 at p = 3. Also Var = (sq/N)(1 − s/N), not (sp/N)(…).

## 2. Lemma A: the reduction, with its hypotheses checked (SOLID)

**Setting.** Π = PG(2,q), q = 3^h, N = q² + q + 1, and S ⊆ Π with x_L := |L ∩ S| ∈ {1, 2, 3, 4} for every line L. Let
s = |S|. For a point P, P* ∈ F_3^{lines} is the indicator of the pencil of P. Let C* = ⟨P* : P ∈ Π⟩_{F_3} be the code of
the dual plane, and v := 𝟙 − Σ_{P∈S} P* (mod 3), so v_L = (1 − x_L) mod 3.

**Lemma A.**
- (a) v ∈ C*.
- (b) For every point X, Σ_{L∋X} v_L ≡ 1 − s (mod 3). Hence v ∈ (C*)⊥ if and only if s ≡ 1 (mod 3).
- (c) wt(v) = t2 + t3 = F(s) := (−s(s−1) + 4s(q+1) − 4N)/2.
- (d) At q = 9, the map [a:b:c] ↦ {ax + by + cz = 0} identifies the dual plane with Π. Under it, P* becomes the incidence
  vector of a line, so (C*, C* ∩ C*⊥) ≅ (C, C ∩ C⊥) for the ternary line code C of Π.

*Proof.*
- (a) Fix a line ℓ0. For L ≠ ℓ0, L meets ℓ0 in exactly one point, so (Σ_{X∈ℓ0} X*)_L = 1. For L = ℓ0 the coordinate is
  q + 1 ≡ 1 (mod 3), since 3 | q. So 𝟙 = Σ_{X∈ℓ0} X* ∈ C*. Also Σ_{P∈S} P* ∈ C* by definition.
- (b) C* is spanned by the pencils, so v ∈ (C*)⊥ ⟺ v·X* = 0 for every X. Now
  v·X* = Σ_{L∋X}(1 − x_L) = (q+1) − (s + q[X∈S]), because every point of S other than X lies on exactly one line through
  X. Since 3 | q, this is ≡ 1 − s. Both directions follow.
- (c) v_L = 0 ⟺ x_L ≡ 1 (mod 3) ⟺ x_L ∈ {1, 4}, since 1 ≤ x_L ≤ 4. Count with the moments Σx_L = s(q+1) and
  Σx_L(x_L − 1) = s(s−1), applied to (x−1)(4−x)/2, which is 1 on {2, 3} and 0 on {1, 4} (memo Lemma 1.1).
- (d) The incidence matrix in these coordinates is symmetric (checked: `deepen_pg9.INC` equals its transpose). So the
  span of the pencils is literally the span of the lines. ∎

Hypotheses used: 3 | q (in (a) and (b)), 1 ≤ x_L ≤ 4 (in (c)), Desarguesian with standard coordinates (in (d)). Nothing
else. At q = 9: F(16) = F(25) = 18, F(17) = F(24) = 22, and 16 ≡ 25 ≡ 1 (mod 3). So for s ∈ {16, 25}, v is a
**weight-18 word of the hull** C* ∩ C*⊥. Matching review row 6, LSV Lemma 4 identifies the hull with ⟨ℓ1 − ℓ2⟩ (checked
below: rank 36 both ways), and LSV Thm 5 gives its minimum weight 2q = 18. The enumeration in Section 3 re-proves both
facts at q = 9 by computer. For s ∈ {17, 24}, s ≢ 1 (mod 3), so v ∉ hull: v is a weight-22 word of C* \ hull.

**Lemma A′ (pencil decoding, SOLID).** If v = P1* − P2* for distinct points P1, P2 (this covers both scalar multiples,
since −(P1* − P2*) = P2* − P1*), then s ∈ {19, 22}.

*Proof.* Let m = P1P2.
- On the 9 lines through P1 other than m, v = 1, so x ≡ 0 and x = 3.
- On the 9 lines through P2 other than m, v = 2, so x = 2.
- v_m = 0, so x_m ∈ {1, 4}.

The pencil identity Σ_{L∋X} x_L = s + q[X ∈ S] gives 27 + x_m = s + 9ε1 at P1 and 18 + x_m = s + 9ε2 at P2. Hence
ε1 − ε2 = 1, so ε1 = 1, ε2 = 0 and s = 18 + x_m ∈ {19, 22}. ∎

(In fact F(19) = F(22) = 27 ≠ 18, so no (1..4)-set has v of this form at all.)

## 3. Weight-18 words of the hull, and words of C up to weight 22 (COMPUTED)

Own implementation, independent of plane.py and of the wave-42 code:
- GF(9) = F_3[i]/(i² + 1), PG(2,9) with normalised coordinates, F_3 Gaussian elimination (`scripts/deepen_pg9.py`).
- Checks: rank C = 37, rank C⊥ = 54, hull = C ∩ C⊥ of rank 36, equal to ⟨ℓ0 − ℓj⟩ (LSV Lemma 4 at q = 9).
- Side check: 3000 random pairs of Baer subplanes gave differences in C⊥ but never in C, at every intersection size 0–5.
  Weight-18 differences (|B1 ∩ B2| = 4) occur, but they are not hull words.

**Method 1: randomised ISD (DATA).** `deepen_isd.py` runs Lee–Brickell with information-set weight ≤ 3 on random
information sets.
- Hull, 1500 iterations (118 s): 137,589 hits. Exactly 8190 distinct weight-18 words, equal to the explicit set
  {ℓa − ℓb : a ≠ b}. Each word was hit about 34 times on average; no other word appeared, and no word of weight < 18.
- C, weights 11–22, 400 iterations (48 s): hits only at weight 18 (27,948) and weight 19 (16,564).

**Method 2: exhaustive Brouwer–Zimmermann count (COMPUTED).** `deepen_bz_prep.py` + `deepen_bz.c`.
- Partition the 91 coordinates into two disjoint information sets I1, I2 and a remainder R of full rank. For the hull,
  |R| = 19, rank 19, and the subcode vanishing on R has dimension 17. For C, |R| = 17 and dimension 20.
- Coverage: a word of weight ≤ 18 has weight ≤ 8 on I1, or ≤ 8 on I2, or weight ≥ 9 on both and hence 0 on R.
  - Phase 1 enumerates all messages of weight ≤ 8 on I1.
  - Phase 2 does the same on I2, counting a word only if its I1-weight is ≥ 9.
  - Phase 3 enumerates the whole subcode vanishing on R, counting only words with weight ≥ 9 on both I1 and I2.
  - So every word of weight ≤ 18 is covered at least once, both scalar multiples included (review nit N3; the counts
    below come from the deduplicated classification).
- Arithmetic is bitsliced F_3 (self-tested on all 9 sums).

| code | nodes (phase 1 / 2 / 3) | result | time |
|---|---|---|---|
| hull [91,36] | 8.95e9 / 8.95e9 / 1.29e8 | A_1..A_17 = 0, **A_18 = 8190**; the written words are exactly {ℓa − ℓb} | 2.1 min |
| C [91,37] | 1.14e10 / 1.14e10 / 3.49e9 | A_10 = 182 (= 2·91 lines), A_11..A_17 = 0, **A_18 = 8190** | 3.6 min |

Since the 8190 words ℓa − ℓb are distinct hull words of weight 18, the exact count proves that **every weight-18 word
of the hull (and of C) is a difference of two lines**. This answers memo §1's question about the weight-18 words of C
as well. A_10 = 182 and the empty range 11–17 reproduce LSV Thm 4 at q = 9, which is a sanity check of the program.

**Method 3: exhaustive, frame-normalised, up to weight 22 (COMPUTED).** `deepen_bz2_prep.py` + `deepen_bz2.c`.
- **Lemma B (SOLID).** If |T| ≥ q + 3 = 12, then T contains a frame: 4 points, no 3 collinear.
  *Proof.* T is not collinear, so pick a non-collinear triple a, b, c ∈ T. Any d ∈ T off the three sides gives the frame
  {a, b, c, d}. If d ∈ ab \ {a, b} and e ∈ ac \ {a, c}, then {d, e, b, c} is a frame (each of the four triples is
  checked directly). Otherwise T ⊆ (one side) ∪ {opposite vertex}, so |T| ≤ q + 2. ∎
- PGL(3,9) is sharply transitive on ordered frames. So every word of weight 12..22 is equivalent, under
  PGL(3,9) × F_3^*, to one whose support contains F0 = (1,0,0), F1 = (0,1,0), F2 = (0,0,1), F3 = (1,1,1).
- Setup: I1 ∋ F0, F3 and I2 ∋ F1, F2. Phase 1 fixes m(F0) = 1 and m(F3) ∈ {1, 2}; phase 2 fixes m(F1) = 1 and
  m(F2) ∈ {1, 2}. Each phase allows at most 8 further nonzeros (so weight ≤ 10 on the information set), and phase 3 is
  the whole subcode vanishing on R. Coverage for weight ≤ 22 is as in Method 2, with KMAX = 10.
- Control on the hull (WMAX = 18): exactly 3 words up to scalar, all ℓ1 − ℓ2. These are the three ways to split the
  frame 2 + 2 over two lines, as predicted.
- **Main run on C (WMAX = 22): 1.40e10 + 1.40e10 nodes + 3.49e9 subcode words, 4.7 min.**
  - Up to scalar, the frame-containing words of weight 12..22 are exactly 3 of type ℓ1 − ℓ2 (weight 18) and 3 of type
    ℓ1 + ℓ2 (weight 19).
  - **There are no words of weight 12–17 or 20–22.** Together with Method 2, C has no words of weight 11–17 or 20–22.

Independence: Methods 2 and 3 are separate programs, but they share the bitsliced-addition idiom and the
elimination code of `deepen_pg9.py`. Method 1 shares only `deepen_pg9.py`. The weight-18 conclusion is confirmed by all
three, the weight-20–22 conclusion by Method 3 (exhaustive) and Method 1 (randomised). There is no proof certificate
(DRAT or otherwise). The result is a reproducible exhaustive enumeration; prep seeds and input hashes are in
`data/deepen_runs.txt`.

## 4. Consequences for q = 9, and the status of step (4)

**Theorem 9 (SOLID modulo the COMPUTED weight facts "C has no words of weight 7, 13, 22, and every weight-18 word is
ℓ1 − ℓ2").** The sizes of (1..4)-sets of PG(2,9) are exactly {13, 18, 19, 20, 21, 22, 23, 28}.

*Proof.*
- F(s) = (−s² + 41s − 364)/2 is negative outside 13 ≤ s ≤ 28. Its values on 13..28 are
  0, 7, 13, 18, 22, 25, 27, 28, 28, 27, 25, 22, 18, 13, 7, 0.
- By Lemma A(a,c), F(s) must be 0 or a weight of C.
- F(s) = 7, 13 (s = 14, 15, 26, 27) and 22 (s = 17, 24) are not weights of C (Methods 2 and 3).
- F(s) = 18 (s = 16, 25) forces v = ±(P1* − P2*), which contradicts Lemma A′.
- Existence: Baer subplane (13; loads {1, 4}, checked), Hermitian unital (28; loads {1, 4}, checked), and the wave-42
  witnesses 18 (tAAB), 19, 20, 21 (cAAB, re-verified in memo), 22 (tBBB, `data/types_tBBB_cyclic.jsonl`) and 23. ∎

This settles the four sizes left open by wave 42 and by memo.md. The memo's uncertified CP-SAT "s = 16 INFEASIBLE" is
consistent with it. It also confirms the wave-42 annealing pattern (nothing found at 15–17 or 24–26).

**Step (4) (CNF with cardinality networks, cube-and-conquer on t3, DRAT/LRAT): not run.** The brief made it
conditional on (3) closing, as a route to 17/24. Section 3 decides 17 and 24 by a shorter argument with the same kind
of evidence as (3): exhaustive enumeration with two programs. A DRAT certificate would be an independent cross-check
only. It remains an untried variant. The obstacle reported in memo.md (CaDiCaL cannot find even the SAT controls in
60 s) is unchanged.

**What the argument uses (scope).**
- Only χ1 (4 ≡ 1 mod 3 makes v supported on the 2/3-secants), χ2 (v ∈ C*), χ4 (residue decoding of the loads in
  Lemma A(c) and Lemma A′: v = 0 ⟺ x ∈ {1, 4}, v = 1 ⇒ x = 3, v = 2 ⇒ x = 2; review nit N1), and the small-weight
  structure of one explicit code.
- It is the q = 9 instance of the principle "F(s) ∈ weight set of the p-ary code".
- At q = 27, C is a [757, 217] code; exhaustive small-weight enumeration up to F ≈ 2q + O(1) is far beyond this method.
  SW 4.3 (needs q > 27) does not apply either.
- At primes p ≥ C the load codeword has weight Θ(p²) (Prop 3.1), so the principle is empty there. This is BARRIERS rows
  35 and 121, unchanged.

Novelty: the complete (1..4)-spectrum of PG(2,9) and the exhaustive counts A_18(hull) = A_18(C) = 8190 and
A_20 = A_21 = A_22 = 0 for ternary PG(2,9) were not found in the repo or the literature read. The weight distribution
of this code may well be tabulated somewhere (it is small); LSV Remark 2 covers only q prime.

## 5. Files

- `scripts/deepen_pg9.py`: GF(9), PG(2,9), incidence, F_3 linear algebra, C, C⊥, hull, collineation helpers.
- `scripts/deepen_isd.py`: Method 1 (`python3 deepen_isd.py ITER SEED OUT.npy`; env CODE=C, WLO, WHI).
- `scripts/deepen_bz_prep.py`, `scripts/deepen_bz.c`: Method 2.
  Usage: `python3 deepen_bz_prep.py IN SEED [C]`, then `gcc -O3 -march=native deepen_bz.c -o bz` and `./bz IN OUT`.
- `scripts/deepen_bz2_prep.py`, `scripts/deepen_bz2.c`: Method 3. Usage: `... prep IN SEED C|hull`, then `./bz2 IN OUT 22`.
- `scripts/deepen_classify.py`: deduplication up to scalar and type classification (line, ℓ1 − ℓ2, ℓ1 + ℓ2, OTHER).
- `data/deepen_runs.txt`: logs, node counts, prep seeds, input hashes.
- Word lists and prep files were kept in scratch, outside the repo. They are regenerated deterministically from the seeds.

## 6. Untried variants

- A DRAT/LRAT (or VeriPB) certificate for q = 9, s ∈ {16, 17, 24, 25}, as an independent check of Theorem 9.
- Use the C-weight principle at q = 27 inside the SW 4.2 window 53 ≤ s ≤ 60. This needs the weights of the ternary
  [757, 217] code in ]2q, ~3q], which are not enumerable this way. A structural (Rédei / SW-type) classification would
  be required.
- The same principle for (1..p+1)-sets in PG(2,p²), p ≥ 5, where χ1 holds for the loads 1 and p+1.

## TRIED_LOG entry draft

### W47-C3-deepen (deepen.md) — q = 9 sizes 16, 17, 24, 25 via small-weight words of the ternary code of PG(2,9)
- **Wave / dir:** wave 47 deepening, `2026-12-13_wave47_c3_deepen/` (deepen.md; scripts/deepen_pg9.py, deepen_isd.py,
  deepen_bz_prep.py, deepen_bz.c, deepen_bz2_prep.py, deepen_bz2.c, deepen_classify.py; data/deepen_runs.txt)
- **Direction:** characteristic-3 side result (finite window of Theorem C3); review edits E1–E7 applied as errata
- **Method & exact parameters:**
  - Lemma A: v = 𝟙 − Σ_{P∈S} P* ∈ C*, of weight F(s), and in the hull iff s ≡ 1 (mod 3).
  - Lemma A′: pencil decoding of v = P1* − P2* forces s ∈ {19, 22}.
  - Exhaustive Brouwer–Zimmermann counts (two disjoint information sets plus the shortened code on the remainder) of
    the hull [91, 36] and of C [91, 37] up to weight 18.
  - Frame-normalised exhaustive enumeration of C up to weight 22 (Lemma B: weight ≥ 12 ⇒ the support has a frame).
  - Randomised Lee–Brickell ISD as a cross-check.
  - About 15 CPU-min.
- **Outcome:**
  - COMPUTED (exhaustive, two methods, reproduced by the reviewer; not certified): the hull has A_w = 0 for w < 18 and A_18 = 8190, all of them ℓ1 − ℓ2 (one PΓL orbit). C has
    A_10 = 182, A_18 = 8190, and no words of weight 11–17 or 20–22. Weight-19 words are ℓ1 + ℓ2 (frame-normalised).
  - SOLID given these: no (1..4)-set of PG(2,9) has size 16, 17, 24 or 25. The spectrum is exactly
    {13, 18, ..., 23, 28}. The kill condition (exotic weight-18 hull words) is not met.
  - Errata: χ4 (F_3-coefficient arithmetic) added and the "only χ1–χ3" claim dropped; H_χ wording made one-directional;
    LSV attribution; Prop 3.1 complement step; Remark 3.2 direction-point condition.
  - Novelty: not found in the repo or the literature read.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the finite question is closed. The mechanism (a load codeword of weight F(s) must have a weight of
  the p-ary code) rests on 4 ≡ 1 (mod 3). At primes p ≥ C the load codeword has weight Θ(p²) (Prop 3.1, BARRIERS
  35 and 121), so it says nothing for prime orders.
- **Untried variants:** a DRAT/VeriPB certificate for the four q = 9 sizes; the weight principle at q = 27 (needs
  structural small-weight results for the [757, 217] code); (1..p+1)-sets in PG(2,p²).
