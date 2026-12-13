# Review: W52 bounded-tangent lemma / pruning reduction for Ess

Reviewer: adversarial review, 2026-12-13. About 15 CPU-min on 1 core at nice 19. Independent code is in the reviewer scratchpad (own GF(p^r) by log tables, own PG(2,q) incidence); none of the lead's scripts was imported. No repo file other than this review was touched. Nothing was committed.

## Independent checks run

| check | lead claim | reviewer result |
|---|---|---|
| S_A, q = 125, Q = 5: loads, origin tangents | loads ≤ Q+1 = 6; 63 tangents | loads 1..6, |S_A| = 250; **63** origin tangents = 1 + (q−1)(Q−3)/(Q−1) |
| Fermat at q = 125: (0:0:1) bijective centre | yes | every line through (0:0:1) meets E in exactly 1 point; |E| = 126 = q+1 |
| Prop O on S_A (g = id), q = 125 | S' loads 1..9, ≥ 63 essential Fermat points, each on exactly 1 tangent | S' loads 1..9, 65 essential E-points: 63 with exactly 1 tangent, plus 2 with 9 and 10 tangents (from gT ∩ E); greedy minimal subset (random order) keeps **66** E-points, mean k 1.45, max 17 (the lead's 64 / 1.23 / 16 is another greedy order; the count is order-dependent, the lower bound 63 is not) |
| Fermat bijective centres | 3 at primes 11–59; 4 at q = 5, 8, 32; 0 when q ≡ 1 mod 3 | 3 at p = 11, 17, 23; 4 at q = 5, 8, 32; 0 at p = 7, 13. Reproduced |
| Cuspidal near-bijective centres | (q+3)/2 at q = 9, 27; 1–2 at primes | off-curve 5, 14 at q = 9, 27 plus the cusp itself = 6, 15 = (q+3)/2; p = 7: 0+1, p = 11: 1+1; q = 25: 0+1. Reproduced |
| Random smooth cubics, bijective centres | 0 at q ≥ 13, incl. q = 27 | 0 in 4 random cubics each at q = 13, 25, 27 (smoothness not certified in my check) |
| Char-3 two-graph tangent degree | 2.78, 8.70 at q = 9, 27 | 2.778, 8.704; loads 1..4; min k = 1. Reproduced |
| union_prune counts | ≥ 0.4p in 64/92, ≥ 0.15p in 82/92 | 64/92 and 82/92 recounted from out/union_prune.txt |
| "mean tangent degree 1.0–2.6" | all runs | true except p = 797 (one essential point, k = 30). Needs a qualifier |

I did not re-run q = 512 or q = 1331. My code is too slow for that. The closed formula (Lemma SA0) and the q = 125 check make those rows credible.

## Per-claim verdicts

1. **Lemma 0 / Prop N (inside-line lemma).** CORRECT, elementary. (c) is the W49 review verdict 13 argument.

2. **Fact B, Prop O.** CORRECT. I re-derived the proof:
   - Lines through O partition E(F_q).
   - e_M ∉ gT, because M ∩ gT = {O}.
   - Every other line through e_M misses O, so it contains a point of gT \ {O}.
   - The cusp variant needs the cuspidal tangent z = 0 to avoid the tangent directions of t. PGL(2,q) on the pencil gives this whenever k ≤ q.

   **Wording:** the memo says "≥ k points each on exactly one tangent". The extra essential points from gT ∩ E can have many tangents (I found 9 and 10 at q = 125). The memo's statement is about the k points e_M only, so it is correct, but the tables mix "essential" counts with "exactly-one-tangent" counts. Keep them apart.

3. **Lemma SA0.** CORRECT. Re-derived: H and νH are disjoint cosets of index Q−1. The vertical line through the origin misses P_∞ = (1:0:0). Recomputed 63 at q = 125.
   - S_A is (1..Q+1): x ↦ x^Q − mx is additive, with kernel of size Q iff m ∈ H. At most one of m, m/ν lies in H, so one graph is hit bijectively.
   - This is W33-type1n (A). Fine.

4. **Theorem 5.** MATHEMATICALLY CORRECT: Lemma SA0 + Prop O, checked at q = 125. **Framing and novelty OVERSTATED (required edits):**
   - (a) It is a direct corollary of two known facts:
     - c(PG(2,p^r)) ≤ p+1 (W33-type1n, S_A; probably classical).
     - The W33-synthesis principle that any NO-equivalent key lemma at cap C must fail in PG(2,p^r) for p ≤ C−1. That principle is in TRIED_LOG line ~2561 and BARRIERS row 24, "a proof needs an ingredient using primality".

     Once Prop O makes Ess(C+3) imply NO_C on the Fermat cubic for q ≡ 2 mod 3, Ess must fail wherever S_A exists with q ≡ 2 mod 3. The only new ingredient is Prop O, which supplies the q ≡ 2 mod 3 reduction. Theorem 5 itself should be labelled "SOLID; corollary of W33-type1n S_A + Prop O; instance of the W33-synthesis 'fails at p^r, p ≤ C−1' principle". It answers the W49 review's remark ("q = 5^r is not ruled out by this example"), and that is its real contribution.
   - (b) **"A proof must use primality of the field" is too strong.** In Theorem 5 the cap is C = p+4 > p. The example therefore rules out proofs valid for all q with p ≠ 3. It does **not** rule out proofs that assume p > C, or p > C − 4: characteristic larger than the cap. Every known bounded-cap prime-power family has p ≤ C − 1 (W46-exact-u4-u5, Theorem B remark). Replace with: "a proof must use a property that fails at q = 5^{odd} with C ≥ 9, e.g. primality, absence of proper subfields, or p > C − 4; 'p ≠ 3' is not enough."
   - (c) "Characteristic 5 breaks the smooth lemma, characteristic 3 does not (known)" is misleading as a hierarchy. Both failures come from non-prime fields with p < C.
     - At q = 3^r, S_A with Q = 9 also has Θ(q) origin tangents: 1 + 3(q−1)/4.
     - The only obstruction there is the missing bijective centre on smooth cubics in char 3, which is a defect of Prop O, not evidence that char 3 is "safe".

     Say "not known" and drop any suggestion that char 3 is the easier case.
   - (d) Cuspidal "fails in every characteristic": correct, but only at non-prime q (r ≥ 2) and at C ≥ p+4 (or C = 4 in char 3, C = 8 in char 2). State "at every q = p^r with r ≥ 2".

5. **Corollary BB.** CORRECT. The Blokhuis–Brouwer statement (blocking set of size 2q−s ⇒ every essential point on ≥ s+1 tangents) is confirmed in secondary sources: arXiv 1508.06020, Cor. 6.10, and the stability survey Result 3.3. The arithmetic s+1 < δq ⇒ |S| ≥ (2−δ)q+2 checks. It needs q ≥ q0 from Ess.
   - **Value:** at primes this is weaker than nothing new. It reduces Ess to a size lower bound (2−δ)q, which is below the known window, since (1..C)-sets live at |S| ≳ 2p. So it reduces only the small-size tangent-heavy families. Keep it, but do not call it "the tangent-heavy small YES families are reduced" without "at p ≡ 2 mod 3, size < (2−δ)p only".

6. **Prop F (K ≤ 3).** CORRECT as far as I can check. I re-derived each step:
   - Unisecants through e: ≥ q + 1 − (n+4)/2.
   - Mean a₁ over P ∉ E: Uq/(N−n) ≈ q/2.
   - Sharp 3-transitivity of PGL(2,q) gives uniform ordered k-tuples, k ≤ 3.
   - Jensen via (x)_3 ≥ (x−2)_+^3, convex.
   - Collisions ≤ 4.5m²n/N.
   - m ≤ q/72 gives m/8 − m/16.
   - Blocking holds via freeness.
   - Distinct e-points are needed only after collisions are subtracted. A point's own tangents meet only at gt ∉ E.

   It is characteristic-free, as stated. **Caveat to add:** Prop F is vacuous on most witnesses past p ≈ 250: 3-free sets are empty for all Singer sets and for K_r at p ≥ 251 (memo §7). Its reach is the hypothetical "linear free set" class only.

7. **Prop F_K (K > 3) and H_K.** Label CONDITIONAL is correct. The joint_tangent data (3000 trials) support only "≥ (2/3)^k on 5 structured sets". Fine as data.

8. **§5 centre census and its "theory".** The data are reproduced.
   - **Required correction:** "A smooth cubic has at most 3 outer Galois points (Yoshihara; Fukasawa in positive characteristic)" is false in characteristic 2. The Fermat cubic is the Hermitian curve over F_4 and has more outer Galois points. The memo's own table shows 4 bijective centres at q = 8, 32, which over F_{2^odd} are the 4 points of PG(2,2) off the curve.
   - Restrict the citation to p ≠ 2, 3. Keep "q = 5: 4" as a small-field exception (bijective centre ≠ Galois point there).
   - The sources found (arXiv 1308.1490, Fukasawa) give Yoshihara's "3 outer Galois points ⇒ Fermat" in char 0. The positive-characteristic bound was not verified. Keep "cited, not re-verified".

9. **§6 group-law counting and barrier.** The count is CORRECT and weak; it is honestly stated. The barrier ("char-5 sets realise every input") is correct for counts that use only the group, |E(F_q)| = q+1, loads and K.
   - Same correction as 4(b): an input "p > C" is not realised by the Theorem 5 sets. The conclusion "must come from arithmetic of the prime field" should read "from an input that sees q = 5^{odd} with p < C, e.g. primality or p > C".
   - This is in substance BARRIERS row 24 / W33-sdp-prime-axioms (S_{3^r} satisfies every counting axiom) transported to Ess. Cite it as a repeat-in-spirit.

10. **Data claims (§3, §4, §7).**
    - Recounts match (64/92, 82/92).
    - "Mean tangent degree 1.0–2.6" needs "except p = 797 (one point, k = 30)".
    - "Yield decays like (2/3)^k" is a fit to a handful of points (k = 8, 9, 14, 18, 30, 33). Label it HEURISTIC/DATA, not a law.
    - TRIED_LOG draft says "92 stored witnesses (p = 7..1229)", but the runs are p = 11..1229. Fix.

11. **H-sat heuristic, U1–U3.** Labels are fine (HEURISTIC / open). The claim that pruning "is heuristically false as p → ∞ for random-like families" rests on a random-graph model of the E-missing 2-secant graph. Keep it as heuristic only.

12. **Novelty list.**
    - "Theorem 5" must be demoted to a corollary (verdict 4a).
    - "Corollary BB in this form": fine, but it is a two-line combination.
    - "Bijective centre" = outer Galois point with q ≡ 2 mod 3: the memo already says this is classical.
    - Prop O, Prop F and Lemma SA0's tangent count were not found in the repo; I did no full literature search beyond the two web checks above.

13. **Repeat check.**
    - Not a repeat of W49 as a whole: it executes the W49 untried variant "prove the pruning reduction rigorously".
    - Partial repeats: W33-synthesis (fails at p^r, p ≤ C−1), BARRIERS row 24 (primality needed), W33-type1n (S_A).
    - Cite these three in memo and TRIED_LOG draft.

14. **Hygiene.**
    - No other repo file was modified (the repo is not a git repo, so "git status shows nothing" carries no information; I checked the directory listing instead).
    - Outputs are in `out/` at the lead root, not `scripts/out/` as the lead summary says. The memo's §9 is right and the summary is wrong.
    - `scripts/__pycache__/` should be deleted.
    - Scripts write via `../out/…` relative to `scripts/`, which is consistent.
    - Compute claims (~3–4 CPU-min) are plausible.

## REQUIRED edits

1. Relabel Theorem 5 as "SOLID; corollary of W33-type1n (S_A) + Prop O; instance of W33-synthesis 'key lemmas fail at PG(2,p^r), p ≤ C−1' and BARRIERS row 24". Remove it from the novelty list as an independent theorem, or keep it there only as "answers the W49 review's q = 5^r question".
2. Replace every "must use primality" / "p ≠ 3 not enough, so primality" (Verdict item 2, §6 barrier, ROUTE line, TRIED_LOG "Why it stopped") with: "must use a property failing at q = 5^{odd} with C ≥ 9, e.g. primality, no proper subfield, or p > C − 4". State explicitly that proofs assuming char > C are not ruled out.
3. Drop the "char 5 breaks, char 3 does not" hierarchy. State that char 3 is unknown only because Prop O has no bijective centre there, and that S_A with Q = 9 has Θ(q) origin tangents at q = 3^r.
4. "Cuspidal Ess fails in every characteristic" → "at every non-prime q = p^r (r ≥ 2)".
5. §5: restrict "≤ 3 outer Galois points" to p ≠ 2 (Fermat in char 2 has 4 bijective centres at q = 8, 32, per the memo's own table).
6. Prop O tables: separate "points with exactly one tangent (≥ k)" from "all essential E-points". Note that greedy minimal-subset counts depend on deletion order (reviewer: 66 at q = 125 vs the memo's 64).
7. Corollary BB: add that the bound (2−δ)q + 2 lies below the 2p size window, so it reduces only small-size tangent-heavy families.
8. Prop F: add that 3-free sets are empty on all stored witnesses past p ≈ 250, so Prop F is currently vacuous on data at large p.
9. Data: add the p = 797 exception to "mean tangent degree 1.0–2.6". Label the (2/3)^k decay as a data fit. Fix "p = 7..1229" → "p = 11..1229" in TRIED_LOG.
10. Hygiene: delete `scripts/__pycache__/`. Correct the summary's `scripts/out` path to `out/`.

## GO / NO-GO

**NO-GO as a route to proof. GO for merging as a barrier refinement after the required edits.** The verified content is:
- Prop O and Prop F, both correct and elementary/probabilistic.
- A rigorous reduction of Ess to NO on two classes.
- A correct, explicit but derivative non-prime counterexample to smooth Ess.

None of this reaches the unreduced classes U1–U3, which are the old "bounded loads ⇒ structure" gap.

Merge suggestion: a BARRIERS sub-row under the W49 proportion row (130/147): "Ess reduced to NO for tangent-heavy sets at q ≡ 2 mod 3 (Prop O) and for linear 3-free sets (Prop F); smooth Ess false at q = 5^{odd}, C ≥ 9 (corollary of S_A); proofs need a property failing there (primality or char > C)".

SURVIVES AS ROUTE TO PROOF: no — Prop O and Prop F are correct but reduce Ess to NO only on classes no candidate YES family is known to occupy; the char-5 "Theorem 5" is a corollary of the known S_A prime-power construction (W33) and only re-proves that a proof must see more than p ≠ 3 (not necessarily primality: char > C is not excluded); U1–U3 remain the open "bounded loads ⇒ structure" problem.

Sources consulted: arXiv 1508.06020 (Cor. 6.10, Blokhuis–Brouwer statement); core.ac.uk/download/19764687.pdf (Result 3.3); arXiv 1308.1490 (Galois points, Yoshihara citation).
