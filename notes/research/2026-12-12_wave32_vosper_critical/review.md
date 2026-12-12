# Adversarial review: W32-vosper-critical

Scope: I read memo.md and the scripts and outputs it uses, and checked it against BARRIERS_INDEX.md, TRIED_LOG.md
(W19 Lemma LE, W30-sumproduct) and the wave-30/31 memos. I recomputed Prop. K at q = 27 with my own GF(27) code,
separate from scripts/plane.py, on 1 core at nice 19 in under 1 CPU-minute. I re-derived Lemmas F, R and N by hand.
I did not re-run the census, and I re-read no literature (the memo says the same of itself).

## Per-claim verdicts

| Claim | Verdict |
|---|---|
| Lemma F (Fourier-slice decoupling) | **Correct.** f̂_m(ξ) = ĥ(ξ(−m,1)), and the punctured lines through 0 partition F_p² \ {0}. **One error:** "the convolution 1_A * 1_B appears *exactly when* S is a product grid" is false. The converse fails: move one grid point along its m3-line and f_{m3} does not change, but S is no longer a grid. Replace "exactly when" with "if" ("e.g. when"). The refutation of the lens premise still stands. |
| Lemma R (algebra) | **Correct.** |
| Lemma R, bound "(1+√2)C" | **Imprecise.** C + √(C(C+k−1)) ≤ 2C + (k−1)/2. So the bound is ≈ 2C for bounded k, about 2.4C for Freiman-2.4 excess k ≈ 0.4·min, and reaches (1+√2)C only when k ≈ C+1. The lead summary's bare "at most about (1+√2)C" has to name its k. |
| Lemma R, scope ("every sumset found inside S") | **Overstated.** R ≤ C holds only for sumsets that are realised point by point in S (grid A×B ⊆ S, or case (iii)). It says nothing about level sets of pencil loads, and those are the objects the census tests and the ones Vosper would act on. §7's claim that "(V) cannot come from the loads directly" is a heuristic, not a lemma. Label it heuristic. |
| Appeal to Lemma LE ("bounded configurations extend, blind to characteristic") | **Overstated.** TRIED_LOG (W19) says LE covers configurations of at most 6 literals at cap 4, and that "the extension to general bounded local arguments is heuristic". Configurations of size about 2C (14 at C = 7) are outside what LE proves. Mark this step as heuristic. |
| Covering side (CD covering needs \|X\|+\|Y\| ≥ p+1, hence loads ≥ (p+1)/2) | **Correct as scoped.** It is weaker than it needs to be: any X+Y = F_p needs \|X\|\|Y\| ≥ p, so max(\|X\|,\|Y\|) ≥ √p > C, with or without CD. Optional strengthening. |
| Lemma N | **Correct**, folklore. Re-derived. |
| Prop. K, mechanism (x³ ∓ mx is F_3-linear, −1 is a non-square in F_27, image of index 3) | **Correct.** |
| Prop. K, details | **Factual errors.** My recomputation found the following. (a) The two graphs share the origin, so S_aff has **53** points. The line at infinity has load **0**, and `two_graph()` silently adds one ideal point, which gives 54. "No ideal point needed" is false. (b) The loads are **{1,2,3,4}**, not {1,2,4}. The line y = mx through the origin has load 3, not 4. (c) Hence {load = 4} = H_m \ {0} (size 8, \|U+U\| = 9). The subgroup H_m is the level set **{load ≥ 3}**. The substance survives, since {load = 4} is still below CD: 9 < 15. |
| Prop. K, novelty | **Overclaimed.** W30-sumproduct already records that H = {(x,x³)} ⊂ F₂₇² satisfies H + H = H with at most 3 points per line, that the 54-point two-graph is a (1..4)-set for odd r, and that its char-3 structure is additive. Prop. K adds only the per-class identification Im(x³ ∓ mx), which is a short corollary. Say "refines W30", not "not found in the repo". |
| Census (data) | **Acceptable as finite data, with two inconsistencies.** (a) §0 says "9 orders", but the list has **11** (7, 9, 13, 17, 19, 23, 27, 29, 31, 41, 59). (b) The table's "#crit ≥ 5" column contradicts the reading "at the random level" for some rows: q13 228 vs 141, p41 10 vs 2, q19 138 vs 122. The 0.82–1.10 ratio is for all-size AP counts. State both, and note that with one random control per set no ratio is significant. |
| "Bounded loads force near-critical pairs" refuted at finite p | **Fine** as a label, but it is evidence at random-level frequency, not a refutation of a precise statement. Say "not observed above the random level". |
| "Generic (1..C)-sets at 3^r carry Kneser structure" refuted on data | **Fine** (two sets, finite, as labelled). |
| Repeat check | **Largely a repeat of W30-sumproduct's "Why it stopped"**: "sum-product/Freiman results are expansion statements … the needed inverse step is the whole problem". New content: Lemma F (premise refutation), Lemma R (explicit bounded scale), Lemma N, the level-set census. Not a duplicate, but the TRIED_LOG entry must cross-reference W30-sumproduct and Barrier F-energy explicitly in "Why it stopped". |
| Hygiene | **Clean.** No absolute paths and no tooling mentions in memo.md or the scripts. Paths are repo-relative. |

## REQUIRED edits (before commit)

1. §2 / Lemma F: replace "exactly when S_aff is a product grid" with "if (for instance when) S_aff is a product grid; the
   converse fails (moving points along m3-lines preserves f_{m3})".
2. §0.4, §5 and the TRIED_LOG draft, Prop. K: fix the facts. The set is 53 affine points plus one added ideal point (54 in all), and the
   line at infinity has load 0 without that point. Loads are {1,2,3,4}. H_m is the {load ≥ 3} level set, and {load = 4} = H_m \ {0}.
   Remove "no ideal point needed".
3. Prop. K novelty: cite W30-sumproduct (H + H = H, two-graph (1..4)-set, additive char-3 structure). Downgrade the novelty to
   "per-class refinement of W30".
4. Lemma R corollary (§0.2, the lead summary, TRIED_LOG): give the bound as min ≤ C + √(C(C+k−1)) ≤ 2C + (k−1)/2. Drop the
   unqualified "(1+√2)C", or tie it to k ≤ C+1.
5. Scope Lemma R explicitly to sumsets realised point by point in S. Label §7 ("(V) cannot come from the loads") and the
   appeal to Lemma LE beyond 6 literals as **heuristic**, citing W19's own caveat.
6. Census: change "9 orders" to "11 orders". Report the #crit ≥ 5 column honestly, since it sits above random for q13, q19 and p41.
   Add "one random control per set; no significance claimed".
7. TRIED_LOG "Why it stopped": add an explicit cross-reference to W30-sumproduct / Barrier F-energy, and state that this
   wave's barrier is the additive-combinatorics restatement of that one.

Optional: strengthen the covering remark (X + Y = F_p needs max(|X|,|Y|) ≥ √p > C, independently of CD).

## GO / NO-GO

**GO for commit after required edits 1–7.** These are labelling and factual corrections. None of them changes the
NO-ROUTE conclusion.

SURVIVES AS ROUTE TO PROOF: no — bounded loads give expansion for sumsets realised in S, and the remaining step "bounded loads ⇒ near-critical level sets" has no mechanism and is not seen above the random level in the data, so Vosper, Freiman 2.4 and Kneser have no input; this restates the W30 Barrier F-energy.
