# Adversarial review: W44-dual-gowers-nonclassical

Reviewer scope: memo.md, scripts/, data/. Independent code was written from scratch: a new GF(3^r) implementation, a new dual-load builder, N₃ computed directly from the definition ‖f‖_{U³}⁸ = E_{h1,h2}|E_x Δ_{h1,h2}f|² (no FFT), and exact N₄. It was run at p = 11 (results/q11_cap4.txt) and q = 27, and the row algebra was checked at q = 27 and 243. Repo cross-checked against TRIED_LOG.md and BARRIERS_INDEX.md. Compute: about 6 CPU-min, 1 core, nice 19. The reviewer's scratch code is outside the repo. No repo file other than this review was written.

## Independent reproductions

| quantity | memo | reviewer (independent code) |
|---|---|---|
| q27 two-graph N₃ | 4.080 | 4.0803 (direct, no FFT) |
| q27 strata t=0 / vertical / rest | 1.001 / 0.401 / 2.678 | 1.0011 / 0.4008 / 2.6783 (vertical stratum constant over all 26 shifts; rest takes 6 distinct values) |
| p11 cap4 N₃ | 4.255 | 4.2548 |
| reflection identity, p11 cap4 | agrees | ‖f‖_{U³}⁸ = 0.130674 both ways |
| random N₃, q27 / p11 | ≈ 3.02 / 3.00 | 3.03, 3.02, 3.02 / 2.92–3.06 (6 sets) |
| Prop 4 rows, q = 27, 243 | 0 mismatches | 0 mismatches |
| **exact N₄**, q27 two-graph | sampled 7.7 / 8.6 | **8.467 (exact)** |
| **exact N₄**, q27 random (3 sets, same size) | sampled 4.8 ± 0.1 / 6.6 ± 2.9 | **7.33, 4.88, 5.16 (exact)** |
| exact N₄, p11 cap4 / 6 random sets | — | 5.57 / 16.5, 6.69, 6.39, 5.77, 5.41, 20.16 |

## Per-claim verdicts

1. **Prop 1, shear dictionary: CONFIRMED.** I re-derived it: (m, b) ↦ ((γm+δ)/α, γb+ε−β(γm+δ)/α), whose linear part is −I iff α = 1, γ = −1, β = 0. The scope matters. "Exactly one kind" holds among collineations fixing V∞ and ℓ∞, which are the only ones that act affinely on G (semilinear maps with nontrivial Frobenius cannot give −I). An exact dual symmetry ν_c of h need not come from a collineation at all. The memo's wording in §4 ("means exactly this: S is invariant under an involutory homology") is too strong as a converse.
2. **Prop 2, reflection identity, and Cor 2.1: CONFIRMED.** I re-derived it (the bijection needs 2 to be invertible) and checked it numerically.
3. **Heuristic H / "excess is a symmetry count": CONFIRMED as data, with a counting error.** The ±0.2 residual holds on 13 of the 15 table rows, not 15: q9 Baer is +15.8 and q9 unital is +5.07. The memo explains both separately, but §0 item 3, §4 and the summary all say "15 sets". Non-symmetric prime range: the measured values are [−0.054, +0.151], which the memo rounds to [−0.05, +0.15]. Random involution-closed sets: confirmed from the data. Chart-dependence: confirmed by Prop 1(b) and symrand.
4. **Prop 4, two-graph rows: CONFIRMED but (a) PARTLY A REPEAT and (b) STATED SUBOPTIMALLY, with an overstated degree.**
   - (a) The level-set structure {load ≥ 3} = index-3 subgroups H_m = Im(x³ ∓ mx) is W32-vosper-critical Prop K (also W30-sumproduct, and TRIED_LOG line ~1095: "x³ − mx F₃-linear"). The memo cites only W30 Lemma U / W38. Only the explicit β_m formula is new.
   - (b) The quadratic-character branch is unnecessary. s^e = χ(m)·m^e (e is odd), and χ(m) ∈ F₃^* only rescales the trace, so the rows are exactly 1 + 3·[Tr(m^e b) = 0] with plain m^e. Equivalently, β_m ∝ m^{3(q−3)/4}. I verified both forms with 0 mismatches at q = 27, 243.
   - Because Tr(m^{3^k a} b) = Tr(m^a b^{3^{−k}}) and b ↦ b^{3^{−k}} is F₃-linear, the relevant weight is the minimum over the cyclotomic class of 3(q−3)/4. That class has weight wt₃((q−3)/4) = **r − 1**: classes {2, 6, 18} at q = 27 (weight 2) and {20, 56, 60, 168, 180} at q = 243 (weight 4). So the row phase has F₃-degree **r**, not "up to r + 1". At q = 27 the two-graph is, up to a linear change of variables and the m = 0 row / b = 0 column, the cubic-phase control g₂. This explains why g₂, g₅ and the two-graph all have N₃ ≈ 4.1–4.2. The Lemma wt₃((q−7)/4) = r is arithmetically correct but beside the point.
   - The conclusion "degree unbounded in r" survives.
5. **Prop 5, classical control: CONFIRMED.** The arithmetic is re-derived and the bound N_d ≥ (1−O(1/q))|G|2^{−2^{d−1}} is correct (45.6 / 3691 match). Combined with the corrected Prop 4 it gives a fact the memo misses: **for the two-graph at q = 3^r, ρ_{r+1} ≥ (1 − O(1/q))·2^{−1/2}.** So the family does have a large Gowers norm at order d = r + 1, which grows with q.
6. **"T1 fails on the YES family": OVERSTATED. Only "T1 with d = 3 fails" is supported (numerically, 3 points).** T1 is existential in d (∃ d, δ). Refuting it needs ρ_d → 0 for every fixed d. The memo shows this only for d = 3. For d = 4 at q = 243 (phase degree 5), and in general for 4 ≤ d ≤ r, decay is plausible (a high-rank degree-r phase) but neither computed nor proved, and U⁴ cannot be estimated at q = 243 with the current estimator. The ρ₃ decay itself is robust: even if N₃ grew slowly, ρ₃ = (N₃/|G|)^{1/8} with N₃ ≤ 6 decays. The claim that N₃ stays bounded (4.08, 5.99, 5.54) rests on 3 points, the last one sampled; it should be labelled a trend. Consequently the "witness trap closes from both sides" sentence (§8, summary) is also overstated. The inverse form is refuted at d = 3 only.
7. **§1 "degenerate level N_d ≈ d": FALSE for d = 4 at the sizes used.** The exact N₄ of random sets at q = 27 is 7.33, 4.88 and 5.16, and at p = 11 it ranges 5.41–20.16. This is a large set-to-set spread in the exact statistic, not only estimator noise. So the memo's §7 attribution ("heavy-tailed estimator") is only half the story. The statistic itself is heavy-tailed across sets at these |G|, because fourth powers of the autocorrelations of Δ_{h1,h2} f contribute O(1) for d ≥ 4. The exact two-graph N₄ = 8.47 at q = 27 is above all three random exacts. That is consistent with the homology +1, but with this spread it is not significant. The memo's "no U⁴ conclusion" stands; its reason must be corrected.
8. **§6, T2 gap: CONFIRMED as heuristic, and correctly labelled.**
   - The classical Weil step is fine. I re-derived the D = 2 case: the m² coefficient a − b'x + cx² vanishes at ≤ 2 values of x, or else the phase is linear and the condition is a vertical line.
   - The logical point stands: AGY excludes containment, not a positive-proportion meeting. This is the known missing step (Barrier F-energy / LF; cf. W35-linearforms, W30-dichotomy).
   - The nilsequence description is a sketch, not a theorem.
9. **Novelty: mostly OK, with missing citations.**
   - "U³ of h" is indeed listed as untried in W35-pfr-km, so this is not a repeat as a computation.
   - Prop 4's structure is a repeat of W32-vosper-critical Prop K (see 4a).
   - The V∞-centred homology detector is related to W34-c5_intergraph_perspectivity (a perspectivity detector with centre (0:1:0)) and should be cross-referenced.
   - W35-linearforms reports U³ z ≈ +29 for 1_S at p = 41. The memo should say whether the p41 K5 homology explains that too (the same witness has ν_c = 1 here).
   - I did not re-run the literature search.
10. **Hygiene: OK.** The scripts resolve REPO correctly, check_rows.py re-runs in under 1 s with identical output, there is no `__pycache__`, and nothing was written outside the directory. Two nits: the TRIED_LOG draft says "15 witnesses", but 17 prime sets were run; the "100% of each row's energy" claim should read "≈ 98% for m ≠ 0 (exact except the b = 0 entry); mean 0.949 including the constant m = 0 row".

## REQUIRED edits

R1. §0 item 4, §5, §8, summary and TRIED_LOG draft: replace "T1 is false as stated" and "T1 (inverse form) fails" with "T1 with d = 3 fails on the 3^r family (numerical, 3 points; ρ₃ = 0.52, 0.32, 0.18). Fixed d ≥ 4 is untested. At d = r + 1, ρ_d ≥ (1 − O(1/q))/√2 by Prop 5, so the family is U^{r+1}-structured." Make the witness-trap paragraph match: the inverse form is refuted at d = 3 only.
R2. Prop 4 / Lemma: state the rows as 1 + 3·[Tr(m^{(q−7)/4} b) = 0] (no character branch; equivalently β_m ∝ m^{3(q−3)/4}), and give the F₃-degree as **r** (cyclotomic weight wt₃((q−3)/4) = r − 1), not "up to r + 1". Note that at q = 27 the two-graph is the cubic control g₂ up to a linear change of variables, and that g₅₉ = g₂₀ at q = 243.
R3. Credit W32-vosper-critical Prop K (and W30-sumproduct) for the index-3 subgroup / F₃-linear row structure. Prop 4's new content is the explicit β formula only.
R4. §0 item 3, §4, summary: "within ±0.2 on 15 sets" → "on 13 of 15 sets (q9 Baer +15.8 and unital +5.07 excluded, explained separately)". Change [−0.05, +0.15] → [−0.06, +0.16].
R5. §1 and §7: restrict "N_d ≈ d" to d = 3. Add the reviewer's exact N₄ (q27: two-graph 8.47; random 7.33, 4.88, 5.16. p11: cap4 5.57; random 5.4–20.2) and say that the spread is in the exact statistic, not only in the estimator.
R6. Weaken §4's "means exactly this: S is invariant under an involutory homology" to "ν_c = 1 ⇔ h has an exact dual point symmetry. In all cases observed this came from an involutory homology with centre V∞, and among collineations fixing V∞ and ℓ∞ only those induce it".
R7. Cross-reference W34-c5_intergraph_perspectivity and the W35-linearforms p = 41 U³ z ≈ +29 observation. Fix "15 witnesses" → 17 in the TRIED_LOG draft.

## Overall

The negative verdict is correct, and the elementary results (Props 1, 2, 5, and Prop 4 as an identity) are sound. The headline "T1 refuted" is overstated: only d = 3 is refuted, and the family is provably U^{r+1}-structured. T2's gap is enough on its own to kill the route, and the d = 3 failure plus the chart-dependent symmetry count removes the proposed field-agnostic input in the form actually tested.

SURVIVES AS ROUTE TO PROOF: no — T2's step from degenerate pencils to AGY does not go through: AGY excludes containment in curves, but S may meet O(1) bounded-degree curves in Θ(p) points. T1 also fails at d = 3 on the 3^r YES family (ρ₃ ≈ 0.52 → 0.18), and its only O(1) signal is a chart-dependent homology count. Fixed d ≥ 4 remains untested rather than refuted (R1).
