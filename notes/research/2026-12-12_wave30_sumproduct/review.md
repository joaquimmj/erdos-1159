# Adversarial review of W30-sumproduct

Date: 2026-12-12. Scope: memo.md, scripts/, out/. Every proof was re-derived by hand. The numerics were
recomputed with independent code: my own GF(3^r) built from different irreducible polynomials
(x²+1, x³+2x+1, x⁴+x+2, x⁵+2x+1), my own incidence code, a random projective frame for each chart, and
20 random baselines instead of 1. Literature claims were checked against the arXiv abstract pages.
Compute was under 5 minutes on one core at nice 19.

## Per-claim verdicts

| claim | verdict |
|---|---|
| Lemma 1 (chart/pencil form, triangle chart) | **CONFIRMED.** For m ∈ ℓ∖S, every line through m meets S off ℓ, so r_m ∈ [1,C]. For m ∈ S, r_m ∈ [0,C−1]. In the triangle chart the empty fibres come only from points on the sides, so there are at most 3C exceptions. The lead summary drops "up to O(C) exceptions" (nit). |
| Lemma 2 (projection identity) | **CONFIRMED** by re-derivation, and independently numerically: q = 27 at the line z = 0 and 3 random lines, and q = 13 on 2 random sets, all exact. The ĝ form is correct because r̂_m(t) = ĝ_m(t) for t ≠ 0 (it also holds for m ∈ S, where g_m can be −1). |
| Theorem F | **CONFIRMED modulo citations, with a citation fix.** Steps (i) and (ii) are correct. (i) uses that F_ℓ-segments lie on lines and that properness gives \|P\|·\|H\| = \|P+H\|. (ii) is the count of segments. Properness is genuinely needed in (ii) to compare formal size with \|A\|. Tao–Vu book §3.6 is the wrong reference for general abelian groups. The right one is Tao–Vu, "John-type theorems for generalized arithmetic progressions and iterated sumsets", arXiv math/0701005, Thm 1.17 / Cor 1.18 (coset progressions, rank ≤ d, size loss d^{O(d²)}-type). That result is stated for *symmetric* coset progressions, so first symmetrise the Green–Ruzsa progression (loss 2^d). Step (ii) then goes through with segment length 2N_i+1. Green–Ruzsa math/0505198 is confirmed (title and statement). |
| Corollary F′ (energy form via BSG) | **CONFIRMED** (standard). "κ_C(p) → ∞" is correct because \|A_ℓ\| ≥ p − C → ∞. The rate is labelled heuristic, which is correct. |
| "Fails in char 3": H = graph of x³ ⊂ F₂₇², H+H = H, ≤ 3 per line | **CONFIRMED** (it is an F₃-linear graph, and x³ − ax − b has ≤ 3 roots). Independent E₊(H∪H′) = 43421, e = 0.2917 at q = 27. |
| "two-graph (1..4)-sets have e ≥ 1/4 **for every 3^r**" | **OVERCLAIM.** The two-graph set is a (1..4)-set only for **r odd**. Independent check: q = 27 and q = 243 give loads 1..4; q = 81 gives max load 6 and 1440 empty affine lines. This agrees with W25-nondesarguesian §3 and TRIED_LOG ("two-graph ansatz fails for r = 4"). The bound e ≥ 2q³/(2q−1)³ > 1/4 holds whenever the set exists. Measured: 0.2639 at q = 81, though that set is not a (1..4)-set. Theorem T only uses r prime (odd), so it is unaffected. |
| §3 "the added ideal point is the unique point blocking the one missed line z = 0" | **WRONG (minor).** At q = 27 the only missed line is z = 0. Both (0:1:0) and (1:0:0) complete H∪H′ to a cap-4 set: the horizontal lines y = b get load 3, the same as the vertical lines. Say "e.g. (0:1:0)" or "one of two completions". |
| Theorem T (meta-barrier) | **CONFIRMED as stated, with a wording fix.** Tao arXiv 0806.2497 is confirmed: "The sum-product phenomenon in arbitrary rings", with a few-zero-divisors hypothesis and control by a subring. In a field the conclusion is control by a **dilate** ξ·F′ of a subfield, which is a multiplicative coset, not an additive "coset". Fix the wording in the proof. The proof is otherwise a near-tautology: (b) is a theorem valid in F_{3^r}, so (a) must fail there. Its content is only the field-uniformity of sum-product at intermediate scale for r prime, and the memo states that honestly. |
| Hart–Iosevich–Solymosi: A·A + A·A = F_q for \|A\| > q^{3/4} | **CHECK ATTRIBUTION.** The q^{3/4} statement for A·A + A·A is usually credited to Hart–Iosevich (integral-geometric viewpoint), with conclusion ⊇ F_q^*, not = F_q. Not verified against the primary source here. Amend or soften the claim. Its use (dense results are field-uniform) is unaffected. |
| "Small refinement": Theorem F uses only char > C·f(K); all known obstructions have char ≤ C | **CONFIRMED as data** (3^r with C = 4; 16, 32, 64 with C ≥ 4; 25 with C = 5). **Mislabelled:** the conclusion "a NO proof need not use the absence of subfields" is not proved by anything here. No large-characteristic non-prime plane has been tested (this is listed as an untried variant). Relabel it heuristic. The lead summary also says "characteristic > C" where the memo correctly says C·f(K) (nit). |
| Refuted: "4-sections of Frobenius-built sets are F₃-sublines" | **CONFIRMED.** Independent count: 208 four-point lines at q = 27, 0 harmonic in **any** of the 24 orderings, 24 distinct fixed-order values (all of F₂₇∖{0,1,−1}). In char 3 the harmonic orbit is {−1} alone, so the fixed-order test is canonical there. Baer and Hermitian at q = 9 are confirmed (loads 1..4, e_max = 1.000 and 0.4074). |
| Energy table (§3) | **CONFIRMED numerically**, every e_max reproduced to 4 digits (q = 9, 27 and p = 7..19; p = 41 and 59 not recomputed). **Baseline caveat:** each "random" column is one sample. With 20 samples the ratios are 0.93, 0.86, 0.96, 0.97, 0.96 (p = 7, 11, 13, 17, 19) and 3.06 / 1.08 (Baer / Hermitian). The 0.78 at p = 11 is sampling noise. **Data nuance the memo misses:** at p = 7, 11, 13, 17, 19 the witness e_max is *below the minimum* of the 20 random e_max values. The witnesses sit slightly *below* the random level, not at it. That strengthens the memo's conclusion. |
| Scale gap (§5) items | **CONFIRMED**, with two fixes. "The direction set is all of ℓ because \|A_ℓ\| > q" needs s − x_ℓ > q. Justify this by Bruen (s ≥ q+√q+1) together with C ≤ √q, or by Blokhuis for prime p. **WRONG:** "a random k-set with k ≪ √p has no 3 collinear points". The expected number of collinear triples is ≈ k³/(6p), so the threshold is k ≪ p^{1/3}. The intended point holds with the correct statement: a random k-set has ≤ C points on every line for k ≤ p^{1−2/(C+1)−ε}. |
| §6 Hölder bound "≈ 2N²" | **ARITHMETIC ERROR.** Parseval plus Cauchy–Schwarz gives E₊ ≥ N⁴/q² + N²(1 − N/q²)²/(1 − q^{−2}) ≈ N² + N⁴/q² = (1+K²)N² when N = Kq. This is not 2N² unless K = 1. The trivial bound is 2N² − N. So the lower end of the window is max(2N² − N, N² + N⁴/q²). The qualitative conclusion stands: the random level 2N² + N⁴/q² is within a constant factor of this lower end and far below N³/κ. |
| §6 "solid: no energy lower bound beyond Hölder/Parseval follows from the two moment identities" | **MISLABELLED.** No construction is given that meets the identities at the lower bound, so this is not proved. Either relabel it heuristic, or restate the solid part: "the identities fix only Σ_{m,t≠0}\|ĝ_m(t)\|²; Cauchy–Schwarz then gives only the bound above". |
| §6 torus / K_r, Helfgott paragraphs | Labelled heuristic, which is acceptable. |
| ROUTE TO PROOF: no | **AGREED.** Nothing found reverses it. My own data shows the witnesses slightly sub-random in energy, which pushes further away from the "large energy" inverse step. |

Consistency: no conflict with BARRIERS_INDEX rows 15, 16, 29 (moments give c ≥ 4 and nothing more; the
3^r field-agnostic cap). Lemma 2 and Theorem F are re-derived and credited in the sibling memo
W30-dichotomy, which is consistent. Novelty wording ("not found…; probably folklore-level") is
appropriately modest. Hygiene: no absolute paths and no tooling mentions in memo.md, scripts/ or out/
(grep clean). Scripts locate witness files relative to the script directory.

## REQUIRED edits (before commit)

1. Replace "for every 3^r" with "for every odd r (the two-graph set is a (1..4)-set only for r odd; it
   fails at r = 4)". This occurs in §0, §4 (failure paragraph) and the TRIED_LOG draft ("for all 3^r").
2. §4 proof of Theorem F: replace "Tao–Vu, Additive Combinatorics §3.6 (from memory)" with Tao–Vu,
   arXiv math/0701005, Thm 1.17 / Cor 1.18 (symmetric coset progressions; symmetrise first, loss 2^d). Use
   segment length 2N_i+1 in (ii). Update the §9 literature line and the TRIED_LOG "constants to check".
3. §5 Theorem T proof: change "a coset of F₃ or of F_q" to "a dilate ξ·F′ of a subfield F′ ∈ {F₃, F_q}".
4. §5 scale gap: fix the "k ≪ √p, no 3 collinear" claim. Use k ≪ p^{1/3} for no collinear triples, or
   k ≤ p^{1−2/(C+1)−ε} for ≤ C per line. Add the Bruen/Blokhuis justification for \|A_ℓ\| > q.
5. §6: fix the Hölder bound to N² + N⁴/q² (≈ (1+K²)N²) and the window to max(2N²−N, N²+N⁴/q²).
   Relabel the "solid: no energy lower bound beyond…" item as heuristic, or restate it as above.
6. §0 "Refinement…(solid, small)": split it. "All known obstructions have char ≤ C" is solid (data). "A NO
   proof need not use the absence of subfields" is heuristic.
7. §3: "unique point" becomes "one of the two cap-4 completions ((0:1:0) or (1:0:0))".
8. §3 table / §0: state that the random baseline is one sample per row. Either rerun with ≥ 10 samples or
   quote the corrected ratio range 0.86–0.97 for p ≤ 19 (this review). Replace "at the random level" with
   "at or slightly below the random level (below all 20 random samples for p = 7..19, this review)".
9. §5: soften or fix the Hart–Iosevich–Solymosi attribution (likely Hart–Iosevich; conclusion ⊇ F_q^*).

Nits: the lead summary should keep "up to O(C) exceptions" in Lemma 1 and "char > C·f(K)" in the
refinement.

## GO / NO-GO

**GO for commit after required edits 1–9.** All are local wording, label or citation fixes. No theorem
falls; the one overclaim (item 1) does not affect Theorem T or the verdict.

Review scripts were run from a scratch directory and are not part of the lead. They reproduce: two-graph
loads at q = 27, 81, 243; e at q = 27, 81; Baer and Hermitian profiles; witness profiles with 20 random
baselines; the Lemma 2 identity; cross-ratios of 4-sections.

SURVIVES AS ROUTE TO PROOF: no — the lens only bounds additive structure from above (Theorem F, confirmed). The witnesses are at or below the random energy level. The needed inverse step "bounded loads ⇒ intermediate-scale structure" is unsupported and contrary to the data.
