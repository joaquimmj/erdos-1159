# Adversarial review: W34-c5 inter-graph perspectivity detector

Reviewer scope: memo.md, scripts/, data/. Independent code was written from scratch in the reviewer scratchpad, not in this
directory: my own GF(p) and GF(9) arithmetic, my own line-load counter, and a brute-force detector. I cross-checked against
TRIED_LOG.md, BARRIERS_INDEX.md and the W31 / W33 / W1 memos. Compute was about 25 CPU-min at nice 19, on one core. No file
other than this review.md was written in the repo. (Three stray witness files were briefly copied here and then deleted. The
witnesses are reproduced inline in §3.)

## 1. Verdict table

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Lemma 1.1: perspectivities with centre R are exactly (x, ay+bx+c) | CONFIRMED | Re-derived. R is fixed, the pencil (x:z) is the identity, so the matrix rows are (1,0,0), (b,a,c), (0,0,1). Count p²(p−1)−1. |
| 1b | Prop. 1: exact, with a per-column split and one histogram | CONFIRMED | (i) Brute force over all 2^k splits × all φ at p = 5 (4 random sets) and p = 7 (2 sets) equals detect.py. (ii) An independent O(p⁴) detector agrees with detect.py on 70 witnesses (all files, classes E, Hm1, Hn, P): 0 mismatches. (iii) Orientation dedup: the orientations coincide iff a = −1. Checked. |
| 1c | Novelty of the detector ("not found in repo") | **REFUTED (overclaim)** | For a ≠ −1 I proved and checked exactly (p = 13, 3 witnesses, all φ, 0 violations) that \|φ(S_aff) ∩ S_aff\| = A(φ) + #{points of 2-point columns fixed by φ}. Fixed points lie on the axis, so the correction is ≤ C. So the detector is **W31-ultra-approx's perspectivity-overlap statistic** (Lemma 2, Table 1: "max over all non-trivial perspectivities of \|gS∩S\|", all centres, q = 13..31) restricted to centre R, up to an additive O(C). W31 already found it at random level on window-centre witnesses. W31 Cor. 2.1 also already bounds the number of large-overlap perspectivities with a fixed centre and axis by 2C/δ. What is new: the two-graph witness family and the exact split optimisation. |
| 2 | 717 witnesses valid | CONFIRMED | An independent load counter (own GF(9) with modulus x²+x+2) re-verified all 717: min ≥ 1, max ≤ C, columns of size 1–2, 0 failures. |
| 2b | Table §3 numbers (mean z, group z, null maxima, "none above null max at p ≥ 17") | CONFIRMED from analysis_table.txt | The 14 group z sum to 2.42. Stouffer z = 0.65 overall and 1.24 over the six p ≥ 17 files. No signal. |
| 3 | Kill criterion met | CONFIRMED, **scope must be narrowed** | At (29,14) and (31,16) the cap is ≈ p/2, so these files say essentially nothing about bounded C. The only bounded-cap evidence at p ≥ 17 is (17,6), (19,6), (23,7), (23,8). Of the 717 witnesses, 167 are informative at p ≥ 17. |
| 4 | Control q = 9: "the detector fires … 5 non-involutory homologies are the Construction-A / Theorem-A mechanism … the detector sees the characteristic-3 structure whenever present" | **PARTLY REFUTED** | 15/50 full classes is correct (10 Hm1, 5 Hn). But for each full-class φ I recovered f and tested whether f − f(0) is F_3-additive (the Construction-A signature, preserved by the column-preserving affine normalisations). **Only 1 of the 5 Hn witnesses (seed 27) is additive.** Seeds 2, 4, 22 and 45 are non-additive homology-related pairs, and so are all 10 involutive ones. The group z = 3.83 is driven by the y ↦ −y involutions (mean z Hm1 = 1.19, mean z Pn = −0.55). Lemma P allows involutions at primes, and they occur at p = 7 and in §5 at p = 13..19. So the control shows power against exact symmetry. It does not show that the detector isolates characteristic-3 structure. Also, a "full class" (9) is only one above the null maximum (8) at q = 9. |
| 5 | §5: one-function shape realisable but not forced; "non-involutory homologies … not found at all for p ≥ 13" | First half CONFIRMED; **second half REFUTED** | The memo used a single seed (5) per cell. I recompiled ls1.c unchanged and ran other seeds for 6–12 s each. The following were independently verified with my load counter and detector: **p = 13, C = 5, φ: y ↦ 2y, 29 points** (the c(PG(2,13)) = 5 size), Hn = 13; p = 13, C = 6, y ↦ 2y (5 sets); **p = 17, C = 6, y ↦ 2y, 40 points**, Hn = 17; p = 17, C = 7, y ↦ 3y (41 points); **p = 19, C = 7, y ↦ 2y, 45 points**, Hn = 19. So the prime analogue of the homology relation does exist at p = 13, 17, 19 with small caps. It is not "unavailable". The §5 table zeros are seed artefacts. No C = 5 set was found at p = 17 for φ ∈ {−y, 2y, 3y, y+1} in 10 s each. "Not forced" still stands, since these sets have P = p, far above every generated witness. The p = 7 claim "2y succeeds" did not reproduce with seed 7 in 6 s (3y did). This is not evidence against it, but no data file supports it. |
| 6 | Prop. 2 load formula and τ | CONFIRMED | Re-derived. Nits: (a) on slope classes in I the needed condition is 0 ≤ N + N∘τ − ε ≤ C − 1, and off I it is 1 ≤ … ≤ C; the memo's phrasing merges these. (b) Second moment: Σ N_f(ℓ)N_f(τℓ) = p(p−1) + p·F exactly, with F = #{x : φ_x fixes f(x)} ≤ C (axis ∩ S). So it is O(Cp), and it depends on f through F. "independently of f" is false as written. |
| 6b | Lemma P / A17p inapplicable unless a = −1 | CONFIRMED | φ² ≠ id. |
| 7 | Lemma 7.1 (Goursat, δ ≥ 1/9 "unless d = 6 outer twist, where δ = 0") | **Statement CONFIRMED and strengthened; the d = 6 claim is REFUTED** | Cases N = S_d, A_d, 1 (inner) and V4 (δ = 21/96 exactly) are re-derived and correct. **The outer automorphism of S_6 fixes the class 4·2.** Parity: Aut preserves A_6, and 4·2 is the unique even class of size 90. I constructed ψ explicitly (S_6 acting on cosets of PGL(2,5)), and the class map is 2↔2³, 3↔3², 6↔3·2·1, while 4, 4·2, 2², 5 are fixed. So **δ(outer graph) = 90/720 = 1/8 ≥ 1/9**. The memo's "4·2 ↔ 4·1²" is impossible, because the two classes have different parity. Consequence: δ ≥ 1/9 for **every** subdirect G with full projections, with no exception. **Lemma 7.2 and hypothesis (H3) are unnecessary.** |
| 7b | Lemma 7.2 | Correct but now superfluous | Keep it only as a remark, or delete it. |
| 7c | Prop. 3 (conditional) | CONFIRMED as conditional; **not new in method** | The arithmetic p²/9 − K_d p^{3/2} ≤ Cp is fine. The method "Morse polynomial, S_d monodromy, Goursat, Weil on fibre products" is literally W1-C01-agyq54's method, and W25-Kr §4 / AGY give the same bounded-degree kill. (H1)/(H2) may be unconditional for p > d via S.D. Cohen's theorem on f(x) + tx (Acta Arith. 1970). Not checked here, so add it only as a pointer. |
| 7d | "Theorem A: for each m exactly one of the two covers is a bijection" | Correct only for Q = 3 | For general Q, at least one cover is bijective (ν ∉ K = (F_q^*)^{Q−1}). "Exactly one" needs [F_q^*:K] = 2. That holds at q = 9 and 27, the cases used, so say "at least one; exactly one when Q = 3". |
| 8 | Primality-using step "d < p automatic" | CONFIRMED (and harmless) | It is real but only bounded-d relevant. The memo says so. |
| 9 | (W) is the one-function NO statement, open, and false at small p | CONFIRMED | Now also false at p = 17 (C = 6) and p = 19 (C = 7) with non-involutory homologies, per item 5. |
| 10 | ROUTE TO PROOF: no | CONFIRMED | |

## 2. Repeat check

- Detector statistic: a near-repeat of W31-ultra-approx (perspectivity overlaps, Lemma 2, Table 1), as shown in 1c. That
  entry already concluded "every perspectivity statistic matches the random controls" at q = 13..31. W34-c5 extends it to
  two-graph witnesses and the exact split optimum. This is incremental.
- Prop. 3: method repeat of W1-C01-agyq54 and the W25 Theorem K §4 sketch. It is in AGY in substance, as the memo already says.
- Lemma 7.1 constant 1/9: elementary. W1-C01 already uses derangement densities D_d/d! with Goursat.
- BARRIERS_INDEX: no existing row on two-graph inter-graph perspectivity. A row is acceptable only if it cites the W31 row/entry
  as parent.

## 3. Witnesses found by the reviewer (index encoding as in wave 33; ls1.c unchanged, args `p C a 0 0 seed nsol 20000`)

- p = 13, C = 5, φ = (2,0,0), seed 7, 29 points, loads in [1,5]:
  `[11,12,20,23,26,40,46,55,58,74,76,84,90,94,97,105,106,128,129,134,138,143,162,168,169,170,171,176,181]`
- p = 17, C = 6, φ = (2,0,0), seed 12, 40 points, loads in [1,6]:
  `[2,4,30,32,39,45,52,60,74,80,93,101,110,118,121,123,145,149,158,164,183,185,188,189,219,220,226,232,253,254,261,267,287,288,289,293,295,298,302,303]`
- p = 19, C = 7, φ = (2,0,0), seed 11, 45 points, loads in [1,7]:
  `[9,14,28,33,42,46,66,71,79,87,101,107,118,122,136,139,156,160,174,177,193,196,214,221,236,244,256,261,279,282,292,298,321,322,326,334,348,354,361,362,363,365,375,378,379]`

## 4. REQUIRED edits

1. **Novelty (§0 row 1, §9, §11, barrier row).** State that A(φ) = |φS_aff ∩ S_aff| − (axis correction ≤ C) for a ≠ −1. The
   detector is therefore W31-ultra-approx's perspectivity-overlap statistic, restricted to centre R and optimised over
   splits. Cite W31 Lemma 2 / Cor. 2.1 / Table 1. Replace "not found in the repo" with "specialisation of W31 to two-graph
   witnesses".
2. **Lemma 7.1.** Delete the d = 6 exception. The outer automorphism fixes the class 4·2, so δ = 1/8. Correct the class list
   (2↔2³, 3↔3², 6↔3·2·1; 4, 4·2, 2², 5 fixed). Conclude that δ ≥ 1/9 for every subdirect G with full projections.
   Demote Lemma 7.2 to an optional remark, and drop (H3) from Prop. 3 and from §0 row 7, §11 and the barrier row.
3. **§4 control / §0 row 4 / §11.** Replace "5 are non-involutory homologies … the Construction-A (Theorem-A) mechanism" with:
   "5 are non-involutory homology pairs, of which 1 (seed 27) has F_3-additive f (the Construction-A signature) and 4 do not."
   Delete "the detector sees the characteristic-3 structure whenever it is present". State that the group z is driven by
   involutions, which are prime-compatible.
4. **§5 / §0 row 5 / §11 / §7 (W).** Delete "Non-involutory homologies … were not found at all for p ≥ 13" and the
   "no sets at p = 13..23" reading. Report that one seed per cell was used, and add the reviewer witnesses of §3: p = 13
   (C = 5, 29 points), p = 17 (C = 6), p = 19 (C = 7), all with φ: y ↦ 2y. Mark the p = 7/11 sentence as "no data file".
5. **Scope of the kill (§0 row 3, §3 reading, barrier row).** State that (29,14) and (31,16) have cap ≈ p/2 and are
   uninformative for bounded C. The bounded-cap evidence at p ≥ 17 is (17,6), (19,6), (23,7), (23,8): 167 witnesses at
   C ≤ 6–8.
6. **§6 second moment.** Replace "p(p−1) + O(p), independently of f" with "p(p−1) + pF, F = #{x : f(x) on the axis of φ} ≤ C".
   Also split the load condition into the I and non-I slope classes.
7. **§7 Theorem A sentence.** Write "at least one cover is a bijection (exactly one when Q = 3)".
8. **§7 / §9.** Note that the method of Prop. 3 repeats W1-C01-agyq54 (Morse, S_d, Goursat, Weil on fibre products). Add
   S.D. Cohen (1970) as a possible unconditional source for (H1)/(H2), marked unchecked.

Nits: the §5 table rows "primitive root" and "2y" are the same run at p = 13 and 19 (already noted). The barrier-row
figure "667 prime witnesses" is correct (717 − 50).

## 5. GO / NO-GO

**GO for filing as a negative/barrier entry, after required edits 1–5.** The detector is correct and exact, the data are valid,
and the negative statistic stands. Novelty must be downgraded to "W31 specialisation". The q = 9 control interpretation and
the §5 non-existence reading must be corrected. Lemma 7.1 becomes stronger, with no exception. Prop. 3 remains conditional
and non-new. Nothing here supplies the missing "bounded loads ⇒ structure" step.

SURVIVES AS ROUTE TO PROOF: no — prime two-graph witnesses are at random level for the perspectivity statistic, which is W31's overlap statistic in disguise. The one-function shape, including the non-involutory homology analogue of Construction A, does exist at p = 13, 17, 19 (reviewer witnesses), so it cannot be excluded structurally. Excluding it in general needs a degree-uniform Chebotarev count (W), which is unavailable beyond d ≈ log p / log log p.
