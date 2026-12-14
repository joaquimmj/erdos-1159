# Wave 59, track S1c: almost-invariant sets (stability version of Strategy 1)

Status: research memo, reviewed (review.md); S1 and S2 are correct conditional stability theorems (given W59-S1-torus Theorem B), but S2 repeats W59-S2-conjecture Lemma R + R2 in substance, R3 repeats the union barrier, and the bridge conjecture isolated in §9 is equivalent to NO_C. Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## Errata after review.md (authoritative where they differ from the text below)

1. **Labels.** S1 and S2: solid given W59-S1-torus Theorem B (itself solid given W28 K*3; K*3 was later completed in
   the torus `deepen.md` §2). δ0 / Z_r values: solid (numerical constant).
2. **S2 is a repeat in substance** of W59-S2-conjecture Lemma R + Lemma R2 (energy form, valid in the wider range
   t ≥ j0(C) instead of t ≥ 2j0(C)). S2 is a direct variant with an explicit constant (no rounding, no compactness).
   The wording "not found in the repo" is withdrawn for S2.
3. **R3 is a repeat in substance** of the union barrier (BARRIERS_INDEX W46 row, W49-proportion-AGY Thm 1,
   W59-S2-conjecture Prop U); only the E_H form with the constant 1/(e(c+t)) is not found in the repo. The "contains the
   full problem" reading needs the correlation theorem for every C: it yields NO_{C−t}, and in the S2 range t ≥ 8.
4. **S2 proof (§4).** Add first the a-priori reduction |Δ| < δ0(p−1) ⇒ |S′_0| ≤ (C+1)(p−1) before invoking Theorem B;
   read "Consequently" for "Equivalently".
5. **§8.2 misstated.** X ranges over unions of torus orbits and vertices only (side orbits excluded). With side orbits
   allowed (`out/run_grid_with_sides.log`) the optimum at p = 31 (H_{1,3}, C = 4) drops from V = 135 to V = 27, i.e.
   less than one point, because side orbits cover the zero-load lines at the cost of a few overloaded side lines. The
   table therefore bounds only the distance to torus+vertex invariant sets; for d_1 as defined, the bound is
   V/(q+1) − 3C, vacuous at p ≤ 61 for C = 4. Replace "invariant sets are ≥ 0.13q from any (1..4)-set" by this
   restricted statement. The p = 31, C = 5 bound |S Δ X| ≥ 12 applies to one optimal X only.
6. **§8.3.** Exceptions: 4 at full order and **22** for |H| ≥ √p (E_H ≥ 0.5), not one; the full-order exceptions are at
   p = 7, 11, 19 as well as p = 53. At p ≤ 103 the S1/S2 range (t^8 e^7 ≤ p^{1/2−ε}) is empty, so the witness data
   neither support nor refute the conjecture in its stated range.
7. **§9 honest assessment.** The bridge conjecture is equivalent to NO_C (if NO_C holds it is vacuously true; with
   S2 it implies NO_C), the same vacuity as W59-S2-bridge Prop R (RB(C) ⇔ X_C). "S1/S2 reduce the chain to one
   conjecture" is a reformulation, not progress toward NO.
8. **§7.** The t = 5, 8 cap-4 sets at q = 27 exist already with two vertices (54 points). Their explanation is the
   Frobenius twist at n = 26 ({0,1,5}, {0,1,8} classes; S1-torus review.md), not "projective equivalence not tested".
9. **AGY wording.** "Thm 3.1 (q odd)" is kept with the note that q odd is the AGY §3 standing assumption; the statement
   of Thm 3.1 itself has no parity hypothesis.

Date: 13 December 2026. TRIED_LOG id: **W59-S1-robust**. Scripts in `scripts/` (run from that directory), raw
outputs in `out/`. Compute: about 35 min on one core at nice 19.
Labels: **solid** = complete proof here (steps proved or quoted with reference); **solid (numerical constant)** =
existence proved, value computed in floating point; **data** (CP-SAT verdicts uncertified); **heuristic**;
**refuted**.

Read first: Asgarli–Ghioca–Yip, arXiv:2510.15332 v2 (Des. Codes Cryptogr. 94 (2026) 217; "AGY"), Thms 1.2, 1.3,
3.1, 1.4 (v2 text re-read for this note, see `novelty_log.md`); the torus note W59-S1-torus
(`notes/research/2026-12-13_wave59_s1_torus_invariant/memo.md`: Theorem A, the **moment theorem B**, the j0(C)
certificate, Corollary C, Theorem D); W28 Prop. S (Singer, conditional); W30 Barrier F-energy; W31-ultra-approx;
W35 ("fractional model is YES").

Notation (as in W59-S1-torus). p prime, n = p − 1, H = H_{s,t}^{(e)} = {diag(a^s, a^t, 1) : a ∈ (F_p^*)^e},
1 ≤ s < t, gcd(s,t) = 1, e | n; t = width, e = index. Torus points = points off the triangle of the three
vertices; generic lines = lines through no vertex ((p−1)² of them). For a set X, L_X(ℓ) = |ℓ ∩ X|, and M_j(X) =
average over generic lines of (L_X)_j. For S ⊂ PG(2,p): E_H(S) = mean_{h∈H} |S ∩ hS|/|S| (energy),
d_1(S,H) = min{|S Δ S'| : S' H-invariant} (Hamming distance to the class).

**Theorem B (W59-S1-torus, used as a black box).** For H-invariant sets S_0 of torus points with
μ_0 = |S_0|/(p−1) ≤ K and 1 ≤ j ≤ t < p: |M_j(S_0) − μ_0^j| ≤ A_j t^j (1 + e^{j−1}) max(1,K)^j p^{−1/2},
uniformly in S_0.

## 0. Results

| # | statement | label | relation to AGY and to the repo |
|---|---|---|---|
| L1 | the Hamming distance d_1, the averaged energy deficit |S|(1 − E_H(S)) and the L²-mass of 1_S off the H-invariant functions agree up to a factor 4 | solid (standard) | — |
| L2 | an approximate stabiliser Sym_δ(S) ∩ H of density θ gives d_1(S, H') ≤ (4/θ) δ |S| for a subgroup H' ≤ H of index ≤ 1/θ (Kneser) | solid (standard ingredients) | — |
| S1 | **one-sided stability, no cap needed**: if S'' is H-invariant (torus points), \|S''\| ≤ K(p−1), t ≥ r, t^r e^{r−1} ≤ p^{1/2−ε}, then every set S meeting all generic lines has \|S \ S''\| ≥ (Z_r(K) − o(1))(p−1); Z_7(2) = 0.130, Z_9(3) = 0.037, Z_13(4) = 0.016 | **solid, given W59-S1-torus Thm B** (not found in the repo / literature read as a statement) | AGY Thm 3.1 (proof, eq. (3.2)) gives the same for a bounded union of bounded-degree curves; here the number of curves Ke and the degree t may grow |
| S2 | **two-sided stability for (1..C)-sets**: for C ≤ 10, t ≥ 2j0(C), t^{2j0} e^{2j0−1} ≤ p^{1/2−ε}: d_1(S, H) ≥ (δ0(C) − o(1))p − 3C for every (1..C)-set S; δ0 = 0.0218, 0.0162, 0.0094, 0.0017 for C = 4, 5, 6, 7 | **solid, given W59-S1-torus Thm B**; δ0 values solid (numerical constant) | beyond AGY as for S1; repeat in substance of W59-S2-conjecture Lemma R + R2 (errata 2) |
| T | transfer: S1, S2 hold for any group and line family satisfying the moment hypothesis; for Singer subgroups conditional on a Singer Theorem B | solid (conditional for Singer) | W28 Prop. S stays conditional |
| R1 | fractional invariance is vacuous: the H-average of any (1..C)-set is an H-invariant fractional (1..C)-function | solid (elementary) | = W35 "fractional model is YES" |
| R2 | density increment on a member of the class is automatic, by a factor ≥ e/C, for every set | solid (elementary) | — |
| R3 | **correlation barrier**: if any (1..c)-set exists, then (1..c+t)-sets with E_H(S) ≥ (1−o(1))/(e(c+t)) exist for every H = H_{s,t}^{(e)}; so a NO theorem for "E_H ≥ η" with η below that level contains the full problem | **solid** (elementary; repeat in substance of the union barrier W46 / W49 Thm 1 / S2-conjecture Prop U, errata 3) | — |
| N | numerics: q = 27, 243 controls; least violation of invariant sets p = 31..151; energies of 58 stored prime witnesses | data | §8 |

**The notion Strategy 2 must deliver** (answer to the brief): Hamming closeness at linear scale,
d_1(S, H) ≤ δ0(C) p for some H in the class, or one-sided almost-containment |S \ S''| < Z_r(K)(p−1) in an
invariant set of size ≤ K(p−1). Energy close to 1 (E_H ≥ 1 − δ0/(4C)) and approximate stabilisers of positive
density reduce to this (L1, L2). Correlation (E_H ≥ η, η fixed small), density increment and fractional invariance
do **not** suffice (R1–R3): R3 shows that a NO theorem for correlated sets would already solve the problem.

## 1. Prior work and the line drawn by AGY

- **AGY Thm 3.1** (q odd): a plane curve all of whose geometrically irreducible components have degree ≥ 2 and are
  reflexive is not blocking for q large in terms of its degree. The proof (Entin's Chebotarev count, eq. (3.2))
  gives a **positive fraction** of skew lines, a product over the components. **Thm 1.3**: ℓ(q) → ∞ for unions of
  curves of degrees in {2..d}, char p > d. **Thm 1.2**: fewer than c₀ log q conics never block (q odd).
  **Thm 1.4**: about c_d log q curves of degree d do block.
- **Already treated (not re-proved here).** If S is within o(p) points (one-sided) of a union of boundedly many
  bounded-degree reflexive curves, AGY's positive fraction of skew lines (eq. (3.2)) and the counting step of §3
  below show S is not blocking. So the one-sided stability for **bounded e and bounded t** is a corollary of AGY
  Thm 3.1's proof. For bounded e, t the H-invariant sets lie on ≤ Ce bounded-degree curves y^s = c x^t
  (W59-S1-torus §1).
- **What goes beyond AGY here.** In S1 the fraction Z_r(K) depends only on K = |S''|/(p−1), not on the number of
  curves (Ke, unbounded when e → ∞) nor on the degree t (allowed up to p^{1/(2r)}). AGY's fraction is a product over
  components and tends to 0 when their number grows; by Thm 1.4 unboundedly many curves can block, so no argument
  that only uses "union of curves" can work there. The input is Theorem B (W59-S1-torus), which is itself beyond
  AGY.
- In the repo: the W59-S1-torus §8 robustness remark (sketch, Cauchy–Schwarz) is the germ of S2; W31-ultra-approx
  studied approximate stabilisers on witnesses (overlap moments random-like); W30/W35 barriers are about energy and
  Fourier upper bounds, not about invariant classes.

## 2. Notions of "almost invariant" and how they compare

Let f(P) = mean_{h∈H} 1_S(hP) (the H-average; the orthogonal projection of 1_S onto H-invariant functions).

**Lemma L1 (solid, standard).** (a) Σ_P f(P)² = Σ_{P∈S} f(P) = mean_h |S ∩ hS| = E_H(S)|S|, so the L²-mass of 1_S
off the H-invariant functions is ‖1_S − f‖² = |S|(1 − E_H(S)), and mean_h |S Δ hS| = 2|S|(1 − E_H(S)).
(b) |S|(1 − E_H(S)) ≤ d_1(S,H) ≤ 4|S|(1 − E_H(S)).
*Proof.* (a) is direct. (b) Upper: S' = {f > 1/2} is H-invariant; points of S \ S' have 1 − f ≥ 1/2 and points
of S' \ S have f > 1/2, so |S Δ S'| ≤ 2 Σ_{P∈S}(1 − f) + 2 Σ_{P∉S} f = 2 mean_h |S Δ h^{−1}S| = 4|S|(1 − E_H).
Lower: for S' invariant, |S Δ hS| ≤ |S Δ S'| + |hS' Δ hS| = 2|S Δ S'|, average over h. ∎
So "Hamming-close", "energy close to 1" and "Fourier mass concentrated on H-invariant characters" are one notion.

**Lemma L2 (approximate stabiliser; solid).** Let A = {h ∈ H : |S Δ hS| ≤ δ|S|} and θ = |A|/|H|. Then
H' = ⟨A⟩ has [H : H'] ≤ 1/θ, max_{h∈H'} |S Δ hS| ≤ (2/θ)δ|S|, and d_1(S, H') ≤ (4/θ)δ|S|. If H = H_{s,t}^{(e)}
then H' = H_{s,t}^{(ee')} with e' ≤ 1/θ.
*Proof.* A is symmetric and contains 1. Kneser step: let B = A^j ≠ H' and suppose BA ≠ H'; let K = Stab(BA).
If A ⊂ K then H' ⊂ K and BA would be K-periodic, i.e. = H'; so A + K has ≥ 2 cosets of K. Kneser's theorem
(abelian H) gives |BA| ≥ |BK| + |AK| − |K| ≥ |B| + |AK|/2 ≥ |B| + |A|/2. Hence |A^{j}| ≥ |A|(1 + (j−1)/2) as
long as A^j ≠ H', so A^k = H' for k ≥ 2|H'|/|A| − 1, in particular for k = ⌈2/θ⌉ − 1. The map h ↦ |S Δ hS| is
subadditive (|S Δ h_1h_2 S| ≤ |S Δ h_1S| + |S Δ h_2S|), so every h ∈ H' has |S Δ hS| ≤ kδ|S|, and L1(b) gives
d_1 ≤ 2 mean |S Δ hS| ≤ 2kδ|S|. Subgroups of the cyclic group H are H_{s,t}^{(ee')}. ∎

## 3. Theorem S1 (one-sided stability; blocking sets, no cap) — solid

For odd r and μ ≥ 0 let z_r(μ) = max_{J odd ≤ r} Σ_{i=0}^{J} (−μ)^i/i! and Z_r(K) = min_{0≤μ≤K} z_r(μ)
(`scripts/bonferroni_table.py`, `out/bonferroni_table.txt`; the minimum is attained at μ = K; Z_r(K) → e^{−K}
as r → ∞; Z_r(K) ≥ e^{−K}/2 once r ≥ 3.4K roughly: K = 2, 3, 4, 5, 6 need r = 7, 9, 13, 17, 19).

**Theorem S1.** Fix K > 0, odd r with Z_r(K) > 0, and ε > 0. There is p0(K, r, ε) such that for p ≥ p0,
coprime 1 ≤ s < t with r ≤ t < p, e | p − 1 with t^r e^{r−1} ≤ p^{1/2−ε}, H = H_{s,t}^{(e)}, and every
H-invariant set S'' of torus points with |S''| ≤ K(p−1):
 (i) at least (Z_r(K) − ε)(p−1)² generic lines miss S'';
 (ii) every set S that meets all generic lines has |S \ S''| ≥ (Z_r(K) − ε)(p − 1).
For a (1..C)-set S and any H-invariant S' (side points allowed) with |S' ∩ torus| ≤ K(p−1):
|S \ S'| ≥ (Z_r(K) − ε)(p−1) − 3C.

*Proof.* (i) Bonferroni: for every random variable L with values in Z_{≥0} and J odd,
P(L = 0) ≥ Σ_{i≤J} (−1)^i E binom(L, i) = Σ_{i≤J} (−1)^i M_i/i!. Apply it to L = L_{S''} on a uniform generic line.
By Theorem B (j ≤ r ≤ t), M_i = μ^i + O(t^i e^{i−1} K^i p^{−1/2}) uniformly, μ = |S''|/(p−1) ≤ K, and
Σ_{i≤r} t^i e^{i−1} K^i / i! · p^{−1/2} ≤ C_{K,r} p^{−ε} → 0. Hence P(L = 0) ≥ z_r(μ) − o(1) ≥ Z_r(K) − o(1).
(ii) Each generic line missing S'' contains a point of S \ S''. A torus point lies on p − 2 generic lines, a side
point (not a vertex) on p − 1, a vertex on none. So (p − 1)|S \ S''| ≥ #{generic lines missing S''}.
Last claim: S \ S' ⊇ (S \ S'_0) \ sides with S'_0 = S' ∩ torus, and a (1..C)-set has ≤ 3C points on the three
sides (each side is a line). ∎

Remarks. (1) No upper bound on loads is used: S1 is a statement about **blocking sets near small invariant sets**.
Cap C enters only through K (a (1..C)-set has |S| ≤ C(p²+p+1)/(p+1)). (2) For bounded e and t this is AGY
Thm 3.1's positive-fraction count plus the counting step (already treated); the content is uniformity in e and t.
(3) (i) is the Theorem-D argument of W59-S1-torus applied to S'' without a cap; what is added is (ii) and the
Hamming form.

## 4. Theorem S2 (two-sided stability, small width) — solid

j0(C) = 4 (C ≤ 7), 6 (8 ≤ C ≤ 11) (exact certificate of W59-S1-torus §4). Let 𝓕_C be the facet products
F_R(x) = ±Π_{r∈R}(x − r), |R| ≤ j0, nonnegative on {1..C} (Gale evenness; lower-degree products included, and both
signs of the full product when j0 ≥ C). For μ > 0 put
ρ_C(μ) = max_{F∈𝓕_C} (−E_{Pois(μ)} F)/(E_{Pois(μ)} F²)^{1/2}, ρ(C) = min_{μ∈[0.95, C+1]} ρ_C(μ),
δ0(C) = min(ρ(C)², 1/(C+2)²).

**Lemma.** ρ(C) > 0 (solid). Values (`scripts/cert_margins.py`, `out/cert_margins.txt`, floating point, grid
2000/unit): ρ² = 0.0218, 0.0162, 0.0094, 0.0017, 0.0015, 0.0009, 0.0004 for C = 4..10, so
**δ0 = 0.0218, 0.0162, 0.0094, 0.0017** for C = 4, 5, 6, 7 (minimiser μ ≈ 2.3–3.0).
*Proof of positivity.* On [1, C] some facet is strictly negative (exact certificate); on [0.95, 1) the facet x − 1
gives μ − 1 < 0, on (C, C+1] the facet C − x gives C − μ < 0. ρ_C is continuous (max of continuous functions,
E F² > 0), pointwise positive on a compact interval. ∎

**Theorem S2.** Fix C ∈ [4, 10], ε > 0, j0 = j0(C). There is p0(C, ε) such that for p ≥ p0, t ≥ 2j0,
t^{2j0} e^{2j0−1} ≤ p^{1/2−ε}, H = H_{s,t}^{(e)}: every (1..C)-set S has d_1(S, H) ≥ (δ0(C) − ε)(p − 1) − 3C.
Equivalently (L1, L2): E_H(S) ≤ 1 − (δ0(C) − ε)/(4C) + o(1), and Sym_δ(S) ∩ H has density
θ < 4δC/δ0(C) + o(1) (apply S2 to H' of index ≤ 1/θ, which needs (e/θ) in range).

*Proof.* Let S' be H-invariant, S'_0 = S' ∩ torus, Δ = S Δ S'_0; |Δ| ≤ |S Δ S'| + 3C (S'_0 and S' differ only
on the sides, where S has ≤ 3C points). Bad lines = generic lines meeting Δ, a fraction β ≤ |Δ|/(p−1) (each point
is on ≤ p − 1 generic lines). Suppose β < δ0(C) − ε/2. On good lines L := L_{S'_0} = L_S ∈ [1, C].
μ := M_1(S'_0) ≥ (1 − β) ≥ 0.95, and μ ≤ C + E[L 1_bad] ≤ C + (β E L²)^{1/2} < C + 1 (E L² = μ² + μ + o(1) by
Theorem B, β ≤ (C+2)^{−2}). Choose F ∈ 𝓕_C attaining ρ_C(μ) ≥ ρ(C). Theorem B (degree of F² is 2j0 ≤ t,
coefficients bounded in terms of C) gives E F(L) = E_{Pois} F + o(1) ≤ −ρ(C)(E_{Pois}F²)^{1/2} + o(1) and
E F(L)² = E_{Pois} F² + o(1). On the other hand F(L) ≥ 0 on good lines, so
E F(L) ≥ −E[|F(L)| 1_bad] ≥ −β^{1/2} (E F(L)²)^{1/2}. Since E_{Pois}F² is bounded below on [0.95, C+1], this
forces β ≥ ρ(C)² − o(1) ≥ δ0(C) − o(1), contradiction. Hence |Δ| ≥ (δ0 − ε)(p−1) and the bound follows. ∎

Remark (width j0 + 1 ≤ t < 2j0). Hölder instead of Cauchy–Schwarz (|F(x)| ≤ A_F (1+x)^{j0},
E[|F| 1_bad] ≤ β^{1/r} A_F (E(1+L)^r)^{j0/r}, r = j0 + 1) needs only t ≥ j0 + 1, with δ0 ≈ 10^{−15}..10^{−22}
for C = 4..7 (`out/cert_margins.txt`, column delta0_H): existence only.

Which of S1, S2 is stronger: S1 needs t ≥ r(K) ≈ 3.4K + O(1) but no cap and gives Z_r(K) ≈ e^{−K} (0.13 at K = 2);
S2 works from t = 8 (C ≤ 7) with δ0 ≤ 0.022. At the window centre |S| ≈ 2p..3p (K ≈ 2..3), S1 is better as soon
as t ≥ 9.

## 5. Transfer to other groups (Singer) — solid, conditional

The proofs of L1, L2 (abelian H), S1, S2 use about H only: (MH_r) for a family 𝓛 of lines with every point on
≤ λ|𝓛|/p lines of 𝓛, every H-invariant X with |X| ≤ Kp has 𝓛-averaged factorial moments μ_X^j + o(1) for j ≤ r,
uniformly. Under (MH_r) S1 and S2 hold with 𝓛 in place of the generic lines and constants divided by λ. For a Singer
subgroup (cyclic, semiregular on points and lines) take 𝓛 = all lines (λ = 1, no side correction). (MH_r) for
Singer subgroups of unbounded order and index is open (W28 Prop. S conditional; the W59 Singer track). So: **any
Singer analogue of Theorem B gives the stability statements for free**.

## 6. Weaker notions do not suffice — solid

**R1 (fractional invariance is vacuous).** For a (1..C)-set S, Σ_{P∈ℓ} f(P) = mean_h |S ∩ hℓ| ∈ [1, C] for every
line ℓ: f is an H-invariant fractional (1..C)-function. The constant function 2/(p+1) is invariant under all of
PGL(3,p) and has all loads 2. Any hypothesis phrased through fractional invariant objects holds for every set.

**R2 (density increment is automatic).** For any S, S* = H·(S ∩ torus) is H-invariant, contains S ∩ torus, and
|S*| ≤ |H| |S|. The relative density of S in S* is ≥ 1/|H| = e/(p−1), against the global density
|S|/(p²+p+1) ≤ C/p (1+o(1)) for a (1..C)-set: an increment by a factor ≥ e/C for every set. Vacuous as e → ∞.

**R3 (correlation barrier).** Let S_1 be any (1..c)-set of PG(2,p) and H = H_{s,t}^{(e)}. Let W be m H-orbits of
torus points (each on a curve y^s = κ x^t with gcd(s,t) = 1). A line meets each orbit in ≤ t points (a generic line
in the roots of y_c a^t − α x_c a^s − β; a line through a vertex in ≤ t points; a side in none). So
S = S_1 ∪ W is a (1..c + mt)-set, f = 1 on W, and
E_H(S) ≥ Σ_{P∈S} f(P)/|S| ≥ |W|/|S| ≥ m(p−1)/(e(c + mt)(p + 1)) = (1 − o(1)) m/(e(c + mt))
(|S|(p+1) = Σ_ℓ L_S(ℓ) ≤ (c + mt)(p² + p + 1)).
Consequence: let 𝒦_η = {(1..C)-sets S with E_H(S) ≥ η for some H in a class containing H_{s,t}^{(e)}}. A theorem
"𝒦_η is empty for p large" with η < (1 − o(1))/(eC) implies (m = 1) c(PG(2,p)) > C − t, i.e. it contains the full
NO statement for cap C − t. So correlation-level conclusions (fixed η, bounded index) cannot be the output of
Strategy 2 unless Strategy 1 is the whole problem. Combined with S1/S2: the admissible notion lies between
"E_H ≥ 1 − δ0/(4C)" (excluded by S2) and "E_H ≥ 1/(eC)" (not excludable without solving NO). The one-sided version
is the same: S_1 ∪ W has a fraction |W|/|S| ≈ 1/(e(c+t)) inside an invariant set, while S1 only excludes a fraction
> 1 − Z_r(K)(p−1)/|S| inside.

## 7. Where it fails at q = 27 (and q = 3^r) — solid / data

S1 and S2 rest on Theorem B, which needs a **prime field with p > t** (tame S_t monodromy) and **t ≥ r** (S1) or
**t ≥ 2j0 = 8** (S2, C = 4). At q = 3^r:
- The cap-4 two-graph sets {y = ±x³} ∪ {two vertices} (|S| = 54 at q = 27) are exactly H_{1,3}-invariant: d_1 = 0.
  Here t = 3 = char (additive trinomial, moments (2, 4, 8, 8) instead of Poisson (2, 4, 8, 16), W59-S1-torus §6)
  and t < 8. This is the failing step, and it persists: at q = 243 the orbit-level optimum for H_{1,3}, C = 4 is
  V = 0 again (`out/run_grid.log`).
- q = 27 also has cap-4 sets invariant under the full-order groups H_{1,5} and H_{1,8} (|S| = 55, all three
  vertices, line-load histogram {1: 468, 2: 3, 3: 78, 4: 208}, the histogram of the two-graph set plus the third
  vertex; projective equivalence not tested) (`scripts/q27_check.py`, `out/q27_check.txt`). These do **not**
  persist: at q = 243 the least violation over H_{1,5}- and H_{1,8}-invariant sets (side orbits allowed) is
  V = 240 > 0, CP-SAT OPTIMAL (`out/run_grid_with_sides.log`, uncertified). So for t = 5, 8 the step that fails at
  q = 27 is the size condition (Weil error t^j e^{j−1}/√q ≫ 1, and p = 3 < t), not a structural one; the persistent
  char-3 family is the width-3 = char class, which S1/S2 exclude by hypothesis.
- q = 9: H_{1,3} again gives V = 0 (cap 4); H_{1,2} (index 2) too (`out/run_grid.log`).

## 8. Numerics

**8.1 Constants** (§3, §4): `out/bonferroni_table.txt`, `out/cert_margins.txt`.

**8.2 Least violation of invariant sets** (`scripts/orbit_violation.py`, `scripts/run_grid.sh`,
`out/run_grid.log`; X ranges over unions of H-orbits of torus points and vertices; V_C(X) = Σ_ℓ dist(L_X(ℓ),
[1, C]) over all lines; every (1..C)-set S has |S Δ X| ≥ V_C(X)/(q+1); CP-SAT 1 worker, 6 s, 20 s at q = 243).
v := V/(q(q+1)) (a lower bound on d/q when OPTIMAL; otherwise the best value found, an upper bound on the
minimum V only):

| q | C = 4: v for H_{1,3}, H_{1,4}, H_{1,5} (e = 1) | C = 6: same | status |
|---|---|---|---|
| 9 | 0 (H_{1,3}) | — | OPTIMAL |
| 27 | 0, 0.172, 0 (also H_{1,8}: 0) | — | OPTIMAL |
| 243 | 0, ≤ 0.186, ≤ 0.190 (with side orbits: 0, 0.0040, 0.0040 OPTIMAL, i.e. no invariant cap-4 set) | — | see §7 |
| 31 | 0.136, 0.151, 0.130 | 0.0101, 0, 0 | OPTIMAL |
| 61 | 0.151, ≤ 0.163, ≤ 0.144 | 0.021, 0.016, 0 | OPTIMAL except ≤ |
| 101 | ≤ 0.16, ≤ 0.17, ≤ 0.17 | ≤ 0.029, ≤ 0.039, ≤ 0.027 | FEASIBLE |
| 151 | ≤ 0.16, ≤ 0.18, ≤ 0.18 | ≤ 0.042, ≤ 0.048, ≤ 0.046 | FEASIBLE |

e = 2, 5 rows are in the log (mostly FEASIBLE, bound 0: no information on the minimum). Reading: at C = 4 the
optimal invariant sets at primes stay ≈ 0.13–0.15 q points away from every (1..4)-set (exact at p = 31, 61;
the best found values at 101, 151 are in the same range), while q = 9, 27, 243 give 0 for H_{1,3}. At C = 6 the
invariant (1..6)-sets present at p = 31 and 61 (W59-S1-torus §7.2) are not found at 101, 151 within 6 s (heuristic:
search, not exhaustive), and the best violation grows (v ≈ 0.01 → 0.04). Order of magnitude consistent with S2
(δ0(4) = 0.022, δ0(6) = 0.009, far below the observed values; S2 is not tested at these p, p0 is astronomical).
Point-level check (`scripts/point_repair.py`, `out/point_repair.txt`): p = 31, H_{1,3}, C = 5, X optimal
invariant (V = 50): CP-SAT proves |S Δ X| ≥ 12 = 0.39q for every (1..5)-set S (uncertified bound; counting bound
only 1.6) and finds none within 90 s.

**8.3 Stored witnesses** (`scripts/witness_energy.py`, `out/witness_energy.txt`, `out/witness_energy_summary.txt`;
58 stored prime witnesses with p ≤ 103, C = 5..14; all cyclic subgroups of the coordinate torus; lower bound
d_1/p ≥ |S|(1 − E_H)/p from L1):

| threshold | median E_H (witness) | median E_H (same set, random torus) | witnesses with E_H ≥ 0.5 | median lower bound d_1/p |
|---|---|---|---|---|
| \|H\| ≥ √p | 0.174 | 0.169 | 22 (16 exactly invariant: \|H\| = 7, 14 F21 sets at 29, 43; p53 "mm" set, \|H\| = 52) | 2.64 |
| \|H\| ≥ (p−1)/4 | 0.143 | 0.127 | 19 | 2.70 |
| \|H\| = p − 1 | 0.113 | 0.101 | 4 (p = 7, 11, 19 small; p53_K6_mm_4 exactly invariant) | 2.78 |

Apart from the witnesses with E_H ≥ 0.5 (sets built as exact unions of orbits of their search group: order 7 or 14
at p = 29, 43, one full-order cap-6 set at p = 53, a small-p member of the class; and three tiny-p sets at
p = 7, 11, 19), every witness has d_1/p ≥ 1.27 for every cyclic H ≤ T with |H| = p − 1 (≥ 1.71 for |H| ≥ √p),
i.e. it is as far from invariant as its own size allows, and its energies sit at the random-torus level. Limitation: only the coordinate torus (the one the searches used); other tori sampled only
as baseline.

## 9. How this plugs into the chain

- **Strategy 1 (stability form).** Class K_robust(C, ε) = sets with d_1(S, H) < δ0(C)p − 3C for some H = H_{s,t}^{(e)}
  with t ≥ 2j0(C), t^{2j0} e^{2j0−1} ≤ p^{1/2−ε} (S2), or with |S \ S''| < Z_r(K)(p−1) for an H-invariant S'' of
  ≤ K(p−1) torus points, t ≥ r (S1). Statement: no (1..C)-set in K_robust for p ≥ p0.
- **What Strategy 2 must output** (the "single conjecture"): *every (1..C)-set of PG(2,p), p large, is
  δ0(C)p-close (Hamming) to an H-invariant set with H in the S2 range* (or the one-sided S1 form). Then
  conjecture + S2 ⇒ c(PG(2,p)) → ∞ is immediate. Through L1–L2 the conjecture may equivalently produce energy
  ≥ 1 − δ0/(4C), or an approximate stabiliser Sym_δ(S) ∩ H of density θ with δ < θδ0/(4C) (index e/θ still in
  range).
- **Honest assessment.** R3 shows that any weaker conclusion (correlation η < 1/(eC), density increment,
  fractional) is useless, and S1/S2 show that the strong conclusion forces positive-fraction defects, i.e. the
  conjecture asserts that bounded-load sets are within o(1)·|S| of random-like invariant sets. The stored
  witnesses (p ≤ 103) are at distance ≥ 1.27p from every full-order coordinate-torus class, apart from one
  p = 53 set built in that class and three sets at p ≤ 19 (§8.3). So the conjecture is not
  supported by data; S1/S2 only fix the target precisely.
- **Step that fails at q = 27:** the hypotheses of Theorem B (prime p > t, t ≥ 8 resp. t ≥ r); the cap-4 sets at
  q = 3^r are H_{1,3}-invariant with t = 3 = char, d_1 = 0 (§7).

## 10. Labels and novelty

- Solid: L1, L2 (standard: projection onto invariant functions; Kneser), S1, S2 (with Theorem B of W59-S1-torus as
  input), positivity of δ0(C), R1, R2, R3, §7 counts at q = 27.
- Solid (numerical constant): the values of δ0(C), Z_r(K).
- Data: §7 q = 243, §8.2, §8.3 (CP-SAT uncertified; FEASIBLE/UNKNOWN = no information on optimality).
- Heuristic: the reading of §8.2 at p = 101, 151; the assessment in §9.
- Not claimed: anything for width t < 8 (S2) or t < r (S1), index beyond the Theorem-B range, Singer subgroups
  (conditional, §5), or tori other than the coordinate torus in §8.3.
- Novelty (corrected, errata 2–3): S1 is **not found in the repo / literature read**; S2 and R3 are repeats in
  substance (W59-S2-conjecture Lemma R + R2; union barrier). Original wording: S1, S2 and R3 are not found (AGY arXiv:2510.15332 v2 re-read for this
  note, Thms 1.2, 1.3, 1.4, 3.1 and eq. (3.2); W28, W30, W31, W35, W59-S1-torus). L1 and L2 are standard. The
  bounded-e, bounded-t case of S1 is AGY Thm 3.1 (proof) plus counting.

## Files

- `scripts/ff.py` — finite fields GF(q) (prime or prime power) and PG(2,q) incidence.
- `scripts/cert_margins.py` — ρ(C), δ0(C) (CS and Hölder). `out/cert_margins.txt`.
- `scripts/bonferroni_table.py` — z_r, Z_r(K). `out/bonferroni_table.txt`.
- `scripts/orbit_violation.py`, `scripts/run_grid.sh` — least violation of invariant sets. `out/run_grid.log`,
  `out/orbit_violation_torus_q*.txt`; first run with side orbits allowed (a side line wins): `out/run_grid_with_sides.log`.
- `scripts/q27_check.py` — q = 27 H_{1,3}, H_{1,5}, H_{1,8} cap-4 sets. `out/q27_check.txt`.
- `scripts/point_repair.py` — point-level distance test. `out/point_repair.txt`.
- `scripts/witness_energy.py` — torus energies of stored witnesses. `out/witness_energy.txt`, `out/witness_energy_summary.txt`.

## TRIED_LOG entry draft

```
### W59-S1-robust — Almost-invariant sets: stability version of Strategy 1 (torus subgroups)
- **Wave / dir:** wave 59, notes/research/2026-12-13_wave59_s1_almost_invariant
- **Direction:** NO (structured class, Strategy 1, stability form for the Strategy-2 bridge)
- **Method & exact parameters:** notions compared: Hamming d_1(S,H), energy E_H, L^2 mass on H-invariant functions
  (L1, factor 4), approximate stabilisers (L2, Kneser, index <= 1/theta); one-sided S1 = Bonferroni on Theorem B
  (W59-S1-torus) + counting (each point on <= p-1 generic lines); two-sided S2 = facet functionals of the moment
  polytope + Cauchy-Schwarz on bad lines (moments up to 2 j0). Constants: Z_r(K) table, rho(C) on [0.95, C+1].
  Tests: orbit-level least violation (CP-SAT, 6 s) for H_{1,3}, H_{1,4}, H_{1,5}, e in {1,2,5}, C in {4,6},
  p = 31, 61, 101, 151; controls q = 9, 27, 243; point-level CP-SAT at p = 31; energies of 58 stored prime witnesses
  (p <= 103) over all cyclic subgroups of the coordinate torus.
- **Outcome:** Solid: S1 (no cap): t >= r, t^r e^{r-1} <= p^{1/2-eps}, |S''| <= K(p-1) => blocking S has
  |S \ S''| >= (Z_r(K)-o(1))(p-1) (Z_7(2) = 0.13, Z_9(3) = 0.037); S2: t >= 2 j0(C) => every (1..C)-set has
  d_1(S,H) >= (delta0(C)-o(1))p - 3C, delta0 = 0.022, 0.016, 0.0094, 0.0017 (C = 4..7); transfer to any group with
  a moment theorem (Singer conditional). R1 fractional invariance vacuous, R2 density increment automatic (factor
  e/C), R3 correlation barrier: S_1 u (one H-orbit) is a (1..c+t)-set with E_H >= 1/(e(c+t)), so NO for E_H >= eta,
  eta < 1/(eC), contains the full problem. Beyond AGY 2510.15332: fraction independent of the number of curves (Ke)
  and degree t; AGY Thm 3.1 (eq. 3.2) covers bounded e, t. q = 3^r: two-graph sets H_{1,3}-invariant (t = 3 = char),
  d_1 = 0 at q = 27, 243; q = 27 H_{1,5}, H_{1,8} cap-4 sets do not persist to q = 243 (OPTIMAL V = 240). Data:
  torus+vertex invariant sets (side orbits excluded) >= 0.13q points from any (1..4)-set (p = 31, 61); with side
  orbits the bound is vacuous at p <= 61; witnesses d_1/p >= 1.27 for full-order coordinate-torus cyclic groups
  except 4 sets (p = 7, 11, 19, 53), 22 exceptions for |H| >= sqrt(p); S1/S2 range empty at p <= 103. S2 repeats
  S2-conjecture Lemma R + R2, R3 repeats the union barrier; bridge conjecture equivalent to NO_C (review.md).
- **Why it stopped:** finished; the bridge needs Hamming closeness at scale delta0(C) p (or one-sided Z_r(K) p),
  which R3 shows cannot be weakened to correlation, and which the witnesses do not show.
- **Untried variants:** S1/S2 for width 2, 3 at large index (needs the thinned-S_t model moments); Singer subgroups
  once a Singer moment theorem exists; energies of witnesses over all tori (only the coordinate torus done);
  certified (LRAT/exact LP) versions of the p = 31, 61 optima.
```
