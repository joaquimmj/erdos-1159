# Adversarial review: wave 55, corrected D3 lemma (`memo.md`)

Reviewer: independent adversarial review, 2026-12-13. About 15 core-minutes at nice 19 on one core. Own code is in the session
scratchpad and not stored in the repo: own GF(p^r) built from a primitive polynomial found by search, own PG(2,q),
HiGHS via scipy `milp`. Literature checked: Braun, arXiv 1808.02702, Table 1, and Ball's online table of (n,r)-arcs.
Repo files checked: BARRIERS_INDEX (rows 46, 86, 95, 159), TRIED_LOG (W51-gap-audit), and the wave-51 memo §5.2 and
its review.

## Verdict

- **GO** as a barrier refinement memo, once the required edits below are made. **NO-GO** as a route.
- The negative conclusion holds up and gets stronger. The memo's one "open" case (the unital and the Baer subplane
  at q = 9) is settled by the literature: D3 **fails** there.
- More generally, every D3 verdict at q ≤ 9 is fixed by the exact value of m₃(q), the least size of a 3-fold
  (dual) blocking set. None of them depends on the set S, so the q ≤ 9 data carry no information about S.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Restatement of D3: τ₃ < 3.5(p+1) − f ⟺ σ₃ < 0; for odd p this means σ₃ ≤ −1, and the +1 form means σ₃ ≤ −2 | CONFIRMED | Arithmetic re-derived. |
| 2 | f = 3q − (a−1)(a−4)/2 | CONFIRMED | Re-derived from the three moment identities (coefficients α = −2, β = 2, γ = −½), and checked on all 27 q = 7 CP-SAT sets. |
| 3 | Prop 1 (i)–(iii): σ₃(W) ≥ 0 for every W at primes p ≥ 7, so D3 at p ⟺ there is no (1..4)-set | CONFIRMED mod Ball. **REPEAT** of W51 Prop B (review claim 3) and W37 Result A. **Overstated interpretation** | Any lemma whose conclusion contradicts a theorem is "equivalent to NO". That holds for the last step of every proof by contradiction, so it does not show that a route through D3 is circular. The memo's "no non-circular proof can stop at it" and "no partly-true version" are rhetoric, not consequences of Prop 1. The real obstruction is Prop 2 (the covering step must use a property that S_A(3^h) lacks) together with the absence of any prime-only structure theorem. The same objection applies to "every Ball-completion lemma is NO-equivalent". |
| 4 | Lemma 2a: D(S_A(q)) = pencils at V, H, O minus VH and HO, so \|D\| = 3q − 2 | CONFIRMED (proof and computation) | Proof re-derived (F₃-linear kernel of x³ − mx; G₂ uses m/ν). Own code finds that D equals the predicted set exactly at q = 9 and q = 27, and that the load classes of all non-vertical lines agree at q = 81 and q = 243. This extends the wave-51 review's description at q = 9, 27 (BARRIERS row 159) to every q = 3^h, with a proof. |
| 5 | Prop 2: τ₃(D(S_A(q))) ≥ q, so σ₃ ≥ q/2 − 5.5; D3 fails for q = 3^h ≥ 27 | CONFIRMED | The q − 1 direction points other than V and H have d = 1, and every line other than ℓ∞ meets ℓ∞ once. Own ILP gives τ₃ = 11 at q = 9 and 29 at q = 27, both exact: \|D\| + τ₃ = 4q, σ₃ = 1 and 10. |
| 6 | Prop 3: Σd = f(q+1), Σd(d−1) = f(f−1); the uniform dual gives E⁺ < (q² + 8q + 1)/2; centre variance 3q² − 8q + 4; Poisson(3) E(X−3)⁺ = 0.672 | CONFIRMED; **folklore** | Standard double counting (compare W37 Prop A1, which says moments fix \|U\|). All numbers re-derived. The identities were also checked on the 27 q = 7 sets. Label it [solid, folklore], not new. |
| 7 | Lemma N (deficient points are near-(1,4) pencils) | CONFIRMED (elementary) | Checked pointwise on all 27 q = 7 sets: the identity g₂ + 2g₃ + 3g₄ = q + a − 1 (or 2q + a − 1 for P ∈ S) and the bound on g₄. "All but at most two lines have load 1 or 4" is just the definition d ≤ 2. |
| 8 | Line-demand bounds (LBline) | CONFIRMED | For ℓ ∉ D the bound uses some ℓ ∉ A, so the min over ℓ ∉ D is valid. |
| 9 | q = 7 data: σ₃ = 0 at s = 12, 13, 14, 19, 20 and 1–2 at s = 15..18 | CONFIRMED (own recomputation of all 27 sets) | Got {12: 0,0,0; 13: 0,0,0; 14: 0,0,0; 15: 1,1,1; 16: 2,1,2; 17: 1,2,2; 18: 1,1,1; 19: 0,1,1; 20: 0,0,0}. This is **weak data**: three CP-SAT seeds per size, several with identical profiles (probably isomorphic), and some equal in profile to stored sets (q7_k5_s16 ≈ s16_seed2, q7_k6_s20 ≈ s20_seed1/2, q7_k6_s19 ≈ s19_seed2). "The centre is farther from Ball" is a minimum over at most three samples. The values are bounded below by 0 regardless, because m₃(7) = 28. |
| 10 | q = 8, s = 23: σ₃ = −0.5 (the +2 form holds, the +1 form fails) | CONFIRMED (own ILP on the W28 incidence, checked to be a projective plane) | f = 15 and τ₃ = 16 (exact). The value is **forced to be minimal**: m₃(8) = 73 − m₆(2,8) = 73 − 42 = 31 (Braun Table 1, exact), so σ₃(W) ≥ −0.5 for every W in PG(2,8). This set's D completes to a minimum 3-fold blocking set of PG(2,8). That is the whole content of "D3 holds at q = 8". |
| 11 | q = 5: σ₃ = −1, holds | CONFIRMED; **forced** | m₃(5) = 31 − m₃(2,5) = 31 − 11 = 20, so σ₃ ≥ −1 for every W. |
| 12 | q = 9 (D ≠ ∅): σ₃ = 1, 7, 7, 1; D3 fails | CONFIRMED but **forced, no information** | m₃(9) = 91 − m₇(2,9) = 91 − 55 = **36** (Braun Table 1, exact for q ≤ 9). So σ₃(W) ≥ 36 − 35 = +1 for **every** line set W of PG(2,9), and D3 is false at q = 9 for every S. |
| 13 | q = 9 unital and Baer subplane (D = ∅): "open, D3 ⟺ m₃(9) ≤ 34, ILP [31, 36]" | **REFUTED as open; settled by the literature** | m₃(9) = 36, so σ₃ = 1 and D3 fails on both. The CP-SAT UNKNOWN in `out/m3_q9_sat.txt` is superseded. The ILP upper bound of 36 is optimal. The repo already cites Braun's tables (BARRIERS row 95, wave 38), so this was findable in the repo. |
| 14 | q = 11 Klein σ₃ = 7; q = 27 σ₃ = 10 | CONFIRMED as stored (Klein not rerun; q = 27 rerun, exact) | These two values, and q7_cap4 = 2, **repeat W51 §5.2 "Distance"** (q7: 2, Klein: 7, S_A(27): 10). |
| 15 | q = 16: σ₃ ≥ 8.5, table range [8.5, 14.5] | **ARITHMETIC ERROR** | `out/d3_q16.txt` has f = 39, τ₃ ≤ 34 and dual bound 28, with 3.5·17 = 59.5. That gives σ₃ ∈ **[7.5, 13.5]**, and the output itself prints sig3 = +13.5. D3 still fails. |
| 16 | "\|D\| + τ₃ ≥ 4q on every set except q = 8, s = 23" | TRUE but **mis-read** | At q = 5, 7, 8, 9 this is exactly m₃(q) ≥ 4q − 1 (m₃ = 20, 28, 31, 36). It says nothing about D(S). Only Klein, q = 16 and q = 27 are evidence about the sets. |
| 17 | Barrier filing reason: "D3 does not hold at q = 9 (D ≠ ∅) or q = 27, so it is not 'also true in char 3'" | **Partly invalid** | The q = 9 half is forced by m₃(9) = 36 (claim 12). Only Prop 2 (q = 3^h ≥ 27) supports the char-3 statement. |
| 18 | The D3 statement as quoted: "for every (1..4)-set S ⊂ PG(2,p), p prime ≥ 7" | **Literally false**, as the memo implicitly knows | (1..4)-sets exist at p = 7 and p = 11 (stored witnesses). D3 is only meaningful for p ≥ p₀, beyond the last prime with a (1..4)-set. Say so explicitly instead of implying the statement is contingent. |
| 19 | Novelty paragraph | **Needs correction** | Prop 1 = W51 Prop B. Lemma 2a extends a known description to all 3^h (new proof). Prop 2's bound τ₃ ≥ q is new in the repo but elementary. Prop 3 and Lemma N are folklore or elementary. The q7/Klein/S_A(27) values repeat W51. New data: the 27 CP-SAT q = 7 sets and the q = 8, 9, 16 rows, all forced or uninformative at q ≤ 9. |
| 20 | ROUTE TO PROOF: no | CONFIRMED, with the reason reworded | See R4. |

## Required edits

- **R1 (q = 9 settled).**
  - In §0, §5, §7 Outcome and the untried variants, replace "open / undecided ([31, 36]) / D3 ⟺ m₃(9) ≤ 34" with:
    "m₃(9) = 36 (complement of a maximal (55,7)-arc; Braun arXiv 1808.02702 Table 1, exact for q ≤ 9), so
    σ₃(W) ≥ 1 for every W ⊂ PG(2,9) and D3 fails on the unital and the Baer subplane."
  - Remove the untried variant "decide m₃(9) ≤ 34", and mark `m3_q9_sat.txt` as superseded.
- **R2 (forced values at q ≤ 9).**
  - Add a short statement: m₃(5, 7, 8, 9) = 20, 28, 31, 36 (Braun Table 1), so σ₃(W) ≥ −1, 0, −0.5, +1 for every
    W at these q.
  - Every D3 verdict at q ≤ 9 therefore follows from m₃(q) alone. That covers both "holds" cases (q = 5, and q = 8
    with s = 23, where D completes to a minimum 3-fold set) and every q = 9 failure.
  - Reword the "\|D\| + τ₃ ≥ 4q" bullet and §6 item 3 accordingly. Only Klein, q = 16 and q = 27 are set-specific.
  - Drop q = 9 from the barrier-filing reason; keep only Prop 2 (q = 3^h ≥ 27).
- **R3 (q = 16 arithmetic).** Change σ₃ ≥ 8.5 / [8.5, 14.5] to σ₃ ≥ 7.5 / [7.5, 13.5], in §0, the §5 table and the
  TRIED_LOG draft.
- **R4 (Prop 1 interpretation).**
  - Credit Prop 1 to W51 Prop B (review claim 3) and W37 Result A, not "review claim 7".
  - Delete or soften these phrases: "no non-circular proof can stop at it", "no partially-true or testable form",
    and "every proof of D3 is a proof of NO … its hypotheses are contradictory, so the structure step already
    contains the whole difficulty". The last of these applies to the final lemma of every proof by contradiction.
  - Replacement wording: "At primes where (1..4)-sets exist, D3 has no true instance, so data there can only show
    trends. The substantive obstruction is Prop 2: the covering step must use a property that S_A(3^h) lacks, and
    no such prime-only structure theorem is available."
  - Apply the same change to the "every Ball-completion lemma σ_t(Y(S)) < 0 is NO-equivalent" bullet and to the
    final ROUTE line.
- **R5 (statement range and repeat).**
  - State D3 for p ≥ p₀, beyond the largest prime with a (1..4)-set. As written in W51 §5.2 ("every prime p ≥ 7")
    it is refuted by the stored q7 and Klein witnesses.
  - Credit W51 §5.2 "Distance", which already measured D3 failing (q7: 2, Klein: 7, S_A(27): 10).
- **R6 (filing).**
  - File the memo as a refinement of BARRIERS row 159 (BR-1 killed), not as a new barrier row: Lemma 2a for all 3^h
    plus the Prop 2 bound.
  - The TRIED_LOG entry should say "partial repeat of W51-gap-audit (BR-1, §5.2)" and "Reviewed (adversarial): GO
    as barrier refinement after R1–R8".
- **R7 (labels and hygiene).**
  - Label Prop 3 and Lemma N as [solid, folklore/elementary].
  - Label the "centre farther from Ball" q = 7 statement as weak data: three seeds per size, probable isomorphic
    duplicates, and overlap with the stored sets. Give a count of distinct sets, or say "46 set instances (fewer
    distinct)".
  - `d3_eval.py` flags non-exact τ only for t = 3. The printed σ₂ and σ₄ can come from time-limited solves; for
    example, S_A(27) σ₄ = +22 uses τ₄ = 69, which is not certified. Flag these or do not quote them.
  - `out/d3_q9.txt` contains W19_q9_0 (s = 18), which duplicates S_A(9). Say so.
- **R8 (wording).**
  - Fix the ambiguous "σ₃ = 1 (S_A(9), s = 22)" in §0. It should read "S_A(9) (s = 18) and the W19 s = 22 set".
  - Rewrite the garbled §1 sentence "Ball's t = 3 bound applied to D ∪ A is (p+1)/2 + O(1) beyond f + τ₃ only if
    τ₃ is small".
  - Label "m₃(p) ≈ 4p − O(1)" as [heuristic/conjectural]. Csajbók–Héger concerns t = 2.

## Independent checks run

- S_A(9), S_A(27): load range 1..4, s = 2q, \|D\| = 3q − 2, and D equals the three pencils minus VH and HO exactly.
  τ₃ = 11 and 29 (HiGHS, optimal), so σ₃ = 1 and 10.
- S_A(81), S_A(243): load classes of all q² non-vertical lines agree with Lemma 2a (160 = 2(q−1) and 484 = 2(q−1)
  D-lines among them).
- q = 7: all 27 CP-SAT sets. Checked load range, the f formula, both moment identities, Lemma N pointwise, and τ₃
  (exact). The σ₃ values agree with `out/d3_q7.txt`.
- q = 8, s = 23 (W19 set, W28 incidence verified to be a projective plane): f = 15, τ₃ = 16 exact, σ₃ = −0.5. The ILP
  for m₃(8) returned 31 with a dual bound of 29 in 300 s; the literature gives 31 exactly.
- Literature: Braun 1808.02702 Table 1 (exact m_r(2,q), q ≤ 9) gives m₃(2,5) = 11, m₅(2,7) = 29, m₆(2,8) = 42 and
  m₇(2,9) = 55. Ball's online table agrees.

SURVIVES AS ROUTE TO PROOF: no — D3 has no true instance at primes (Ball; a repeat of W51 Prop B); every q ≤ 9 verdict, including the "open" q = 9 cases, is forced by the exact value of m₃(q) (m₃(9) = 36, so D3 fails there); and the covering step fails on the whole S_A(3^h) family for q ≥ 27 (Prop 2, confirmed), so the missing prime-only structure theorem is still the entire difficulty.
