# Adversarial review: W30-stepanov (memo.md, scripts/, out/)

Scope: I re-derived every labelled claim by hand. Independent code was written from scratch, outside the memo's scripts: own GF(p) rank, own point order, own basis with no normal form, and the (f)^C side computed directly in F_p[X1,X2,X3]. I cross-checked against TRIED_LOG.md, BARRIERS_INDEX.md and PRIOR_ART.md, and looked up the arXiv record of AGY 2510.15332. Compute was about 5 CPU-minutes at nice 19.

## Independent checks run

| check | result |
|---|---|
| Prop 1, Σ X_i^p ∂_iR = R·g as a polynomial identity, and g(L) ≡ s − n_L at every rational L; random 2p-sets, p = 5, 7 | holds |
| Theorem 5, dim V_{C,e}(S) (flag conditions; full bidegree space minus the (P·X) multiples) against dim{A : R·A ∈ (f)^C} computed directly in F_p[X]; p = 3, 5; C = 1, 2, 3; 0 ≤ e < p; 40 random sets | 40/40 equal; dim (f)^C_{C(p+1)+e} = h0(C,e) in all 40 cases |
| e* recomputed: q13_cap5 (2→0, 3→4), q17_cap5 (7→0, 8→9), p17_C5_s33 (3→0, 4→4), p17_C5_s34 (4→0, 5→12), icosa31_p19 (dim V_0 = 3), hesse_p19_C7 (3→0, 4→1), p23_C6_s48 (5→0, 6→7); loads re-checked | all agree with the memo's table |
| Prop 2 window scan, primes < 2000, C = 4..12 | p_C reproduced exactly |

## Per-claim verdicts

- **Prop 1 (Frobenius–Euler): CONFIRMED.** The "only C ≥ 3" consequence is correct: δ_0 on F_p³ has reduced degree 3(p−1). The folklore label is appropriate.

- **Section 1.3 (blindness of rational-point evaluations): REFUTED as stated.** The memo says that "any polynomial identity in R, its Hasse derivatives and Frobenius twists, evaluated only at rational points, is a function of the load vector n" and carries only n mod p. That is false for Hasse derivatives.
  - The order-n_L Hasse derivatives of R at a rational L give its tangent cone (Π_{P∉L} P·L)·Π_{P∈S∩L} ℓ_P. This determines S ∩ L, and hence S, which n mod p does not.
  - Over Z the load vector determines S anyway, because the incidence matrix is invertible over Q. So the only meaningful claim is the mod-p one, and it fails for derivatives of order n_L.
  - The claim is correct for values of R, g and Frobenius twists at rational points, for derivatives of order < n_L (which vanish), and for the fibre/Rédei power-sum form (W18-pseudoG B1).
  - It must not go into TRIED_LOG or BARRIERS as a blanket "all rational-point evaluations are weight-linear".

- **Prop 2 (upper Rédei vacuous): CONFIRMED, but the "solid for every p > p_C" label rests only on a scan to p < 2000. Two required improvements:**
  - (a) Closed-form proof. Put s = (C−1)p + 3 into s² − (C(p+1)+1)s + CN to get p² − (C² − 4C + 5)p − (2C − 6). This is positive for p > C² − 4C + 5. Since (C−1)p + 3 also exceeds the vertex ≈ Cp/2, the window top is ≤ (C−1)p + 2 for all such p. This gives p_C = the largest prime ≤ C² − 4C + 5, which matches all nine scanned values: 5, 7, 17, 23, 37, 47, 61, 79, 101. Prop 2 then holds for every C ≥ 4, not only C ≤ 12.
  - (b) Missing prior art. The non-vacuous upper-lacunary regime s′ ≥ (C−1)p + 3 is the regime of Ball's (k,n)-arc bound in prime planes. The bound is k ≤ (n−1)p + 1 for n ≤ (p+3)/2; it is cited in PRIOR_ART.md and used in an earlier wave, and its exact hypotheses still need confirming from the paper, as TRIED_LOG already notes.
    - Under Ball's hypotheses the upper range is empty for every s, not only in the window.
    - The untried variant "upper-Rédei trimming of window tops for p ≤ p_C" is essentially Ball's theorem, not untried. My scan finds 90 (C, p) pairs with C ≤ (p+3)/2 where the window top exceeds (C−1)p + 1. Example: C = 12, p = 23, window top 263 against 254.
    - The memo must cite this and drop or reword the untried item and the novelty line "Prop 2 … not found in the repo in this form".

- **Lemma 3: CONFIRMED** (Lucas; folklore).

- **Lemma 4: CONFIRMED.** The partial-fractions argument is right. With C ≤ p, n_L − 1 ∈ [0, p−1], so all n_L = 1 except on ℓ∞, giving s ≤ p + C. The q = 9 data is consistent because C = 4 > p = 3 there.

- **Section 3 consequence: heuristic label OK.** The cross-reference "c(PG(2,25)) open (untried item 8)" matches TRIED_LOG: c(PG(2,25)) ∈ {4,5}.

- **Lemma 5: CONFIRMED** (by hand).

- **Theorem 5: CONFIRMED** (by hand and by the independent computation above).
  - The linear-type citation is correct: (f) is perfect of codimension 2 with G_∞, and the Hilbert–Burch syzygies are X and X^{(p)}.
  - The (f) = vanishing ideal of PG(2,p) fact should carry a citation (Mercier–Rolland or any standard source).

- **e* monotonicity, and "e* = 0 iff S lies on a degree-C curve": CONFIRMED.**

- **Prop 6: CONFIRMED.**

- **Lemma 6′: CONFIRMED for one line, but the "Reading" paragraph overclaims.**
  - (i) Off by one. Dependencies appear only for n ≥ C+2, so "absence of trivial dependencies" means n_L ≤ C+1, not n_L ≤ C. The cap is strictly stronger, so "exactly" is wrong.
  - (ii) "Raises e* and never lowers it" is not a theorem. Nothing proves that cap sets are interpolation-generic, and the orbit sets in the memo's own table are cap sets with e* < e0. This must be labelled heuristic.
  - (iii) The memo's own p = 17 controls (out/richline.out) show σ = 0 or 1–3 against "predicted" 2, 5 and 6. In the overdetermined case (conds > h0), dependencies do not lower the rank below h0. The quantity "predicted_lower_bound" counts dependencies, not σ.
  - So "additivity checked numerically" is supported only by the p = 13 rows. The memo should say that Lemma 6′ affects dim V only through h0 − s(e+1) + #deps, and so moves e* by about #deps / (h0(e+1) − h0(e) − s).

- **Theorem 7: CONFIRMED with a proof-gap fix.** "If gcd(c_j) = 1 … Bezout for two coprime members" is not immediate: gcd 1 of the whole family does not give two coprime members. Example: xy, xz, yz. The fix is to take a nonzero c_k and a generic F̄_p-linear combination Σλ_j c_j. For each irreducible factor of c_k, the bad λ form a proper subspace, so a coprime pair exists, and Bezout gives (C+e)². The bound and conclusion are unchanged.

- **Corollary 8 (conditional): label OK, but three edits are required.**
  - (a) The constant must be small. Lines missing Γ(F_p) number about 3^{−d}p², which must beat the Lang–Weil error d^{O(1)}p^{3/2} and the count O(p log² p) of lines through E. With d = C + c·log p this needs roughly c·ln 3 < 1/2. State "c < c₀ (explicit)" rather than "e* ≤ c log p".
  - (b) The conclusion for bounded degree is already in the repo via AGY. BARRIERS_INDEX rows 32–33 (wave 25) use AGY Thm 1.3 / Thm 3.1. Cite those rows rather than "only the abstract was re-read". The new content is only the reduction e* → curve (Theorem 7).
  - (c) In characteristic p, a full-symmetric monodromy hypothesis needs non-strange curves with separable Gauss map. Say so; d < p is the usual sufficient condition, but cite it or keep it as a hypothesis.

- **Data table (Section 4.4): CONFIRMED on the 7 sets recomputed.** The p17_C5_s33 anomaly has a likely mechanism the memo missed. At e = e0 − 1 = 4 the count is an exact tie, h0(5,4) = 165 = s(e+1) = 33·5, so any single dependency (σ ≥ 1) drops e* to e0 − 1. The recomputation gives dim V_4 = 4, so σ = 4. Replace "unexplained" with "tie case h0 = s·e0; the source of the σ = 4 dependencies (stabiliser of order 4?) is not identified".

- **I^{(C)} vs (f)^C remark:** not re-checked; the label "verified" relies on the memo's own run.

- **Section 4.6:** heuristic as labelled; acceptable.

## Novelty wording

- "Not found in the repo or the literature read (AGY abstract only)" is honest but too thin for "main object, new". Theorem 5 with e = 0 gives weights C − n_L on lines, a Segre-type "lemma of tangents" object.
  - Segre's tangent curve for arcs (C = 2) is the classical prototype.
  - Curve results of this kind for lines of a (k,n)-arc weighted by n − |ℓ∩K| exist in the arc / multiple-blocking literature (Ball 1996; Blokhuis–Storme–Szőnyi; Kiss–Szőnyi's book). Only the lemma-of-tangents prototype is certain here.
- Required: change the wording to "not found in the repo; literature check limited; related classical objects (Segre lemma of tangents, (k,n)-arc deficiency curves, Ball 1996) not compared". Do not call Theorem 5 new until that comparison is done.

## Labels and hygiene

- No absolute paths. Scripts locate the repo root relative to their own directory.
- No tooling mentions.
- Labels are mostly accurate, except Section 1.3 (overclaim), the Lemma 6′ "Reading", and Prop 2 "solid" (only a scan before fix (a)).

## REQUIRED edits (before commit)

1. Section 1.3 and the Summary item 1: restrict blindness to values of R/g/Frobenius twists, derivatives of order < n_L, and the fibre power-sum form. Explicitly exclude the order-n_L Hasse derivatives (the tangent cone recovers S ∩ L). Fix the TRIED_LOG draft line "weight-linear blindness of all rational-point evaluations" the same way.
2. Prop 2: add the closed-form proof (p_C = largest prime ≤ C² − 4C + 5, valid for all C ≥ 4). Cite Ball's (k,n)-arc bound as the classical use of the upper lacunary regime. Reword the novelty line and the untried item "upper-Rédei trimming of window tops", which is Ball's theorem.
3. Lemma 6′ "Reading": correct n_L ≤ C to n_L ≤ C+1, delete "exactly", label the paragraph heuristic, and state how dependencies enter dim V. Mention that the p = 17 controls are overdetermined, so σ < #deps there.
4. Theorem 7 proof: replace "two coprime members" with "c_k and a generic F̄_p-combination".
5. Corollary 8: make the constant explicit and small (c·ln 3 < 1/2), cite BARRIERS rows 32–33 (AGY Thm 1.3 / 3.1), and state the non-strange / separable-Gauss-map hypothesis.
6. Novelty: soften the Theorem 5 / e* claim as described in the Novelty wording section.
7. p17_C5_s33: record the exact tie h0(5,4) = s·e0 and dim V_4 = 4.

Optional: add the Moore-determinant identity R·R_{T} = det(X, X^{(p)}, X^{(p²)}) = f·X^{(p²)} (T the complement of S) to relate A to the complement set. Also add a citation for (f) = I(PG(2,p)).

## GO / NO-GO for commit

**GO**, conditional on required edits 1–7. These are wording, label and proof-detail fixes. None of them changes the negative conclusion, and none of the solid results was refuted except the over-broad Section 1.3 claim.

SURVIVES AS ROUTE TO PROOF: no — the upper bound enters only through the complement curve / e*, which is provably ≤ e0 ≈ Cp/(C+1) and equals e0 on every non-orbit prime witness checked. A Bezout or Chebotarev contradiction needs e* ≲ √(Cp/2) or O(log p), and nothing (Lemma 6′ is only heuristic support) gives cap sets any interpolation speciality. The lacunary form is empty throughout the window by Prop 2 and, under Ball's hypotheses, everywhere.
