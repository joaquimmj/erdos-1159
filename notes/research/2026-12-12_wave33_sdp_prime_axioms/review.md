# Review: W33-sdp-prime-axioms (adversarial)

Reviewer budget: 1 core, nice 19, about 6 CPU-minutes. My own scripts are in the session scratchpad and were not
added to the repo. They are: an independent GF(27) and PG(2,27) build with S_27, all W ⊂ {1..4}, true folds and the
one-point identity; S_q against every Ball row with the dual-line test switched off; and random+greedy t-fold sets
at p = 101 at the folds of the rows that actually apply. I edited no repo file except this review and committed nothing.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Lemma 3.1, the type of S_q | **CONFIRMED.** I re-derived it by hand: the counts sum to N and Σ j t_j = 2q(q+1). My own GF(27) code (a^3 = a + 1) gives type (470, 27, 52, 208), no 0-lines, and S minimal. The mechanism is already in W25-nondesarguesian §3 and in W30-sumproduct / W32 Prop. K. Only the closed-form type vector is new. |
| 2 | Lemma 3.2: true fold of U_{≥2} is q/3, margin (5q−9)/6, U_{23} margin | **CONFIRMED.** By hand: off S, Σ(x−1) = q−1 with each term ≤ 3, so the bound is attained at (a,0). By my code at q = 27: true fold 9, |U| = 287, margin +0.75(q+1), no dual line. |
| 3 | S_q satisfies every LP Ball row, C = 4..8, r = 3..15 | **CONFIRMED, and more robust than stated.** I dropped the congruence-based dual-line applicability test (`full_possible`), so every W with ceil fold in [1, q/2) is included. The minimum margin is unchanged: +0.75(q+1), then 0.82–0.83(q+1) at C = 4, and larger for C ≥ 5. This matters for Theorem 1. `full_possible` uses gcd and congruence conditions, which are not semialgebraic in real q. Stated with all rows unconditional, the theorem is clean. |
| 4 | Theorem 1: the augmented Tarski barrier | **CONFIRMED (logic). NOVELTY OVERCLAIMED.** It is W19-charfilter-barrier Theorem 1 applied to the augmented system. The only new input is the check that S_q satisfies the added rows (Lemma 3.2 plus row 3 above). Blokhuis holds trivially for any set of size about 2q. It must be called a corollary of W19 Thm 1, not a new theorem "not found in the repo". |
| 5 | One-point identity for Ball_true(U_{≥2}) | **ARITHMETIC ERROR (minor).** The correct form is (t_1 + (3p+1)/2)/(p+1) = mean_{Q∉S} b_1 + 3/2 − 1/(p+1) − t_1(s−1)/((p+1)(N−s)). The memo omits the −1/(p+1) term; exact check at q = 27 gives a difference of −1/28. Also, "fold = p+1 − max_P b_1(P)" takes the max over off-S points only. In general the minimum fold could come from an on-S point. It does not for S_q (a_1 ≤ 9 < 19), but the general statement needs max over all P of the tangent count. |
| 6 | Exact LP scan: counts cut by Blokhuis and by Ball rows | **CONFIRMED as computed** (the code is sound: 2-constraint vertex enumeration for the fold lower bound, a conservative dual-line test, exact simplex). **MISLEADING as a gain.** The C = 4 removals (4 at p = 101, 10 at p = 1009) are measured against the bare moment LP. W28-p6, measured against W1-A05 Thm 1, found Ball removes nothing at p = 101: only one size, at the 9 primes 53, 59, 83, 107, 113, 149, 179, 191, 197. So the net gain over the repo's known window is zero at p = 101, and has not been shown to be positive at 1009. |
| 7 | "Every applicable row has LP slack ≈ 0.104p² (C=5), 0.18p² (C=6), 0.23p² (C=7), 0.27p² (C=8) at the centre" | **WRONG LABEL.** These numbers are E for U_{≥2}. At every C ≥ 5 centre that row is *inapplicable*: `moment_lp.out` lists no U_{≥2} row there, because a dual line is possible. At the C = 6 and C = 8 centres there are **no applicable rows at all**. The applicable centre rows have 0.10p² (C = 5, W = {3,4,5}) and 0.069–0.072p² (C = 7, W = {4..7}). The table column, §0, the lead summary and the TRIED_LOG draft must be relabelled. Over all sampled sizes the minimum is 0.015p² (C = 7, s ≈ 2.38p, p = 101), matching what §2 states. |
| 8 | Lemma 4.1: random t-fold sets have excess O(p^{3/2}√log p) | **CONFIRMED** for t ≥ αp, and uniform in t ≤ (1−δ)p by monotonicity (a t′-fold set is t-fold), which the proof should say. |
| 9 | Theorem 2: the optimal fold–size theorem is inert for C ≥ 5 | **CONFIRMED only asymptotically and conditionally** (the hypothesis "slack ≥ cp²" is DATA). **The finite-p "DATA" claim is REFUTED as stated.** The explicit sets were built at folds 0.375–0.417p, which are the folds of the inapplicable U_{≥2} rows. The applicable lower-window rows have small folds. At p = 101 my random+greedy sets reach excess 5.8p at t = 8 and 6.2p at t = 10. The LP slack is only 1.49p (C = 7, s = 240, W = {3..7}) and 2.94p (C = 8, s = 263, W = {3..8}). So at the tested p, a stronger true fold–size theorem is *not* shown to be inert. The crossover cp² > p^{3/2}√log p with c ≈ 0.015 is astronomically large. The asymptotic conclusion stands, but the claim "inert already at the tested p" must go. |
| 10 | Conic exterior attains Ball at t = (p−1)/2 | **CONFIRMED** (classical; output checked). |
| 11 | Data on 14 sets | **CONFIRMED numerically** (Baer −0.20; Hermitian +1.30, where the minimum is the tangent row W = {1}; two-graph +0.75 / +0.82). **INTERNAL CONTRADICTION:** the TRIED_LOG draft says "Only Baer and unital violate a type-A axiom", but the table shows the Hermitian unital passing. Two of the sets used (p = 13 and p = 17 cap 5) are not minimal; this should be flagged. |
| 12 | "(max − mean) b_1 separates char 3 (≈ 1) from primes (0.2–1.0√p)" | **REFUTED by the memo's own data.** In raw units, p = 11 cap 4 has 0.75, which is *more* regular than S_27 (0.95), and p = 7 has 1.07. Normalised by √q, S_27 is 0.18 against 0.23 for p = 11. Here the two units are being mixed. The statement must say there is no clean separation at C = 4 and small p, and that growth with √p is visible only for C ≥ 5 witnesses. |
| 13 | §5 structural axioms (S_q violates Rédei and CD; not SdZ; no linear shadow) | Violations: **CONFIRMED** (they restate W31-directions and W32 Prop. K). "No linear shadow": **HEURISTIC**, correctly labelled. |
| 14 | ROUTE TO PROOF: no | **AGREED.** |

Literature and repo checks:
- The Ball 1996 statement is still unread in the primary source. It is consistent with the 5(p+1)/2 bound for t = 2 at primes quoted in arXiv 1703.07843 and with W28-p6 via arXiv 2512.24689. Keep "statement as in W28-p6".
- I found no source for an LP/Tarski barrier with prime axioms. The idea is a direct corollary of W19.
- Repeat check: the C = 4 part repeats W28-p6, which the memo admits. The axiom-escape idea is new as a write-up.
- Hygiene: no commits (the directory is not a git repository); `plane.py` is identical to wave30_incidence. A stray `scripts/__pycache__/` should be deleted.

## REQUIRED edits

1. **Relabel the centre slack (claim 7).** In §0, the §2 table column, the lead summary and the TRIED_LOG outcome, say that 0.104/0.18/0.23/0.27p² is the excess of U_{≥2}, which is **inapplicable** at those centres. Report the applicable centre rows instead: C = 5 0.10p², C = 7 0.07p², and none at C = 6 and 8. Report the overall minimum over sampled sizes as 0.015p².
2. **Theorem 2:** restrict it to the asymptotic and conditional statement. Delete "DATA at the tested p" and "inert there". Add that at p = 101 the best constructions found (excess 5.8p at t = 8, 6.2p at t = 10) exceed the LP slack of the low-fold lower-window rows (1.49p and 2.94p). A finite-p optimal fold theorem is therefore not excluded. Also say the explicit table uses the folds of the inapplicable U_{≥2} rows. Add the monotonicity sentence that makes Lemma 4.1 uniform in t.
3. **Theorem 1 novelty:** call it a corollary of W19-charfilter-barrier Thm 1, whose new input is Lemma 3.2 and the row margins. State the theorem with all Ball rows included unconditionally, i.e. drop the congruence-based applicability, which is not semialgebraic. Note that the S_q margins are unchanged (reviewer check). Credit W25 §3 / W30-sumproduct / W32 Prop. K for the S_q mechanism.
4. **One-point identity:** add the −1/(p+1) term, and take the max of tangents over all points, or justify restricting to off-S points.
5. **C = 4 scan:** state that the removals are relative to the bare moment LP, and that relative to W1-A05 Thm 1 the gain is zero at p = 101 (W28-p6). The "4/50, 10/156" figures must not appear as a gain in the TRIED_LOG.
6. **Tangent-regularity claim (claim 12):** remove "separates char 3 from primes". Raw p = 7 and 11 values (1.07, 0.75) bracket S_q (0.95, 0.99).
7. **TRIED_LOG draft:** change "Only Baer and unital violate" to "only Baer violates; the Hermitian unital passes (+1.30)". Flag the p = 13 and 17 sets as non-minimal.
8. **Hygiene:** delete `scripts/__pycache__/`.

## GO / NO-GO

GO for filing as a barrier entry (W33-sdp-prime-axioms) once edits 1–7 are made. NO-GO as a route to proof. The core negative result holds: S_q satisfies every counting-level prime axiom tested, so W19 Tarski still applies. Theorem 2 is correct only asymptotically. The finite-p "inert" claims and the centre-slack figures are mislabelled and must be fixed before filing.

SURVIVES AS ROUTE TO PROOF: no — the char-3 two-graph sets S_q satisfy every counting-level prime axiom tested (Blokhuis and all Ball rows, with or without the applicability test), so the augmented system is still covered by the W19 Tarski–Seidenberg barrier for every C ≥ 4; structural prime axioms need the missing "bounded loads ⇒ structured sub-configuration of size about p" step.
