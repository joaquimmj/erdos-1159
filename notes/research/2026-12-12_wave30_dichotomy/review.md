# Adversarial review: W30-dichotomy (structure vs randomness via higher-order collinear counts)

Date: 2026-12-12. Scope: memo.md, scripts/, out/. Independent re-derivation of every lemma; independent code
(fresh PG(2,p) incidence, load counting, max-entropy fit, coordinate-triangle multiplicative energy, and a
second LP formulation over the vertices of the moment polytope). Cross-checked against TRIED_LOG.md and
BARRIERS_INDEX.md. Compute: under 10 minutes, one core, nice 19. No repo file other than this one was written.

## 1. Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| L1 | Inclusion–exclusion; (1..C) iff t_{C+1} = 0 and Σ_{j≤C}(−1)^j t_j = 0 | CONFIRMED (standard) | — |
| L2 | ε*(C,μ) table, C = 4..9 | CONFIRMED numerically; **novelty overstated**; one sub-claim **too broad** | Re-solved as an LP over convex combinations of the ≤3-point vertices of the moment polytope (different formulation, interior-point solver): all 26 ε* values agree to 3 decimals. The C = 4 analytic argument (Bhatia–Davis equality, law {1: 2/3, 4: 1/3}, t_3 = Poisson, t_4 = Poisson/2) is correct. (a) "The deviation is carried by the top orders C−2..C" is false at the lower end of the window: the minimax law equioscillates at middle orders, e.g. C = 5, μ = 1.755 (binding at j = 3 and 5, t_3 range [1.196, 1.453] excludes 1); C = 6, μ = 2.42 (j = 4); C = 7, μ = 2.74 (j = 5); C = 8, μ = 2.11–3.06 (j = 4, 5). True at and above the centre μ ≥ C/2. (b) "The same table holds for every plane of every order" is false as written: the table is the q → ∞, μ-fixed limit (t_2 = μ²/2). At finite q, t_2 = s(s−1)/(2N) and the window is different (the memo's own PG(2,9) unital is a (1..4)-set with μ = 3.08, outside the C = 4 limit window {2}). Field-agnosticism holds in the form "the constraints depend only on (q, s)". (c) Prior art in the repo: W26-arith-momentLP ran the same LP on {1..C} with m₁, m₂ fixed and Poisson lower bounds, gave the same windows, and already records "the (1,4)-law of PG(2,3^r) has m₃/σ³ = 1". W28-p5-torusK (Proposition S and its moment LP) found that **exact** Poisson moments up to j0 = 4 (C ≤ 7) already make the LP infeasible, and that with 2% slack j0 = C. W29-conjJ-lit records the one-sided cuts. ε* is a quantitative two-sided refinement of these; the "t_3 exactly Poisson" remark is not new. |
| L3 | Bonferroni order k(μ) table | Arithmetic CONFIRMED; **interpretation REFUTED**; not new | The table is right (k(2) = 7, k(3) = 9, k(4) = 13, k(5) = 17). The conclusion "orders ≤ C cannot certify anything even in the ideal case" is false. Bonferroni truncation ignores the hypothesis t_j = 0 for j > C. With it, h_0 = Σ_{j≤C}(−1)^j t_j **exactly**. So if \|t_j/(μ^j/j!) − 1\| ≤ ε for j ≤ C, then \|h_0 − P_C(μ)\| ≤ ε e^μ, where P_C is the degree-C Taylor polynomial of e^{−μ}. At the centre P_C(C/2) = 0.333, −0.165, 0.363, −0.369, 0.530, −0.650 for C = 4..9, far from 0. For even C this certifies a skew line once ε ≲ P_C/e^μ (for example ε < 0.018 at C = 6, μ = 3, against Bonferroni's 1.2·10⁻³ at order 9). For odd C it is a contradiction (h_0 < 0). That is Lemma 2 again. Pseudo-randomness at orders ≤ C *does* certify. Branch (a) is empty only because its hypothesis never holds (Lemma 2), not because it "would prove nothing". The two senses in "empty in both senses" contradict each other. Also, as the dichotomy was stated (closeness up to order C+1), t_{C+1} ≥ (1−ε)μ^{C+1}/(C+1)! > 0 gives a rich line at once: branch (a) is trivially true. The memo's bottom line ("all content is in branch (b)") survives, but for this reason. The Bonferroni-order computation itself is W28 Proposition S ("Bonferroni needs J0 ≈ 27 for C = 8"), with the LP improvement already noted there. |
| L4 | Pinned pencil densities | CONFIRMED (trivial); wording **overclaims** | The bounds m(1 − [X∈S]) ≤ \|S ∩ (∪Λ∖X)\| ≤ Cm are correct. "Density increments along bands gain at most a factor C in total" and "the chain of such steps is bounded" hold only for single-direction (rank-1) steps. A second step in another direction is a rank-2 box, which the memo itself says is unpinned. Also the lower factor is 0, not 1/C, when the ideal point lies in S. Label the "would land on an F_3-subspace at q = 3^r" sentence heuristic. |
| L5 | E₊(A) = (1/p)Σ_d E_1(y_d) − \|A\|⁴/p | CONFIRMED | Re-derived by grouping the Fourier support into the p+1 lines through 0 (each contributes pE_1(y_d) − \|A\|⁴ beyond ξ = 0). Correctly attributed to W30-sumproduct Lemma 2. |
| F | Theorem F (cited) and the q = 27 example G = {(x, x³)} | CONFIRMED | Correctly cited, not claimed. Frobenius additivity; x³ − ax − b has ≤ 3 roots. |
| D1 | t_j/E_rand profiles | CONFIRMED (p = 101, 151, 197, 233 recomputed independently, all to 3 decimals; all four are valid (1..C)-sets) | — |
| D2 | Max-ent TV 0.0095 (p = 101), 0.0049 (p = 151); torus 0.297 | CONFIRMED (recomputed, same values; b = 0.040, 0.024) | Caveat: a 2-parameter fit on 8–9 cells with N ≈ 10⁴–2.3·10⁴ lines. A TV of 0.005 is about multinomial noise level, and the lines are not independent. The data support "consistent with max-ent", not more. Keep the HEURISTIC label. |
| D3 | E_× = 784·\|A\|² (torus p = 197) and 406·\|A\|² (kr:3 p = 233) | CONFIRMED | Independently: \|A\| = 784, E_×/\|A\|² = 784.00, so E_× = \|A\|³ exactly (A is a coset of an index-49 subgroup of (F_p^*)²); kr:3: \|A\| = 928, 406.00. Normalisation is by \|A\|² (torus part, 784/928 points), not \|S\|². |
| D4 | "No prime witness lies on a curve of degree ≤ 12" (Hilbert column "0") | **REFUTED for p = 13, 17, 19** | `hilbert()` stops at the first D with C(D+2,2) > s. For s = 29, 44, 50 it tested only D ≤ 6, 6, 8. By dimension count, every set of 29 / 44 / 50 points lies on a curve of degree 7 / 8 / 9. The claim holds only for the rows with s ≥ 91 (p ≥ 47), where it is the generic expectation. |
| D5 | "E₊ maximised over all q²+q+1 charts" (§0, lead summary) | **INACCURATE** | It is all charts only for N ≤ 1200 (p ≤ 34); otherwise 1200 sampled charts. §3's legend is correct, but §0 and the lead summary are not. |
| D6 | "Smoother than random" (τ and E₊ below the random range) | DATA CONFIRMED; **interpretation confounded** | The comparison is with unconstrained random sets, which have heavy lines (nbig up to 1852). By the pencil identity (L5), and since τ counts Σ_{L∋P} C(x_L−1, 2), capping the loads mechanically lowers both statistics. "Below random" is a consequence of the cap, not evidence of absence of structure. The margins (0.1% at p = 211, 461) are inside what 3 samples can resolve. The right null is an ensemble of independent (1..C)-sets, for example several anneal seeds. |
| D7 | q = 9, 27 (Baer/unital harmonic, Bruen–Fisher 53/54 on y²z⁴ = x⁶, E₊ 2.3–2.9×) | CONFIRMED (theory: Baer sublines have cross-ratio −1; y² = x⁶ ⟺ y = ±x³) | "(1..4)-sets exist at q = 3^r" should be stated as "exist at q = 27 (and 243, wave 25)". The memo's own q = 9 bf run fails. |
| R | REFUTED: "structure ends in a subgeometry or subfield" | CONFIRMED as stated; **scope must be narrowed** | The torus and kr witnesses are W9/W23/W24 constructions, built to have this structure. They sit at C ≈ 1.3–1.5 ln p, exactly the regime Theorem K / K* allows (cap ≥ κ_t(p) ~ ln p / (2 ln(3·2^t))). For **bounded** C and large p, bounded-index torus structure *is* excluded (K, K*, AGY). The sentences "any density-increment argument has an end state in PG(2,p) that is neither…" and "realised by witnesses up to C ≈ log p" do not bear on bounded C, which is the case a NO proof needs. Similarly, "the data contradict such an inverse theorem for C ≈ log p" is irrelevant to the bounded-C inverse theorem a NO proof would use. |
| N | Novelty | **OVERSTATED** | L2: refinement of W26-arith-momentLP + W28 moment LP (cite both); "t_3 exactly Poisson at C = 4" is already in W26. L3: same computation as W28 Proposition S (cite); interpretation wrong. Max-ent fit of witness load laws: not found in the repo (W26/W22C "max-entropy/KL heuristic c_heur" is a different object); OK to claim as data. Literature (Markov–Krein / Chebyshev moment problems) not searched on arXiv in this review; state "elementary moment-problem computation" rather than novelty. |
| H | Hygiene | PASS | No absolute paths (run_primes.sh takes the repo root as an argument), no tooling mentions, labels present. |

## 2. REQUIRED edits (before commit)

1. **Lemma 3 / §0 bullet 2 / TRIED_LOG "Outcome":** delete "orders ≤ C cannot certify anything even in the ideal case" and "empty in both senses".
   * Replace with: Bonferroni truncation that ignores t_j = 0 for j > C needs order k(μ) > C (the W28 Proposition S computation; cite it). With the vanishing, h_0 = Σ_{j≤C}(−1)^j t_j exactly, so ε-Poisson closeness at orders ≤ C forces |h_0 − P_C(μ)| ≤ εe^μ with |P_C(C/2)| ≥ 0.16. This is a contradiction, which is Lemma 2.
   * Branch (a) is empty because its hypothesis never holds. As stated with order C+1 it is trivially true. Either way all content is in (b).
2. **Lemma 2:**
   * (a) Restrict "deviation carried by orders C−2..C" to μ ≥ C/2, and note that at the lower end of the window the minimax law equioscillates at middle orders (examples above).
   * (b) Replace "the same table holds for every plane of every order" with "the table is the q → ∞, μ-fixed limit; at finite q the constraints depend only on (q, s)". Note that the PG(2,9) unital has μ = 3.08.
   * (c) Cite W26-arith-momentLP (same LP; the C = 4 m₃/σ³ = 1 remark) and W28-p5-torusK (exact-Poisson j0 table, 2%-slack remark). Restate novelty as "quantitative two-sided refinement (ε* table)".
3. **Hilbert column / §0 / reading 4 / TRIED_LOG:**
   * Restrict "no curve of degree ≤ 12 contains a witness" to rows with s ≥ 91.
   * For p = 13, 17, 19, write the tested range (D ≤ 6, 6, 8) and note that these sets do lie on curves of degree 7, 8, 9 by dimension count.
4. **§0 and lead summary:** "maximised over all q²+q+1 charts" → "over all charts for N ≤ 1200, else 1200 sampled".
5. **"Smoother than random" (§0, reading 2, reading 3):** add that unconstrained random sets have heavy lines and that capping mechanically lowers τ and E₊. Label these readings "not evidence of absence of structure" and give the right null (independent (1..C)-sets).
6. **Refutation scope (§0 bullet 4, ROUTE TO PROOF bullets 3–4, §4.2, TRIED_LOG "Why it stopped"):** state that the torus/kr witnesses live at C ≈ 1.3–1.5 ln p, consistent with K*.
   * For bounded C, bounded-index torus structure is excluded (Theorem K / K*).
   * The refutation of "structure ⇒ subfield" and the claim "the data contradict the inverse theorem" apply only at C ≍ log p, not at the bounded C a NO proof needs.
7. **E_× normalisation:** "E_×/|S|² = 784" → "/|A|², A the 784 (resp. 928) points of S in the torus chart; E_× = |A|³ exactly for the torus witness".
8. **Lemma 4:**
   * "Gain at most a factor C in total" → "per rank-1 step"; the lower factor is 0 when the ideal point is in S.
   * Mark the q = 3^r sentence heuristic.
9. **Novelty paragraph (§5) and TRIED_LOG draft:** align with items 1–2; Lemma 3 is not new.
10. **"(1..4)-sets exist at q = 3^r":** → "at q = 27 and 243 (Bruen–Fisher; wave 25)".

## 3. Verdict

**GO for commit after the REQUIRED edits 1–10.** The data are reproducible and the core negative assessment is
sound: the forced non-Poisson deviation is a field-agnostic moment fact, the primality-sensitive exclusions
(Theorem F, AGY) do not touch what the witnesses look like, and no inverse mechanism is offered. Without the
edits it is NO-GO. Lemma 3's stated conclusion is false and contradicts the repo's own W28 LP result. The
Hilbert claim is false for three rows. The refutation and "data contradict" sentences are stated for a regime
(C ≍ log p) that does not bear on the bounded-C question.

SURVIVES AS ROUTE TO PROOF: no — the forced deviation (Lemma 2) is a moment fact valid at q = 27, branch (a) is vacuous (its hypothesis never holds), and branch (b) needs a bounded-C inverse theorem for which no mechanism is given; the witness data concern C ≍ log p and neither support nor refute such a theorem.
