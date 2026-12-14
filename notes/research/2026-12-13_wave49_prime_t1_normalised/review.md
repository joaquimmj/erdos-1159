# Review of W49-prime-T1-normalised (adversarial)

Reviewer scope: memo.md, scripts/, out/. Independent code in the reviewer's scratch directory (not committed): a separate prime engine that computes the cube sum as Σ_{h1,h2}(Σ_x Δ_{h1,h2}f)² through autocorrelations, not Σ|FFT|⁴; pencil sum by explicit coset enumeration; dual load computed line by line; brute-force check of the definition at p = 3. About 15 CPU-min, 1 core, nice 19. I did not edit any other file and did not commit.

## Independent checks

| check | result |
|---|---|
| p = 3 brute force (full and pencil-collapsed) vs my engine | agree to 1e-12 |
| p = 5: my engine vs `gowers_engine.py` (full and pencil) | agree to 1e-12 |
| witness N3 / N3_pen / N3_rest at p = 59, 97, 109, 193 (my engine, my file parser, my dual load) | agree with out/main.jsonl to all 5 printed decimals (e.g. 97: 3.02776 / 0.04116 / 2.98660) |
| loads of all p² + p + 1 lines, all 19 witnesses | in 1..7 (p ≤ 139) and 1..8 (kr:3), as claimed |
| central symmetries h(t − z) = h(z) for **every** t ∈ G, and exact periods | ν_c = 1 (t = 0 only) at p = 59, 89, 101; ν_c = 0 at the other 16; no nonzero period anywhere. Σc_t⁴ = 1.00x / ≤ 0.004, Στ_t⁴ ≤ 0.004 |
| random Poisson(3) f on F_59² vs the same f symmetrised to be even | N3 = 3.000, 2.998, 2.999 vs 4.007, 3.993, 4.002 |
| N3_rest vs set size, unstructured greedy (0..7)-sets, p = 59 | s = 150: 2.941–2.944; s = 195: 2.945–2.948 (4 each), so N3_rest rises with s by ≈ 0.004 per +30% in size |
| q = 9 Baer 51.891, q = 9 unital 9.093, q = 27 two-graph 4.0803 | equal to W44 `data/symfit_out.txt`, `run_all_out.txt` and W46 (independent code in those waves). Not recomputed here |
| arXiv / web search (Gowers U³ with line intersection numbers or blocking sets) | nothing relevant found, consistent with W44 |

## Per-claim verdicts

1. **Engine and table values: CONFIRMED.** I reproduced them with independent code (see above).
2. **Every witness at p ≥ 59 is group-invariant (§2.1): NOT RE-CHECKED.** I did not re-run `identify_groups.py`. The script is a direct invariance test and looks correct on reading. The reflection consequence is confirmed (item 4).
3. **Pre-registered verdict NULL LEVEL: CONFIRMED as computed, but stated too broadly.**
   - The pre-registration time cannot be verified: the directory is untracked in git and memo.md is newer than out/main.jsonl. Keep the claim as the author's statement.
   - The rule reads "|z| < 3 at all but at most 2 of the witnesses with p ≥ 59". There are 19 such witnesses. 8 were not tested: 107, 113, 137 and 139 are untestable, and 157..181 were not run. Read literally, untested witnesses do not satisfy |z| < 3. The correct statement is "NULL LEVEL on the 11 testable witnesses (2 exceedances); 8 of 19 untested".
   - §3.1 says "p = 59..151", but the table includes p = 193.
4. **"+1 from a point reflection" (§3.2), labelled "solid lower bound".**
   - The symmetry fact is CONFIRMED and holds for every centre t: the +1 occurs exactly at the three icosahedral witnesses.
   - The "solid lower bound" is VACUOUS as an explanation. N3 ≥ 1 holds for **every** f: take the h1 = 0, ξ = 0 term, or equivalently τ₀ = 1 in W44 Cor 2.1, which gives N3 ≥ 1 + ν_t. W44 Cor 2.1 gives N3 ≥ ν_c and N3 ≥ 1 + ν_t as separate bounds, not as a sum. So no proved statement separates 4 from 3.
   - The actual mechanism is heuristic. For even f, the |G|³ cubes with 2x + h1 + h2 + h3 = 0 pair vertex ε with vertex 1 − ε, so their product is a product of squares. This adds a fourth fully paired family to the three families h_i = 0.
   - My random-even-f test (≈ 4.00 vs 3.00) supports the heuristic and shows that the +1 is generic for any even function, not a property of blocking sets.
   - This is W44's predictor N3 ≈ 3 + Σc_t⁴ + 3Στ_t⁴ together with W44's V∞-homology observation. It is a REPEAT, not a new finding.
5. **ρ3 falling "as N3 = O(1) predicts": CORRECT but TAUTOLOGICAL, and the test's power is limited.**
   - ρ3 = (N3/|G|)^{1/8} with N3 ≈ 3 is (3/p²)^{1/8} by definition. The statistic can only detect a T1 with δ ≳ ρ3 of the null: about 0.43 at p = 59 and 0.31 at p = 193.
   - S2 (Δ ≥ 1) likewise requires δ ≥ p^{−1/4}, which is about 0.27 at p = 193.
   - So a prime-only U³ T1 with δ ≤ 0.25 is UNTESTED, not refuted. The §5 label "REFUTED (as a route)" is too strong.
6. **p = 97 exceedance (z = +6.5) attributed to "extra symmetry raises N3; expected": HYPOTHESIS, not shown.**
   - The counting heuristic does not explain it: Σc⁴ = 0.004 and Στ⁴ = 0.0016 at p = 97.
   - Set size does not explain it either. The witness has s = 237 against null sizes of 288–294, and N3_rest rises with s, so size would push the witness *down*.
   - The other full-Hesse witness, p = 139 (N3 = 3.0087), shows no comparable excess, although it is untested against a null.
   - Label the p = 97 excess as unexplained. It is only 0.013 in N3, so the verdict is unaffected.
7. **p = 109 (z = +3.1, Δ = +0.0012): plausibly a SIZE ARTEFACT, which the memo does not mention.**
   - The witness has s = 399; all six null sets have s = 378, 5.6% smaller.
   - The greedy size slope I measured is about 0.004 per +30% in size, which predicts roughly +0.001 here. That is the size of Δ.
   - More generally, null sizes differ from the witness by up to 25% (p = 71: 189 vs 217–234). This confound lives at exactly the scale of the "residual drift".
8. **Residual drift "witness in upper half in 8 of 11": quantify it, do not call it weak.**
   - The Stouffer sum of the 10 matched z (p = 97 excluded) is 8.34/√10 ≈ +2.6.
   - This overstates significance: each z uses an sd from n = 4–18, so the tails are those of a t distribution with 3–17 degrees of freedom.
   - Size mismatch (item 7) and the kissat-versus-tabu sampling difference are both untested explanations.
   - The verdict is unaffected because |Δ| ≤ 0.006 ≪ 1.
9. **"Group-matched null" at p = 151, 193 and 71, 97: PARTLY MATCHED.**
   - kr:3 nulls mix other K_r classes: at 151, kr:3/17/57/64; at 193, kr:3 ×3 plus kr:95. Those are different (if same-order) groups.
   - The p = 71 and 97 nulls are subgroups.
   - The table marks these cases, but the headline "against a null with the same symmetry group" should say "same group or a subgroup / another K_r class".
10. **Characteristic-3 calibration: CONFIRMED** against W44/W46 values.
    - The unital's N3 is chart-dependent: W46 deepen.md, line 323, gives 13.5 in another chart.
    - The q = 9 two-graph is not blocking (loads 0..5), as stated.
11. **§3.3 heuristic barrier.** The U² paragraph restates Barrier F-energy (known; I did not re-derive the constants p⁵, p⁶C³). The U³ paragraph is a heuristic and is labelled as one. The "N3 = O_C(1) for all (1..C)-sets" variant is correctly marked unproved. The even-f test (item 4) shows that any such bound must allow +ν_c + 3ν_t.
12. **Novelty / repeat.**
    - The pipeline (group-matched null) is not a repeat. It executes the untried variant listed in W46-exact-u4-u5, and nothing similar appears in TRIED_LOG or BARRIERS_INDEX.
    - The "3 + 1" decomposition is W44's (predictor 3 + Σc⁴ + 3Στ⁴; V∞-homology). W44 had already computed N3 on prime sets up to p = 59 with cap 7.
    - The literature search found nothing.

## REQUIRED edits

- **R1.** §3.2, §5 and the TRIED_LOG draft:
  - Remove "solid lower bound" for the +1. State that N3 ≥ 1 holds for every f (τ₀ term, W44 Cor 2.1), so it explains nothing.
  - Relabel "N3 = 3 + #reflections + O(10⁻²)" as DATA + HEURISTIC. The TRIED_LOG draft currently labels it SOLID, which contradicts §5.
  - Add the antipodal-cube heuristic and the random-even-f check (4.00 vs 3.00).
  - Credit W44's predictor 3 + Σc_t⁴ + 3Στ_t⁴ as the source; this part is a repeat.
- **R2.** Narrow the headline and verdict:
  - "NULL LEVEL on 11 of 19 witnesses; 8 untested (107, 113, 137, 139 untestable; 157..181 not run)".
  - Fix "p = 59..151" in §3.1 to "59..193".
  - Change §5 "REFUTED" to "NOT SUPPORTED at detectable strength: the test sees only δ ≳ (3/|G|)^{1/8} ≈ 0.31–0.43 (S2: δ ≳ p^{−1/4}); a prime-only U³ T1 with smaller δ is untested".
  - Say explicitly that ρ3 falling is implied by N3 ≈ 3 and is not independent evidence.
- **R3.** p = 97: replace "expected and not counted" with "unexplained 0.013 excess (not size: the witness is 18% smaller; not the reflection/period count); attributed to the larger group only as a hypothesis".
- **R4.** p = 109 and the drift: report the size mismatch for each test (witness s vs null s range). Note that N3_rest rises with s (greedy p = 59: +0.004 for +30%), so p = 109 (witness 5.6% larger than every null) is plausibly a size artefact. Quantify the drift (sign 8/11; Stouffer ≈ +2.6, which is inflated by small-n sd).
- **R5.** Headline: "null with the same group" → "same group, a subgroup (p = 71, 97) or a mixture of K_r classes (p = 151, 193)".
- **R6.** Status line: add "reviewed (review.md), edits R1–R6".

## GO / NO-GO

- **GO** as a negative DATA entry for TRIED_LOG once R1–R6 are applied.
- **NO-GO** as a route. The headline must not claim that a prime-only T1 is refuted, only that it is not detected at δ ≳ 0.3.

SURVIVES AS ROUTE TO PROOF: no — the witnesses are at null level only at the detectable strength (δ ≳ 0.3; 11 of 19 tested, |Δ| ≤ 0.013); the only O(1) signal is W44's generic even-function +1, and the claimed "solid" lower bound for it is vacuous.
