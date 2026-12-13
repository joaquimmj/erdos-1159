# Review of W48-char3-q27 (adversarial)

Reviewer compute: about 22 CPU-min, 1 core, nice 19. Independent code is in the reviewer scratchpad and is not
copied here; the method is described below so that it can be reproduced. It uses its own GF(3^h) tables with a
different modulus (the lexicographically last irreducible: x²+2x+2, x³+2x²+2x+2, x⁴+x³+2x²+2x+2), not `gf3.py`.
No other repo file was edited and nothing was committed.

## Verdict summary

GO as a solid negative computation, with the edits below. NO-GO as a route to proof. I agree with the memo's own
verdict. Every computational claim I re-derived independently came out the same. The headline and the novelty
wording overclaim and must be weakened.

## Per-claim verdicts

1. **Lemma A (additive reduction): CONFIRMED.**
   I re-derived it line by line:
   - Column condition ⇒ G − F is singular.
   - Normalisation: (x, y) ↦ (x/x₀, y − μx), with μ = F(x₀)/x₀, fixes R and ℓ∞ and preserves F_3-linearity.
   - Per-slope case analysis: graph f and graph g are disjoint, so a non-common slope gives load 2 + i_m.
   - Common slopes: disjoint parallel affine hyperplanes, and the third coset forces i_m = 1.
   - The column condition is implied, since Im(G − F) ⊆ W₀.

   The "if and only if" holds. More importantly, the exhaustive results below do **not** depend on Lemma A: I
   checked them by direct line loads.

2. **Exhaustive additive search: CONFIRMED (independent, direct).**
   - Reviewer code: enumerate F_3-linear F with F(1) = 0, keep only those whose graph alone has no line with ≥ 5
     points, then for every pair (F, G) and every b compute all q² non-vertical line loads directly. From these,
     derive the admissible i_m ∈ {0, 1} per slope and count the I with |I| = k. This uses only the normalisation, not
     Lemma A.
   - q = 9: 8 maps; B0(k) counts 48 / 96 / 48 / 0. Matches.
   - q = 27: 390 maps; **0 / 0 / 0 / 0** (full 390² × 27 sweep, about 70 s). Matches.
   - q = 81: 70560 scattered maps with F(1) = 0; 40 image hyperplanes with 1764 maps each. **All** ordered pairs
     with Im F = Im G were checked, with no orbit reduction: min |M_F ∩ M_G| = 8. Since |M_F ∩ M_G| ≤ |I| ≤ 4 and
     Im F = Im G are elementary necessary conditions (re-derived), this confirms 0 B0 sets. Histogram support
     {8, 12, …, 25, 40} agrees with `out/additive_q81.json`.
   - Caveat (wording only): this is a statement about sets that are graph-additive in the chart (R, ℓ∞). That is
     chart-independent for lines through R, because collineations fixing R are semilinear-affine and preserve
     F_3-affinity of graphs. The memo should say so in one sentence.

3. **"All 390 direction sets at q = 27 are PGL-images of □": CONFIRMED.** I independently found 756 images and
   390 / 390 scattered sets among them.
   - This is also classical: every maximum scattered linear set of PG(1, q³) is of pseudoregulus type
     (Lavrauw–Van de Voorde). The memo's "recalled, not used" is fine.

4. **Prop W: CONFIRMED, with a small gap in the written proof.**
   - The bound (q − 2√q − 10)/4 is right.
   - Gap: the case list "g squarefree cubic, or a or c = 0 and g a squarefree quadratic" omits b = 0 (φ(0) = 0) and
     d = 0 (φ(∞) = 0). There g = s²·(linear), so the η-sum is a linear character sum of absolute value ≤ 1 and the
     bound still holds. Add this case.
   - Prop W is a direct Hasse/Weil count of points on y² = s(as+b)(cs+d). It is a standard character-sum
     computation, in the spirit of the algebraic-curve method for intersections of linear sets (arXiv:2004.09441).
   - q = 81 reviewer spectrum over the 531360 elements of PGL(2,81): {0: 80, 14: 1600, 16: 72000, 17: 51200,
     18: 44800, 19: 57600, 20: 166400, 22: 92800, 23: 25600, 24: 19200, 40: 80}. Nondegenerate min is 14 ≥ 13.25.
     Confirmed.
   - Nit: `weil_check81.py` parametrises with a ∈ {0, 1} and b, c, d free, which is not a normalisation of PGL
     (the a = 0 matrices are counted (q−1)-fold). Its 19/20 counts (184000 / 545600) are multiplicities, not
     PGL-element counts. The support and the minimum are unaffected. Say "counts with multiplicity" or fix it.
   - Extra reviewer data at q = 81: 3360 of the 70560 scattered maps are pseudoregulus. Min intersection is 14 for
     pseudo–pseudo pairs, 14 for mixed pairs, and 8 for non–non pairs. So "the min 8 comes from non-pseudoregulus
     sets" is CONFIRMED. The label "LP-type" was not verified by any script and should be dropped or checked.

5. **Lemma E and the unipotent reductions: CONFIRMED.**
   - Regular unipotent: its fixed line through R carries 2 points of S, which cannot be a union of 3-orbits. This
     holds because all lines through R have load 2 for U2.
   - Elation: the axis passes through R, and centre = R is impossible.
   - τ normal form: correct.
   - Horizontal-line counting (2Q orbits < 3Q lines ⇒ i₀ = 1; 3·2 + 1 > 4 ⇒ ≤ 1 orbit per line): correct.
   - The `orbit_sat2.py` encoding matches the model (I read it).
   - Reviewer independent τ-model (CP-SAT, normalisation m₁ = 1 via y-scaling, (0,0) ∈ S): q = 9 SAT instantly,
     with the witness re-checked by a direct line-load check. q = 27: see item 6.

6. **Elation model at q = 27: DATA / UNKNOWN, labelled correctly.**
   - Error in the memo: the "sub-cube Y₃ = {10, 11}" is wrong. `orbit_sat2.py --sub 1` takes the first pair of
     `combinations(range(2, q), 2)`, i.e. Y₃ = {2, 3}, and the JSON `"sub": [30, 31]` are the variable ids of
     o(3,2), o(3,3).
   - Reviewer CP-SAT run on the full τ-model at q = 27 (OR-Tools 9.15, 1 worker, normalisation m₁ = 1 and
     (0,0) ∈ S, no cubes): **UNKNOWN after 600 s**. This independently agrees that the model is hard; V*(27) stays
     open.

7. **Proof-failure analysis (§5): MOSTLY CONFIRMED, overstated in places.**
   - "Fails inside char 3 at h = 3, 4": correct for the **additive graph** ansatz.
   - Consistency with literature: a recent arXiv paper on the intersection of two rank-3 linear sets in PG(1, q³)
     (arXiv:2607.17493, as listed by search, not read in full) states that two maximum scattered linear sets cannot
     meet in exactly 2 or 3 points. For base field F_3 this is consistent with the observed minimum 4 (5 under
     Im F = Im G). It should be cited as the literature counterpart of the h = 3 statement.
   - Prime step = Fact E / W46 Prop B: folklore, correctly labelled.
   - **Overclaim:** "char 3 ⇒ V\* = 0 has lost its only known mechanism" / "no known mechanism left" (lead title).
     The memo itself shows that at q = 9 the τ-invariant (elation) model hits **all** 5 Stab(R)-classes, including
     the non-additive types X3/O. The elation mechanism is strictly wider than the additive one and is **undecided**
     at q = 27. So one known mechanism (elation invariance, non-additive) is still alive. Only the additive
     sub-mechanism is dead.
   - Similarly, "the q = 9 witnesses are a small-h coincidence" is supported only for the type-L (additive)
     witnesses and must be labelled heuristic for the class as a whole.

8. **Repeat check:** not a repeat.
   - It executes the W45-vstar-arithmetic untried variant ("Test char 3 ⇒ V\* = 0 at q = 27 (F_3-linear additive
     ansatz, elation-invariant orbit model)").
   - It extends W34-c1, whose q = 27 family {x³} ∪ {c x³ + dx + e} was already empty. The memo says so.
   - It is related to BARRIERS_INDEX rows W33-type1n ("no type (1,4) set for q = 3^r, r ≥ 3") and W38 (two-graph
     sets at q = 27, which have nonsingular G − F and hence a 1-point column, consistent with Lemma A). Cite both.

9. **Hygiene:** fine.
   - Scripts and outputs are present and reproduce.
   - The `.git/info/exclude` pattern `notes/research/2026-12-13_wave4*/` also hides this review and every other
     wave-4x dir. This is pre-existing and should be noted for whoever commits.
   - The cost extrapolation (≥ 30 CPU-h) is correctly labelled heuristic.

## REQUIRED edits

- R1. Weaken the headline and title. Replace "no known mechanism left" with: "the additive (graph-F_3-affine)
  mechanism is dead at q = 27, 81 (and for pseudoregulus pairs at all q ≥ 81); the wider elation-invariant
  mechanism, which covers all q = 9 B0 classes, is undecided at q = 27". Label "the q = 9 witnesses are a small-h
  coincidence" as heuristic beyond type L.
- R2. Fix "sub-cube Y₃ = {10, 11}" to Y₃ = {2, 3} (memo §0 and §4 table).
- R3. Prop W proof: add the cases b = 0 and d = 0 (g = s²·linear, η-sum of absolute value ≤ 1). State that Prop W
  is a routine Hasse-bound computation (elliptic curve y² = s(as+b)(cs+d)). In "Novelty", say that Prop W is
  standard in method, and cite arXiv:2004.09441 (intersection of linear sets via curves) and arXiv:2607.17493
  (rank-3 intersections: no size 2 or 3).
- R4. Drop "LP-type" for the q = 81 minimum-8 sets or verify it; replace with "non-pseudoregulus (both members)".
  Reviewer: pseudo–pseudo and mixed pairs have min 14, non–non pairs have min 8.
- R5. `weil_check81.py` spectrum: say that the counts carry multiplicity (a ∈ {0,1} parametrisation), or give the
  PGL-element counts (reviewer values above).
- R6. Add one sentence: "graph-additive" is chart-independent among charts with the same R (collineations fixing R
  preserve F_3-affine graphs), so §2 covers all charts at R.
- R7. In the TRIED_LOG draft, add cross-references to W33-type1n and W38-fixedchar-falsifier, and mark the
  reviewer's independent confirmation of the q = 27 / 81 zero results.

## GO / NO-GO

GO as a reviewed negative result once R1–R7 are applied. The q = 27 and q = 81 additive emptiness is solid and was
independently reproduced without Lemma A. NO-GO as a route to proof.

SURVIVES AS ROUTE TO PROOF: no — the only killed object is the additive sub-ansatz (solidly empty at q = 27, 81). The elation-invariant model, the one mechanism still alive, is undecided at q = 27, and nothing here touches primes beyond the folklore Fact E.
