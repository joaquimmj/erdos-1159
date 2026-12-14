# Wave 35: higher-order Fourier and linear forms over F_p² for #1159

Status: research memo, reviewed (review.md); no route to proof, a refinement of W30-dichotomy and W12-radon (not a new barrier family): fixed-t systems are below the Conlon–Gowers/Schacht sparse threshold, bounded dense models are line-flat (the fractional model is a YES), and the constructed witnesses at p ≥ 31 are not Fourier-random.

Directory: `notes/research/2026-12-12_wave35_linearforms/` (memo.md, scripts/, data/).
TRIED_LOG id: **W35-linearforms**. Labels used below: **solid** (proved here, or standard with a reference), **heuristic**, **refuted**, **data**.

Scope check. I grepped `TRIED_LOG.md` and `BARRIERS_INDEX.md` for Gowers, true complexity, transference, majorant, Conlon–Fox–Zhao and dense model, and found no entry on them. (Incomplete, per review: the grep missed W30-dichotomy (factorial-moment census, energy as an average of slice energies, Poisson-vs-structure), W30-sumproduct (energy census, Barrier F-energy), W26-arith-momentLP (moment LP feasible to order C), and the BARRIERS rows "Additive energy as a NO lever" and "Poisson-vs-structure dichotomy"; they are cited below.) The rows that come closest are used here, not redone:
- W24: moments, spectral, and "Fourier adds nothing".
- W12-radon: Radon inversion and two-valued rigidity.
- W31-bbm-arcs Lemma R: the Fourier ridge, cyclotomic non-vanishing.
- The W3x affine tomography / Lemma F: Fourier slice decoupling.
- W35-pseudorandom: the TCS dictionary.

Notation:
- S ⊂ PG(2,q), s = |S|, S_aff = S ∩ AG(2,q), f = 1_{S_aff} on F_q², N = q².
- X = load of a uniformly random line; κ = E X = s(q+1)/(q²+q+1).
- Every q here is p or 3^r. Characters are χ_ξ(x) = ω^{Tr(ξ·x)}.

## 0. Summary

1. **The fixed-parameter system has true complexity C−1 (solid for p > C; standard).** For distinct t_i, the C+1 forms Ψ_t: (x₀,x₁) ↦ (1−t_i)x₀ + t_i x₁ are controlled by U^C and no lower Gowers norm (Gowers–Wolf power criterion plus Vandermonde; for t_i = i this is the textbook (C+1)-AP case).
2. **A single system is below its sparse threshold (solid; known first moment, Conlon–Gowers arXiv:1011.4310, Schacht arXiv:1603.00894).** At density κ/p = N^{−1/2} < N^{−1/C}, a random set contains κ^{C+1}p^{3−C} non-degenerate (x₀ ≠ x₁) copies of Ψ_t in expectation. For C ≥ 4 this tends to 0. No counting or transference lemma for one linear system can produce a (C+1)-secant in the window. Only the union over all t has a main term of order p². That union is not a linear-forms system: it is the bilinear pattern x + t·v. Its count is exactly the line factorial moment Σ_ℓ (X_ℓ)_{C+1}.
3. **Gowers norms U^k, k ≥ 3, are degenerate at density N^{−1/2} (solid but trivial; data).** Every S ⊂ F_p² of size κp has ‖1_S/δ‖_{U³}⁸ ≥ p²/κ⁴, coming from the degenerate cubes with h₃ = 0. Measured values: 35, 81, 60, 255 for the witnesses at p = 11, 23, 29, 41, against 40, 82, 60, 184 for random sets (3 samples). With 12 random samples (review) p = 41 gives random 185.2 ± 2.4, so the witness is at z ≈ +29; p = 11 and 23 are within 1.3σ. So absolute U^k-uniformity of f/δ carries no information at this density; sparse transference uses ν-relative norms instead, so this is not by itself an obstruction to transference.
4. **Dense models are line-flat (solid).** For any g: F_p² → [0,1], Var_ℓ A_g(ℓ) = (E g² − (E g)²)/(p+1) ≤ 1/(4(p+1)). Here A_g(ℓ) is the average of g on the line ℓ. The sparse function f/δ has Var_ℓ A = (p/κ − 1)/(p+1) → 1/κ. So every dense-model or transference step (Green–Tao–Ziegler, RTTV, Conlon–Fox–Zhao) discards the entire line-load distribution, which is the only thing the cap and blocking conditions talk about. The fractional model g ≡ κ/p has every line load equal to κ ∈ [1,C]. It is a perfect YES.
5. **A deficit identity for padded majorants (solid as algebra, in expectation over R).** Take U = S ⊔ R with R random and |U| = λq, so the relative density is α = κ/λ. The averaged linear-forms statistic of ν_U at order C+1 deviates from the random value by
   Σ_{j=3}^{C} C(C+1,j)(m_j−1)α^j(1−α)^{C+1−j} − α^{C+1}.
   Here m_j = r_j = E(X_S)_j / E_rand(X)_j, relative to the uniform s-subset baseline (corrected in review: with m_j = E(X_S)_j/κ^j one has m₂ ≠ 1, e.g. 0.84 for Baer). The term −α^{C+1} is exactly the main term that the counting lemma would have to produce. The terms with j ≥ 3 are larger as soon as r₃ ≠ 1, and r₃ ≠ 1 holds in every witness tested: |r₃ − 1| = 0.0025 to 0.10 at primes. Even if r_j = 1 for all j ≤ C, the error is of the same order as the signal. The measured padded-majorant numbers do not test this (see §4). This answers the question of a natural majorant. Every natural majorant I checked fails:
   - ν ≡ 1 has relative density κ/p → 0.
   - Random-padded majorants have exactly the deficit above.
   - Majorants at density about 1/p fail the fixed-t condition (item 2).
6. **The inverse-theorem side gives no lever (data; tests a hypothetical lemma "cap ⇒ large Fourier coefficient", which nobody in the repo had claimed).**
   - Prime witnesses (p = 11 to 151, C = 4 to 8) have max_{ξ≠0}|f̂(ξ)| between 0.77× and 1.35× the random mean: no Fourier coefficient of density-increment size (max ≤ 1.35× random ≈ √(s log N) ≪ εs).
   - Their normalised additive energy (U² norm⁴) is between 0.94× and 1.11× random. Corrected in review (30 random sets): the constructed witnesses at p ≥ 31 are **not** Fourier-random: energy z = +9.5, +11.4, +14.6, +43.6, +25.8 at p = 31, 41, 59, 101, 151 (an excess of 3–10 %), and Fourier-max z = +2.6, +4.1, +3.8, −3.4 at p = 41, 59, 101, 151. The search witnesses at p ≤ 29 are at or below random (energy z = −2.5, −1.0, −0.9 at p = 11, 23, 29). The excess is probably due to symmetry or construction (octa, kr); it refines W30-sumproduct (p ≤ 19 only).
   - They have no vanishing coefficient. This is forced at primes: a slice coefficient vanishes only on a constant-load class (cyclotomic, as in Lemma R), and the witnesses have no such class.
   - At q = 9 and 27 the YES sets fall on both sides of the structure/randomness dichotomy (a repeat of the W30-dichotomy / W31-entropy contrast). The Baer subplane has energy 3.6× random, 72 vanishing coefficients and Fourier max 1.6×. The two-graph at q = 27 has energy 2.8× and Fourier max 1.48×. The Hermitian unital at q = 9 is Fourier-pseudorandom: energy 0.97×, Fourier max 0.69×, no vanishing coefficient.
   - So neither branch of a Fourier dichotomy can carry a NO proof.
7. **ROUTE TO PROOF: no.** In this lens the cap and blocking data reduce to the joint integrality of the p+1 Radon slices, which is known affine tomography (refinement of W30-dichotomy and W12-radon). Every Gowers-norm, counting, inverse or transference tool acts only through bounded test functions or through sparse counting below the known threshold. The first kind is blind to line-level data (item 4). The second is below the Conlon–Gowers/Schacht threshold (item 2). See §6.

## 1. The system and its true complexity

**1.1 Two formulations.**
- *Fixed t* (t₀ = 0, t₁ = 1, distinct t₂..t_C): Λ_t(f) = E_{x₀,x₁∈F_p²} Π_{i=0}^{C} f((1−t_i)x₀ + t_i x₁). There are C+1 linear forms in 2 vector variables.
- *Union*: S is C-capped iff Λ_t(f) restricted to x₀ ≠ x₁ vanishes for every t with distinct entries. Equivalently, the following vanishes:
  Λ^{∪}(f) := Σ_t Λ_t = p^{−4} Σ_{ℓ affine} (X_ℓ)_{C+1}·(const).
  This is the configuration x + t_i v with v ∈ F_p², t_i ∈ F_p. Since t_i·v is bilinear, it is not a linear-forms system over F_p².

**Prop 1.2 (true complexity; solid for p > C; standard: for t_i = i it is the (C+1)-term AP, Green–Tao, Gowers–Wolf).** For distinct t_i, the system Ψ_t has Cauchy–Schwarz complexity C−1 and true complexity C−1, in the sense of the Gowers–Wolf power criterion: s is the least integer such that no L_i^{s+1} lies in the span of the other L_j^{s+1}.

*Proof.* The forms are L_i = (1−t_i)X + t_iY. They are pairwise independent because the t_i are distinct. In two variables any two independent forms span everything, so each Cauchy–Schwarz class must be a singleton, which gives CS complexity C−1.

For the true complexity: L_i^{s+1} ∈ Sym^{s+1}(F_p²), which has dimension s+2 when p > s+1. By Vandermonde, any s+2 distinct powers are independent.
- If C ≤ s+1, all C+1 powers are independent, so L_0^{s+1} is not in the span of the others.
- If C ≥ s+2, the other C powers span Sym^{s+1}, so L_0^{s+1} is in that span.
- Hence the least s is C−1. ∎

Applicability of the Gowers–Wolf / Green–Tao counting theorems to F_p² with p → ∞ (dense case) is standard via the Z_N² theory. I label that step heuristic only because I did not re-check the exact reference.

**Remark 1.3 (heuristic).** For q = 3^r and C ≥ 3 the hypothesis p > C fails anyway ((aX+bY)³ = a³X³ + b³Y³), so the theory says nothing there.

**Prop 1.4 (below threshold; solid; the known first moment behind the sparse-random k-AP threshold n^{−1/(k−1)}, Conlon–Gowers arXiv:1011.4310, Schacht arXiv:1603.00894, with k = C+1 and density N^{−1/2} < N^{−1/C}).** Fix t with C+1 distinct entries. A uniformly random set of density δ = κ/p contains E = p⁴δ^{C+1}(1+o(1)) = κ^{C+1}p^{3−C} ordered non-degenerate copies of Ψ_t (x₀ ≠ x₁). The diagonal x₀ = x₁ contributes κp degenerate copies, which dominate and must be excluded.
- A relative counting lemma with a 0/1 majorant ν of density about 1/p would have to predict about E non-degenerate copies in ν.
- For C ≥ 4, E < 1 once p^{C−3} > κ^{C+1} (for C = 4: p > κ⁵). A non-negative integer count whose expected value tends to 0 is 0 for most such ν, so it cannot match the dense-model prediction in relative terms. So the linear-forms condition fails at fixed t for every 0/1 majorant of that density.

Summing over the roughly p^{C−1} parameter classes restores a main term of order p², but the sum is the union pattern, not a linear system.

## 2. Gowers norms at density N^{−1/2}

**Prop 2.1 (solid).** Let A ⊂ F_p² with |A| = κp and δ = κ/p. Let Q_k be the number of k-cubes (x, h₁..h_k) with all 2^k vertices in A. Then:
- Q_k ≥ Q_{k−1}, by taking h_k = 0.
- Q₂ = E(A) ≥ |A|⁴/p², by Cauchy–Schwarz.
- Therefore ‖1_A/δ‖_{U³}⁸ = Q₃/(p⁸δ⁸) ≥ Q₂/κ⁸ ≥ p²/κ⁴ → ∞.
- For k ≥ 3 the normalised U^k norm is unbounded for every set of this size.
- For k = 2: ‖1_A/δ‖_{U²}⁴ = E(A)N/|A|⁴ ≥ 1, with random value about 1 + 2/κ_aff² + …, coming from the degenerate solutions.

So only Fourier uniformity (U² up to the trivial degenerate part) carries information at this density. The cap system needs U^C (Prop 1.2).

**Data (moments_u3_out.txt).** Normalised U³ values, witness / random / lower bound p²/κ⁴:

| p (C) | witness | random | p²/κ⁴ |
|---|---|---|---|
| 11 (4) | 35.1 | 39.9 | 11.1 |
| 23 (5) | 81.4 | 82.3 | 23.7 |
| 29 (5) | 59.8 | 59.9 | 17.8 |
| 41 (5) | 255.5 | 184.0 | 53.7 |

The values grow like p², as predicted. Corrected in review (12 random sets): p = 11 and 23 are within 1.3σ of random, but at p = 41 the witness is at z ≈ +29 (random 185.2 ± 2.4, range 180.6–190.7); the 3 random samples used here were too few.

## 3. Collapse of the union system to Radon slices

**Prop 3.1 (solid; not new: W3x Lemma F, W12-radon and the tomography rows; its energy form is W30-dichotomy Lemma 5).** Index a parallel class d by its normal ξ_d. Write L_d(c) = |S_aff ∩ {ξ_d·x = c}|. Then:
- f̂(uξ_d) = L̂_d(u). This is the projection–slice identity: χ_ξ is constant on the lines ξ·x = c.
- The radial lines through 0 partition F_p² \ {0}, so the p+1 slices are disjoint in frequency.
- Σ_ℓ (X_ℓ)_k is a sum over d of 1-D quantities of L_d.
- The only coupling between slices is Booleanity: for every point x, Σ_{ℓ∋x} X_ℓ = s + q·1_S(x). In Fourier terms this is f̂ * f̂ = N f̂, and each pair of slices (d, d') contributes exactly one term to each frequency of a third slice.

**Prop 3.2 (line moments are controlled by the Radon-L² norm; solid; a classical incidence identity, used here as a transference obstruction).** For any h on F_p², Σ_ℓ (Rh(ℓ))² = pΣh² + (Σh)², summed over the p²+p affine lines. Hence:
- Var_ℓ A_h = (E h² − (E h)²)/(p+1).
- For bounded f, g with E f = E g, |E_ℓ A_f^k − E_ℓ A_g^k| ≤ k·(E_ℓ |A_{f−g}|²)^{1/2} = O(k/√p).
- So in the dense world every [0,1]-function has line moments (E g)^k + O(k²/p) (second-order Taylor). This is item 4 of the summary. Substance known: the fractional / LP relaxation is feasible (W26-arith-momentLP, the R1 rows); the new part is only the explicit transference phrasing.

The sparse f/δ has Var_ℓ A = (p/κ − 1)/(p+1) ≈ 1/κ. The dense-model theorem only fools test functions bounded by O(1), while the normalised line indicator p·1_ℓ has sup norm p. This is why every transference loses the line data.

**Prop 3.3 (prime-specific, cyclotomic; solid, not new).** At a prime p, the coefficient f̂(uξ_d) with u ≠ 0 vanishes iff L_d is constant, because Φ_p is the minimal polynomial of ζ_p. Data: 0 vanishing coefficients at every prime witness, and 0/(p+1) constant classes. At q = 9 (Baer) there are 72 vanishing coefficients and 6/10 constant classes. This is the only place where primality enters the lens, and it is the content of Lemma R / L1 in W31.

## 4. Majorants and the deficit identity

**Prop 4.1 (Vandermonde for falling factorials; solid).** Per line, (X_S + X_R)_k = Σ_j C(k,j)(X_S)_j(X_R)_{k−j}.

Suppose R is independent of S, with Poisson-like factorial moments μ_R^{k−j}(1 + O(k²/μ_R + k/p)). Let λ = κ + μ_R and α = κ/λ. Then the normalised k-th line statistic of ν_U (the averaged linear-forms condition) equals:

1 + Σ_{j=3}^{min(k,C)} C(k,j)(m_j − 1)α^j(1−α)^{k−j} − Σ_{j=C+1}^{k} C(k,j)α^j(1−α)^{k−j} + (finite-size terms).

The j = 1, 2 terms vanish because m₁ = m₂ = 1. That is exactly the two moment identities: r₁ = r₂ = 1 in the data.

At k = C+1 the last sum is α^{C+1}, the full Jensen main term of the dense model. Hence:
- Any relative counting lemma that concludes Λ_{C+1}(f) ≥ α^{C+1} − ε needs ε < α^{C+1}.
- The majorant's own error contains −α^{C+1}, plus a term of order C(C+1,3)|m₃−1|α³ that dominates as λ → ∞.
- One could try to correct R so that ν_U has exact Poisson moments up to order C+1. The remaining defect then moves into the 2-blowup and cut-norm conditions, which Prop 3.2 shows cannot hold for line tests.

Here m_j means r_j = E(X_S)_j / E_rand(X)_j (uniform s-subset baseline); only with that definition do m₁ = m₂ = 1 hold (for any s-set, by the two counting identities: a tautology, not data). The raw ratios E(X)_j/κ^j printed in `analyze_out.txt` have m₂ = 0.84–0.97.

**Data (analyze_out.txt and moments_u3_out.txt).** Exact random-normalised factorial moments r_j = E(X)_j / E_rand(X)_j for j = 1..C+1:

| set | r_j |
|---|---|
| q9 Baer | 1, 1, 2.02, 2.54, 0 |
| q9 unital | 1, 1, 0.856, 0.430, 0 |
| q27 two-graph | 1, 1, 1.035, 0.576, 0 |
| p11 | 1, 1, 1.103, 0.664, 0 |
| p23 | 1, 1, 1.021, 0.802, 0.342, 0 |
| p29 | 1, 1, 0.971, 0.718, 0.287, 0 |
| p31 | 1, 1, 1.0025 (review; higher orders not tabulated) |
| p41 | 1, 1, 1.031, 0.835, 0.374, 0 |
| p59 | 1, 1, 0.986, 0.892, 0.692, 0.402, 0.127, 0 |
| p101 | 1, 1, 1.020, 0.976, 0.780, 0.447, 0.136, 0 |
| p151 | 1, 1, 0.973, 0.867, 0.667, 0.405, 0.170, 0.037, 0 |

The witnesses look Poisson up to order about 3 and are truncated above (this census repeats W30-dichotomy and W26-arith-momentLP). The padded-majorant runs (λ = 2C to 8C) give linear-forms deviations of 10⁻² to 10⁻¹ at order C+1, against a target α^{C+1} of 10⁻⁴ to 10⁻¹¹. Corrected in review: these deviations are mostly the Poisson-versus-binomial finite-size offset, which a pure random U shares, and the "S-part" (S+rand minus rand) comes from one sample each and is noise-dominated (p = 23, λ = 10, k = 6: measured +0.018, identity predicts about −0.0036). So the numerics are noise-level and neither confirm nor refute Prop 4.1; an exact E_R computation (cheap via the identity) was not done.

## 5. Inverse side: Fourier data of the witnesses

From analyze_out.txt, using 8 random sets of equal affine size per witness:

| set | max\|f̂\| / random mean | energy / random | vanishing coefficients |
|---|---|---|---|
| q9 Baer | 1.60 | 3.60 | 72 |
| q9 unital | 0.69 | 0.97 | 0 |
| q27 two-graph | 1.48 | 2.79 | 0 |
| p11 | 0.92 | 0.94 | 0 |
| p23 | 0.87 | 0.98 | 0 |
| p29 | 0.90 | 0.99 | 0 |
| p31 | 1.02 | 1.09 | 0 |
| p41 | 1.25 | 1.10 | 0 |
| p59 | 1.35 | 1.06 | 0 |
| p101 | 1.21 | 1.09 | 0 |
| p151 | 0.77 | 1.03 | 0 |

For the q = 9 Baer subplane the random baseline has 10 vanishing coefficients on average.

Corrected z-scores (review, 30 random sets): energy z = −2.5, −1.0, −0.9, +9.5, +11.4, +14.6, +43.6, +25.8 at p = 11, 23, 29, 31, 41, 59, 101, 151; Fourier-max z = +2.6, +4.1, +3.8, −3.4 at p = 41, 59, 101, 151. Independent fields reproduce Baer 3.58× / 72 zeros / 1.61×, unital 0.970× / 0.685× / 0, two-graph 2.78× / 1.46×.

Conclusions:
- **Refuted (test of a hypothetical lemma):** "every (1..C)-set at a prime has a large Fourier coefficient", for C ≥ 4 at p ≤ 151 (p = 11, 23, 29, 151 are at or below random in max|f̂|).
- So the U² inverse theorem yields nothing.
- The witnesses are **not** all Fourier-random: the constructed ones at p ≥ 31 have energy 3–10 % above random at 9.5–44σ (probably construction/symmetry); the small-p search witnesses sit at or below random. This gives no lever in either direction (p = 151 is below random in max|f̂|).
- At 3^r, YES sets occur on both sides of the dichotomy (repeat of W30-dichotomy / W31-entropy).

## 6. Why the route stops (barrier LF)

**Barrier LF.** The following parts are solid; the last step is heuristic.
- (a) Single linear systems are below threshold (Prop 1.4).
- (b) The union pattern is the line-moment functional, which Gowers norms do not control (Prop 2.1). It is controlled by the Radon-L² norm (Prop 3.2).
- (c) Every dense or fractional model is line-flat and is a YES (Prop 3.2, summary item 4).
- (d) Majorant errors are at least the signal (Prop 4.1).
- (e) The witnesses carry no Fourier coefficient of density-increment size (§5); the constructed ones have significant energy excess, which is no lever.
- (f) *Heuristic step:* a NO proof in this lens would have to be a statement about integer slices L_d: F_p → [1,C] that are jointly Boolean-consistent. That is the affine tomography / Radon problem already exhausted in W12-radon, W31 and the W3x tomography rows.

Primality acts only through Prop 3.3, cyclotomic non-vanishing, which is wrong-sided: it restricts constant-load classes, and witnesses have none. Nothing here acts at the window centre |S| ≈ 2p..Cp beyond what the moment identities already give.

A YES construction from this lens would be a level set of a nilsequence or polynomial phase. That is a definable family, which AGY already kills.

**ROUTE TO PROOF: no.**

Novelty (corrected in review): Prop 1.2 is textbook; Prop 1.4 is the Conlon–Gowers/Schacht first moment; Prop 2.1 is trivial; Props 3.1/3.2 are classical; the census repeats W30-dichotomy. What is new: (a) the explicit "every transference loses line data / the fractional model is a YES" phrasing; (b) the padded-majorant deficit identity (Prop 4.1, with m_j = r_j); (c) the U³ numbers. This is a refinement of W30-dichotomy / W12-radon, not a new barrier family. Literature read: arXiv 1305.5440 (Conlon–Fox–Zhao, relative Szemerédi), arXiv 1610.05620 (collinear triples in F_p²), and, after review, Conlon–Gowers 1011.4310 and Schacht 1603.00894.

## 7. Reproduction

Run from the repository root with 1 core and nice 19. Total time is under 5 CPU-minutes.
- `python3 notes/research/2026-12-12_wave35_linearforms/scripts/analyze.py > …/data/analyze_out.txt`
- `python3 notes/research/2026-12-12_wave35_linearforms/scripts/moments_u3.py > …/data/moments_u3_out.txt`

`scripts/gf.py` provides GF(3²) and GF(3³) tables (irreducible polynomials x²+2x+2 and x³+2x+1), PG(2,q) loads, and the trace-character Fourier transform.

Witnesses used:
- From the repo: results/q11_cap4.txt; the W16 cap-5 sets at p = 23, 29; the W4 p31_K5_octa; the sweep sets p41_K5, p59_K7, p101_K7; W24 p151_K8_kr_3.
- Constructed here: the q = 9 Baer subplane PG(2,3) and the Hermitian unital (loads {1,4}); the q = 27 two-graph {(x, ±x³)} plus one ideal point, (0:1:0) or (0:0:1) (without it one line is empty; `twograph27` takes the first ideal point that blocks) (loads {1,2,3,4}).
- Every set was checked to block every line with loads in [1,C].

## TRIED_LOG entry draft

### W35-linearforms — Higher-order Fourier / linear forms / sparse transference over F_p²
- **Wave / dir:** wave 35, `2026-12-12_wave35_linearforms/` (memo.md, scripts/, data/)
- **Direction:** NO (method obstruction), plus a YES-side check of the Fourier dichotomy.
- **Method & exact parameters:**
  - Fixed-t system of C+1 forms in 2 variables: true complexity C−1 for p > C (standard, the (C+1)-AP case).
  - Sparse threshold: κ^{C+1}p^{3−C} non-degenerate copies per system (Conlon–Gowers / Schacht first moment).
  - U^k degeneracy at density N^{−1/2}: ‖1_S/δ‖_{U³}⁸ ≥ p²/κ⁴.
  - Radon-L² identity: dense models are line-flat, Var ≤ 1/(4(p+1)), against ≈ 1/κ for S.
  - Falling-factorial deficit identity for padded majorants (m_j = r_j, uniform s-subset baseline): the error contains −α^{C+1} plus C(C+1,3)(r₃−1)α³.
  - Census: Fourier max, vanishing coefficients, energy, U³ and r_j on 11 sets (q = 9 Baer and unital, q = 27 two-graph, p = 11, 23, 29, 31, 41, 59, 101, 151) against random sets. 1 core, nice 19, < 5 CPU-min.
- **Outcome:**
  - REFINEMENT of W30-dichotomy / W12-radon, not a new barrier family. Props solid; 1.2 standard, 1.4 known (Conlon–Gowers, Schacht), 2.1 trivial, 3.1/3.2 classical; the transfer of the Gowers–Wolf theorem to F_p² is a standard-heuristic step.
  - Prime witnesses: no Fourier coefficient of density-increment size (max|f̂| 0.77 to 1.35× random), 0 vanishing coefficients. NOT Fourier-random at p ≥ 31 (constructed witnesses): energy 0.94–1.11× but z = +9.5 to +43.6 (30 random sets), Fourier-max z up to +4.1; p ≤ 29 search witnesses at or below random. Refines W30-sumproduct (p ≤ 19).
  - r₁ = r₂ = 1 (tautology of the two counting identities); |r₃−1| = 0.0025 to 0.10; r_{C+1} = 0 (census repeats W30-dichotomy, W26-arith-momentLP).
  - U³ grows like p² for every set (≥ p²/κ⁴); at p = 41 the witness is at z ≈ +29 against 12 random sets, at p = 11, 23 within 1.3σ.
  - Padded-majorant numerics: noise-level (shared finite-size offset), neither confirm nor refute the identity.
  - YES sets at 3^r are on both sides: Baer energy 3.6× with 72 zeros; two-graph 2.8×; unital 0.97×.
  - Refuted (hypothetical lemma, never claimed in the repo): "cap ⇒ large Fourier coefficient" at primes. ROUTE: no.
- **Why it stopped:** Barrier LF.
  - Single linear systems are below the known sparse threshold (Conlon–Gowers, Schacht).
  - The union pattern x + t·v is the line-moment functional, controlled only by line data.
  - Every dense model or transference preserves only bounded tests and is line-flat (the fractional model is YES).
  - Majorant error ≥ signal α^{C+1}.
  - What remains is Boolean consistency of integer Radon slices, i.e. known tomography (W12-radon, W31).
  - Primality enters only via cyclotomic non-vanishing (W31 Lemma R), which is wrong-sided.
- **Untried variants:**
  - Polynomial-pattern (Bergelson–Leibman / Peluse-type) degree-lowering for x + t·v with t ranging over F_p, applied to the sparse measure. Expected to hit the same line-flatness obstruction.
  - Sparse regularity with unbounded line tests (L^p-regularity, arXiv 1510.07139) at exponent p.
  - An exact characterisation of which load distributions on [1,C] admit r_j = 1 for j ≤ C−1.
