# Adversarial review of W40-defect-ilp (memo.md, scripts/, data/)

Date: 2026-12-13. Method:
- Every proof in §1–§4 was re-derived by hand.
- The key numbers were recomputed with independent code written from scratch for this review and not stored in the
  repo. It has its own GF(q) for q prime, 9 and 27, with the field axioms checked; it uses the same element encoding
  only so that the index sets load. It has its own PG(2,q) incidence and its own frame: a random R0 ∈ ℓ, a random
  O ∉ ℓ and a random V ∈ S∩ℓ, so it also tests that the results do not depend on the coordinates. It has its own
  exhaustive maximum-aligned-subset search, its own cofactor search and its own rank computation for h_min.
- TRIED_LOG.md, BARRIERS_INDEX.md, W32 deepen.md and review_deepen.md, and W37 memo.md and review.md were checked.
- One arXiv/web search was run. It found nothing on defect-aligned Rédei/power-sum counts.

Compute: about 3 CPU-minutes, nice 19, one core.

Labels: VERIFIED, WRONG, OVERSTATED, UNVERIFIED.

## 0. Verdict

- ROUTE TO PROOF: no. This stands.
- All the mathematics holds as proved statements: Theorem A2*, its Corollary, Prop U in its formal form, Prop E and
  Prop C3.
- The prose overstates three things:
  - the scope of Prop U ("any weights");
  - the claim that prime data sit at the null-model level everywhere. Klein is fully aligned on every line.
  - variant 3 as a new result. It is bookkeeping of removals already reported in W32 and W37, measured against a
    baseline that still contains a spectrum the paper already kills.
- The "A2*" columns of the tables do not use the A2* formula of §1. They use the weaker W37 lower bound
  ā ≥ e + ⌈e/k⌉. With the exact §1 formula, two more q = 9 sets violate A2* formally, and q = 27 violates it on a
  second line class. This strengthens the memo's point, but the tables have to be corrected.
- GO as a barrier/reduction entry after the required edits R1–R7.

## 1. Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Theorem A2*: \|M'\|(ā−h) ≤ h(\|A\|−h) for any H of total degree h vanishing on the secants of the M'-pencils | VERIFIED (hand) | (a) η_Q(Y) = H(y₀−x₀Y,Y) has degree ≤ h. (b) A centre is X + x₀Y − y₀ dividing H, so z ≤ h. (c) The bound is monotone in z when \|M'\| > h. It is characteristic-free. Independent test: on every sampled line of q7_cap4 (57/57), Klein (40), q9_set0 (91/91) and sets_q9[6] (40), h_min ≥ h_need + 1. The minimum gap is 1 at the primes and 2 in characteristic 3. No actual curve violates A2* |
| 1b | Corollary: σ_m = h − ρ_m − (k−1)u_m and \|M'\| ≤ h(p+e−h)/(e−ρ̄−(k−1)ū); d0 = 0 gives (p+2f)/3 = Cor T* | VERIFIED | a_m = e + σ_m since the τ_m = p − σ_m tangents carry one point each. The degree count holds even if a spurious root coincides with a secant intercept. Centre values: (5p+2)/9 at d0 = 0, and slope 8/9 (ρ̄ = 0) to about 1.17 (ρ̄ = d0/2). The s6 numbers 0.5578/0.5558/0.5556 and 0.6738/0.5673 were re-derived by hand |
| 2 | Prop U: the bound is ≥ \|A\|/C; at the window centre \|A\|/C ≈ p/2 | VERIFIED as stated formally. OVERSTATED in prose | a_m ≤ C·#roots ≤ Ch, and min_h max(h,(\|A\|−h)/(C−1)) = \|A\|/C. The centre (Cp+C+1)/2 is the midpoint of the roots of s² − (Cp+C+1)s + C(p²+p+1) = 0. The proof also covers weights bounded by the multiplicity of H(X,m) at c, and H of X-degree below its total degree. It does **not** cover counts in which a pair (Q,m) is weighted by the intersection multiplicity of the dual line of Q with H at (c,m). Bezout bounds those per Q by h, but per m they are not bounded by Ch: a tangent dual line can carry multiplicity up to h. It also does not cover incidences with point sets other than A, such as off-S points. "Any weights / any Bezout count" in §0, §2, the BARRIERS row and the TRIED_LOG entry is therefore too strong (R1) |
| 3 | Prop E (p ∤ k(k−1)): (i) ⇔ (ii) ⇔ (iii) | VERIFIED (hand) for the cofactor-free hypothesis | n−1 = ε + k[n = C], π_j = ψ_j + kφ_j, and Newton inversion for f, d0, h < p. The count of about 5p²/27 conditions against dimension f(f+3)/2 ≈ p²/18 is correct. The equivalence **fails with cofactors**: if Φ(X,m) = E_m·U_m^k, then (π_j − p_j^Φ)/k = φ_j − Σ_{U_m} u^j. That is the power sum of a signed multiset, so the C-secants become fibres of a rational function, not of a curve. §7 and the ROUTE line state the curve reading for "A2 after all four variants", which includes cofactors (R2). The geometric reading at d0 = 2 ("a 3-secant counting as a double tangent") is loose. A double root of Φ(X,m) means R_m lies on the primal conic and the 3-secant is the tangent at R_m, which can happen for at most 2 directions (nit) |
| 4 | Prop C3: char r \| k ⇒ ψ_j = π_j; aligned for d0 < r | VERIFIED | Data recomputed independently (cofactor-free, any V ∈ S∩ℓ, random frames): **q9_set0**: a d0 = 2 line with 8/8 aligned, A2* = 7.43 (here the exact and ⌈e/k⌉ forms coincide, ρ̄ = 1); also 8/8 at d0 = 1 (A2* 5.57). **sets_q9[10]**: 9/9 at d0 = 3. **sets_q9[6]**: 9/9 at d0 = 3. **sets_q9[20]** (s = 20): best is 6/6 at d0 = 4, so not "8 or 9 directions of a line". It is in s3 but missing from the memo table. **q27**: 24/24 at d0 = 5 (w = 1), and also **24/24 at d0 = 3** (w = 3 lines), which the memo does not report |
| 4b | "A2* formally violated (8 > 7.43, 24 > 21.39)"; sets_q9[10]/[6] "9.29 / 9.00" (not violated) | WRONG column definition | s3 `bounds()` computes h(p+e−h)/(e + ⌈e/k⌉ − h), the W37 lower bound on ā, and not the §1 A2* formula. With the exact ρ̄: sets_q9[10] d0 = 3 gives **9 > 7.22** and sets_q9[6] d0 = 3 gives **9 > 7.64**, so both are violated formally. q27 d0 = 5 gives 24 > **20.5**, and d0 = 3 gives 24 > 17.83. The same applies to every "A2*" value in §5: for example q7_cap4 d0 = 5 is 11.67 exact against 17.5 tabulated, and Klein d0 = 6 is 22.0 against 33.0. The ⌈e/k⌉ values are valid (weaker) upper bounds, so no conclusion flips, but the label is wrong (R3) |
| 5 | Prop F: free weights at primes are the multiples of n−1; with free weights the family reduces to Cor T* | DATA as labelled. Scope fine | Not rerun. Two remarks. (a) As defined ("for every set and every line"), one line with nullity 1 already *proves* that no other weight is universally free at that p. What a NO proof needs is freeness on the hypothetical S, which is again an alignment statement. Say so. (b) The s8 "SOLID computation" is exact only at p = 101 and 1009 and for d ≤ 30. At p = 1009 the d = 0 profile is impossible (e ≡ 2 mod 3), so the reported minimum is d = 2 (1.332). Relabel as DATA (exact at two primes) |
| 6 | Variant 1: prime maxima ≤ 4 cofactor-free and ≤ 6 with cofactors, equal to the null model within ±1, except Klein 9 | VERIFIED numerically, OVERSTATED in interpretation | Independent results: q7_cap4 cofactor-free max 4 (d0 = 5) on all 57 lines; Klein cofactor-free max 4 (d0 = 6); near-miss p17 seed1 cofactor-free max 3 on **all** 307 lines (s3 sampled 70), with d0 up to 15. The independent Klein cofactor search (all 121 affine P₁, u = 1) gives **9/9 at d0 = 7 on all 28 lines with w = 3**, **8/8 at d0 = 9 on all 84 lines with w = 1** (all 8 directions with d_m = 6), and 4/4 on the w = 4 lines. So the Klein set is aligned with cofactors on *every* line, at d0 ≈ 0.64–0.82p, far above the parameter count. That is structure (automorphism group of order 168), not a one-line outlier. It does not threaten the barrier, because A2* there is > 2p. But "at primes alignment sits at the null-model level on every available set" and "nothing replaces the congruence at p ∤ k" are contradicted by a prime example of complete alignment (R4) |
| 7 | Bezout data h_min ≥ h_need + 1; asymptotic 0.82p vs 0.54p | VERIFIED (data) / HEURISTIC (asymptotics) | Independent means: q7 gap 2.37 (memo 5.5 − 3.2 = 2.3); Klein gap 1.9 (memo 1.8). The 0.82p figure assumes secant dual points in general position. That is the open question itself, so keep the HEURISTIC label prominent |
| 8 | Variant 3: 328 → 324 (p = 17), 393 → 390 (p = 19), "SOLID mod Ball 1996" | Arithmetic VERIFIED, novelty and attribution WRONG | (a) W32 deepen.md and review_deepen.md row 5: 9-31/61 at p = 17 is **already removed by the paper's Thm poly(c)**. final_status_p17.txt still lists it open, so the 328 baseline is stale by at least one spectrum, and the net new count against the paper is 327 → 324. (b) All removals were reported before: Ball's six in W37 (independently verified in W37 review.md), and 10-31/{60,61} and 11-34/85 in W32. W40 adds no new removal; it is bookkeeping. (c) review_deepen row 6: the W32 kills use the paper's **Lemma T (f = 4)**, not Cor T*. "Exact Cor T* removals" is a mislabel, even though the file is named tstar_certs (R5) |
| 9 | Variant 4: Ball–Gács Conj 2.5 at t = 4, 5 | VERIFIED (partial) | By hand: x ↦ x³ is F₃-linear, so x³ − ax − b has 0, 1 or 3 roots. Line counts 234 + 405 + 117 = 756 = 27·28; incidences 405 + 3·117 = 756; pairs 3·117 = 351 = C(27,2). I(f) = 10 was already verified in W37 review. BG is a prime-field theorem, so the q = 27 test is formal; the memo says "(q in place of p)", which is fine. Prime binomial cases were not rerun |
| 10 | Inherited corrections E1–E6 | VERIFIED as quoted | Matches W37 review.md §5 |
| 11 | Novelty and repeats | OK | TRIED_LOG line 2507 lists exactly these four variants as untried. No earlier entry for A2*, Prop U, E, C3 or F. The memo claims no novelty. The search found nothing on defect-aligned power-sum counts (the nearest is Héger–Nagy arXiv:2409.14213, avoiding secant sizes, which is unrelated in method) |
| 12 | Hygiene | OK with one note | No absolute paths or tooling mentions in memo or scripts. Nothing staged or committed: `git status` is clean, and the directory is hidden by `.git/info/exclude` (`notes/research/2026-12-12_wave40_*/`). That exclude will also hide the directory when it is meant to be committed, so remove the pattern or use `git add -f` (R7) |

## 2. REQUIRED edits

- **R1 (Prop U scope).**
  - In §0 row 2, §2, the BARRIERS row and the TRIED_LOG outcome, replace "any weights / every Bezout/incidence count"
    with: "every count of A-incidences with one dual curve through secants of pencils of one line, unweighted or
    weighted by at most the multiplicity of H(X,m) at the root".
  - Add: "Weights by intersection multiplicity of η_Q (tangencies) and incidences with non-A point sets are not
    covered."
- **R2 (Prop E and cofactors).**
  - In §3, §7, the ROUTE line, the BARRIERS row and the TRIED_LOG "Why it stopped", restrict the dual-curve
    equivalence to the cofactor-free hypothesis.
  - With k-th-power cofactors, the C-secant sets are fibres of a rational function Ψ/U, not of a curve.
- **R3 (A2* columns).**
  - In §3 (C3 table) and §5, either relabel the columns "A2* with ā ≥ e + ⌈e/k⌉ (valid, weaker)" or recompute them
    with the exact §1 formula.
  - With exact ρ̄: sets_q9[10] 9 > 7.22 and sets_q9[6] 9 > 7.64 are violated; q27 is 24 > 20.5 (d0 = 5) and also
    24/24 at d0 = 3 with 24 > 17.83.
  - Add sets_q9[20] (best 6/6, d0 = 4, null 4).
  - Change "q = 9 sets aligned on all 8 or 9 directions of a line" to "on every direction of the best line's d0-class
    (6–9 directions)".
- **R4 (Klein).**
  - In §5, §7, the ROUTE line and the BARRIERS row, replace "Klein 9 (outlier)" and "null-model level on every
    prime set" with: "Klein (p = 11) is aligned with u = 1 cofactors on every line (all 28 w = 3 lines 9/9 at
    d0 = 7; all 84 w = 1 lines 8/8 at d0 = 9), at d0 ≥ 0.64p where A2* > 2p."
  - Weaken "at p ∤ k nothing replaces the congruence" to "no general mechanism is known; structured sets (Klein) can
    align fully at large d0".
- **R5 (Variant 3).**
  - Relabel as bookkeeping (no new removal).
  - Note that 9-31/61 is already removed by the paper's Thm poly(c) (W32), so against the paper p = 17 goes
    327 → 324.
  - Replace "Cor T* removals" with "Lemma T (f = 4) removals of W32".
  - Apply the same corrections in §0 row 8 and the TRIED_LOG outcome.
- **R6 (Labels).**
  - s8 "SOLID computation" → "DATA (exact at p = 101, 1009, d ≤ 30)". Note that d = 0 is impossible at p = 1009.
  - Prop F: add the remark that a single nullity-1 line proves universal non-freeness at that p, but the NO proof
    needs freeness on the hypothetical S.
  - s3 sampled 70 lines at p = 17, 19. Say "sampled" in the table header (the independent full scan of p17 seed1 also
    gives 3).
- **R7 (Hygiene).** Before committing, remove the `notes/research/2026-12-12_wave40_*/` pattern from
  `.git/info/exclude` or use `git add -f`. Otherwise the directory is silently left out.

Nits:
- The d0 = 2 geometric reading (see 3 above).
- The near-miss sets have lines with 0 and 5–6 points. A2 is local to clean pencils, which is correct, but say that
  e = |A| − p is then not the window e.
- The memo's s3 cap d0 ≤ 10 hides Klein's d0 = 9 alignment only in the reporting, not in the maxima.

## 3. GO / NO-GO

GO for the barrier and reduction row, after R1–R7. NO-GO for any claim that alignment is shown to be non-forced at
primes beyond "no mechanism known; generic counts and most prime data at the null level". Klein is a prime
counterexample to "null level everywhere", although only at large d0.

SURVIVES AS ROUTE TO PROOF: no — A2* still needs > 5p/9 + O(d0) cofactor-aligned defect directions on one line, and no A-incidence count via one dual curve can work below |A|/C ≈ p/2. Alignment is not forced at primes except in structured sets at large d0 (Klein, where A2* > 2p). Variant 3 adds no new removals.
