# Review: W42-tangency-bezout (tangency-weighted Bezout count, gap R1 of W40 Prop U)

Reviewer: adversarial review, 2026-12-13. Budget: one core, nice 19, about 25 CPU-minutes, including an independent
re-implementation. No repo file other than this one was touched. No git operations.

## Independent checks performed

- **Re-derivation.** I re-derived Theorem A2*-W, Prop UT (a)–(d), Cor H, the formal ceilings, Prop LC and the
  t3 arithmetic by hand.
- **Independent code.** `rev.py` (session scratchpad outside the repo, not committed) shares no code with
  `tw.py` or W40 `common.py`:
  - its own GF(p) and GF(9) arithmetic (x² = x + 1, matching only the encoding of the stored q = 9 sets);
  - its own random projective frame;
  - its own nullspace and least-degree search;
  - η_Q built by full substitution and root orders by Taylor shift, instead of the derivative shortcut in `tw.py`;
  - s_P, r_P and the tangent cone from the full Taylor expansion H(c+u, m+v).

  For every analysed H it asserts the following:
  - the A2*-W inequality and the per-Q bound Σ I ≤ h;
  - UT(a): I ≥ s_P, with I > s_P ⟺ L_Q ∈ TC_P;
  - UT(b): Y = m ∈ TC_P ⟺ r_P > s_P;
  - UT(c): the number of contributing Q is at most s_P − [r_P > s_P];
  - UT(d): a^w_m ≤ Σ n_P s_P + E_m, and Σ r_P ≤ h;
  - Cor H: there is no tangency at an A-point when s_P = 1 < r_P.
- **Sets.** q7_cap4 and Klein q11_cap4 use all 57 and 133 lines. q13_cap5 uses 8 random lines. q9 sets[0] uses all
  91 lines. Each was run with M' = all clean directions and M' = all R_m ∉ S, with 3 random least-degree H per line.
- **Results.** There were **0 assertion failures** over about 1 860 curves and 1.3·10⁵ (P, Q) incidence checks
  (UT(a)), plus 4.5·10⁴ UT(b) checks.

| set | M' | t̄ (mine) | t̄ (memo) | baseline | max a^w_m/(Ch) |
|---|---|---|---|---|---|
| q7_cap4 | all | 1.23 | 1.18 | 1.28 | 0.92 |
| q7_cap4 | allR | 1.20 | 1.22 | 1.28 | 0.92 |
| Klein | all / allR | 0.000 / 0.000 | 0.00 / 0.00 | 0.96 | 0.56 |
| q13_cap5 (8 lines) | all / allR | 1.69 / 1.61 | 1.70 / – | 1.50 | 0.48 / 0.52 |
| q9 sets[0] | all / allR | 0.77 / 0.78 | 0.76 / – | 1.04 | 0.65 / 0.68 |

The data reproduce within sampling noise. Klein T = 0 is reproduced on every line, and Klein has no singular secant
points at all.

- **Repeat check.** TRIED_LOG lists this exact variant only as "untried" under W40-defect-ilp, and the W40 review
  row 2 names the gap. BARRIERS_INDEX has no tangency-weighted Bezout row. The lead is **not a repeat**.
- **Literature.** A quick web search (Rédei polynomial / Szőnyi–Weiner / intersection multiplicity / dual curve)
  found nothing that states this specific weighted count. Counting roots of Rédei-type polynomials with multiplicity
  is classical, though (Szőnyi–Weiner lemma and the stability papers; e.g. arXiv math/0304463, arXiv 1310.7207).

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Theorem A2*-W | **VERIFIED (SOLID)** | ord_m η_Q = I_P(L_Q, H) because the parametrisation t ↦ (y₀ − x₀t, t) is linear with non-zero derivative. Per Q, Σ ≤ deg η_Q ≤ h. Centres are counted at weight 1, and z(\|M'\| − h) ≤ h(\|M'\| − h) needs \|M'\| ≥ h. This is the routine extension of A2*. No counterexample. |
| 2 | Prop UT (a)–(d) | **VERIFIED (SOLID)** | Standard local intersection theory, and all four parts were asserted without failure in my code. (d) is stated with r_P where s_P would be sharper; harmless. |
| 3 | Cor H | **VERIFIED as stated in the memo body; OVERSTATED in the lead summary** | The body correctly says excess at A can still come from simple roots and singular points, which the construction "controls neither" way. The lead says the construction "forces zero excess at points of A". Correct reading: the *forced* multiplicity contributes zero excess. The 2- and 4-secant simple roots (all secants at d0 = 0) are unconstrained (R6). |
| 4 | Formal ceilings | **VERIFIED in substance, ALGEBRA ERROR in the A2* formula** | Ceiling \|A\|/(C+1) under simple contact: correct (E_m ≤ Σ s_P ≤ h). A2* at d0 = 0: f(2p+1−f) = (p+1)(5p+2)/9, **not** 5(p+1)²/9. So the threshold is (5p+2)/(9(1 + t̄/(p+1))) = 5p/9 + 2/9 − (5/9)t̄ + O(1/p). The t̄ = f case is (5p+2)/12, not 5(p+1)/12. `t3_thresholds.py` uses the correct expression, so the printed numbers (0.5578p, 0.4183p at p = 101) are right and the memo's closed forms are wrong. The shift (5/9)t̄ and all conclusions are unchanged (R2). |
| 5 | Prop LC | **Rank statement VERIFIED but trivial. "Costs one linear condition per unit" is HEURISTIC, not SOLID** | The satisfied functionals all vanish at H, so they lie in H^⊥, of dimension d − 1. That is the whole proof. It does not bound \|Λ_H\|: chance tangencies are free, which is exactly the baseline. The duality reading (L_Q tangent at P ⟺ ℓ_P tangent to H^∨ at Q) also needs P to be a smooth point of H, besides reflexivity (R4). |
| 6 | Dimension heuristic | **VERIFIED as HEURISTIC; minor number** | The margin omits −h(\|M'\| − h), so it is conservative. Fine. −0.27p² is the p = 101 value; asymptotically it is −0.30p² (β = 1/3). It assumes general position, which is precisely what an extremal S might violate (the A2 alignment). It is correctly labelled HEURISTIC. |
| 7 | Data: chance level | **REPRODUCED; one summary sentence FALSE** | "Every value is within 0.4 of the baseline" is false: Klein (all) 0.00 vs 0.96, q17_cap5 1.35 vs 1.98, q27 0.55–0.60 vs 1.22 (gaps 0.6–0.96). The true statement: **never more than about 0.33 above the baseline** (the maximum is the clean-only near-miss pencils, 1.77 vs 1.44), and up to 0.96 below. The conclusion (no super-chance excess) survives, and is if anything stronger (R1). |
| 8 | Greedy / T_need / a^w > Ch | **VERIFIED from data/\*.json** | The "t̄ ≤ 2.5 on full pencils" qualifier is needed and present. But the q13_cap5 d0-class greedy reaches t̄ = 4.45 mean (7.2 max), and the clean-only near-miss pencils reach 5.2–6.3. These belong in the TRIED_LOG outcome (R3). The max T_gr/T_need values match the JSON. |
| 9 | Kill criterion | **Literal criterion FAILED; "kill in substance" is a judgement I accept** | Random-H mean excess exceeds 1 at every prime except 11. The greedy excess exceeds it by up to about 1.5 on full pencils, and individual curves reach 3.67 at q = 7. The lead says "exceeded by at most 0.8", but the TRIED_LOG says "up to 1.8 at p = 13–37" (a value, not an excess). These must be made consistent and must say which H is meant (R3). The substantive argument (O(1) and decreasing T_gr/T_need against Θ(p) needed) is sound. |
| 10 | Char-3 control | **VERIFIED** (q9[0] reproduced; q27 numbers match the JSON) | – |
| 11 | Labels / hygiene | **Mostly fine** | The scripts import W40 `common.py` read-only, as claimed. Outputs are in data/. Novelty wording is cautious and acceptable, but should acknowledge that multiplicity counting in Rédei / dual-curve arguments is classical (R5). |

## REQUIRED edits

- **R1 (chance-level sentence).** Replace "every value is within 0.4 of its baseline" (lead, §0 row 7, §4 reading 1,
  BARRIERS row, TRIED_LOG) with: "never more than about 0.33 above the baseline Σn_P/(q+1); several sets are well
  below it (Klein 0 vs 0.96, q17_cap5 1.35 vs 1.98, q27 0.6 vs 1.22)".
- **R2 (A2* algebra).** In §3 and §0 row 4, replace:
  - f(2p+1−f) = 5(p+1)²/9 → (p+1)(5p+2)/9;
  - the threshold → 5p/9 + 2/9 − (5/9)t̄ + O(1/p);
  - 5(p+1)/12 → (5p+2)/12 (≈ 0.417p, unchanged).

  Make the same fixes in the lead summary, the BARRIERS row and the TRIED_LOG.
- **R3 (kill-criterion bookkeeping).** State explicitly that the literal criterion "weighted within 1 of unweighted"
  is **not met** for random H at p = 7, 13, 17, 19, 37 (excess up to 0.77 over 1) or for greedy H (up to about 1.5
  over 1 on full pencils). Make the lead, §4 and the TRIED_LOG agree: drop "up to 1.8 at p = 13–37" or call it a
  value. Label "KILL in substance" as a reviewer-accepted judgement, not as the criterion being satisfied. Add the
  q13_cap5 d0-class greedy t̄ = 4.45 (max 7.2) and the clean-only near-miss greedy t̄ = 5.2–6.3 to the TRIED_LOG
  outcome.
- **R4 (Prop LC label).** Only "satisfied tangency functionals have rank ≤ d − 1 on the family" is SOLID, and it is
  trivial. Relabel "tangency costs one linear condition per unit / excess beyond chance needs dependent functionals"
  as HEURISTIC. In the geometric reading, add "at smooth points P of H" next to the reflexivity hypothesis.
- **R5 (novelty).** Add one sentence: counting roots of Rédei-type / dual-curve polynomials with multiplicity is
  classical (Szőnyi–Weiner and successors). Novelty is claimed only for this application to the A2*/Prop U count.
- **R6 (Cor H wording in the lead and ROUTE line).** Change "the Lemma-T construction forces zero excess at points of
  A" to "the multiplicity forced by the Lemma-T construction contributes zero excess at A-points. Tangencies at
  simple roots (all secants at d0 = 0) and at singular points are not excluded, only not forced."
- **R7 (minor).** Dimension heuristic: "≤ −0.27p² (p = 101; → −0.30p² asymptotically)".

## GO / NO-GO

- **GO** as a barrier / reduction row (BARRIERS_INDEX + TRIED_LOG), after R1–R7.
- **NO-GO** as a route to proof. The weighted inequality is valid but only as strong as a mechanism that forces
  tangencies at A-points. None exists: the Lemma-T multiplicities sit on the horizontal tangent. Large excess is an
  unproved envelope-curve (S*-type) structure statement. Measured excess is O(1) at or below chance, and
  T_gr/T_need decreases with p.

SURVIVES AS ROUTE TO PROOF: no — the tangency-weighted A2* is a correct but routine refinement. The Lemma-T
construction forces no tangency at points of A. The measured excess is O(1), at or below chance, against the Θ(p)
needed. A Θ(p) excess would need an unproved S*-type envelope-curve structure. So the threshold moves by about
(5/9)t̄ ≈ 0.8 directions only.
