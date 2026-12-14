# Review: W38-m4-upper-half (adversarial)

Reviewer date: 13 December 2026. Compute: about 10 CPU-minutes, one core, nice 19. Independent scripts were written from
scratch (not importing the lead's code) in the session scratchpad: `rv/win.py` (window, types, W1-A05 baseline under
two readings), `rv/lq.py` (Prop. U with Lemma Q as actually proved), `rv/thm2.py` and `rv/depth.py` (baseline with
W1-A05 Thm 2), `rv/chk.py` (Prop. K for all odd primes ≤ 61, independent recheck of the stored record arcs). None of
these were added to the repo. Literature: arXiv 1808.02702 and 2106.05908 and arXiv 2512.24689 were downloaded and read
in the relevant parts.

## Overall verdict

The qualitative conclusion holds: **no route to proof**. Size bounds cannot empty the upper half (Prop. K is correct
and the Braun records are correct), and every blocking-type cut found here acts only at the top of the window. But
the memo's **quantitative accounting of what known and new tools remove is wrong in three places**. Lemma Q is
stated much more weakly than its own proof gives. With the bound the proof actually gives, and with the repo's
W1-A05 Thm 2 included in the baseline, the upper-half removals for 7 ≤ p ≤ 1000 are **561 of 6623, not 227 + 0**.
The record tables are also attributed to the wrong author. These must be fixed before the memo is logged.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Moment identity 8f = 24p+9−u², moment window, the t0 formula for general (s,4)-arcs, the T1 window 2p+5/2 ± 2√(p+17/16), the mirror s ↦ 4p+5−s | **holds** (re-derived by hand; all windows in the §1 table reproduced exactly for p = 5..31; upper-half count 6623 for 7 ≤ p ≤ 1000 reproduced) |
| 2 | q = 9: Baer subplane (13) and Hermitian unital (28) at the two ends, f = 0, 13+28 = 4q+5 | **holds** |
| 3 | Known arc bounds remove 0 upper sizes for p ≥ 7 (Ball 1996 m_4(p) ≤ 3p+1; exact m_4(5,7,11) = 16, 22, 32) | **holds**. The table values were checked against arXiv 1808.02702, Tables 1–3. |
| 4 | "W1-A05 Thm 1 removes 227/6623" and "every removal listed is valid with either reading" (pencil branch 2p−2 vs trivial p+1) | **227 holds; the "either reading" sentence is FALSE.** With the p+1 reading only 201 are removed. 26 sizes differ, e.g. (29,71), (47,110), (71,161), (97,216). However the 2p−2 reading is actually **valid in the upper half**, by a mod-3 weight argument (see R2). So the code is right and the prose is wrong: §3.2 says the trivial p+1 "is what remains if D contains a dual line", which is false. |
| 5 | Baseline = "every known tool" | **flawed (incomplete).** (a) W1-A05 **Thm 2** (case A, f ≥ 3(p+1)/2, a repo SOLID result) is omitted from the baseline. It holds in the upper half: Blokhuis on D, or a pencil in D, and then f ≥ 2p−2 ≥ 3(p+1)/2. It alone removes **265 further** upper sizes (492 with Thm 1). Its first examples are exactly the memo's "conditional" list: (17,44), (31,75), (53,122), (59,134), … (b) The repo's exact counting certificates (README; `results/counting/NOTE.md` §8) already give minimal cap-4 sets |S| ≤ 43 at p = 17 and ≤ 47 at p = 19. Those remove 44–45 and 48–49, while the memo credits only 45 and none. p = 13 is settled outright (c = 5). |
| 6 | Lemma Q (cases A/B: a no-tangent point Q ∉ S forces f ≥ p+1) | **holds, but understated.** The proof itself establishes f ≥ 2p − 3 − g4 ≥ 2p − 3 − ⌊(a−2)/2⌋. In the case g4 = 0 the weight argument gives f ≥ 2p−2. The statement throws this away and keeps only p+1. Nit: "a ≤ 2p−6 holds throughout the window" is false at p = 5 (a up to 7 > 4). State the lemma for p ≥ 7. |
| 7 | Prop. U (W28 Prop. 3 extended to s ≥ 2p+2: Ball on U / Blokhuis on D, or a no-tangent Q with t2 ≥ p+3−a and Bruen's (t+1)p−t+2) | **holds** (re-derived: the t-fold property of U at points of S and off S, g2 ≥ p+3−a, Bruen's arithmetic, and the crossover t ≤ (q+3)/4). It needs S minimal. That is WLOG for existence but not size-by-size, so say "minimal sets" wherever sizes are "removed". |
| 8 | "Prop. U + Lemma Q add 0 sizes beyond W1-A05; 334 only if no-tangent points could be excluded" | **REFUTED as stated.** With Lemma Q as actually proved (f ≥ 2p−3−⌊(a−2)/2⌋ in branch (ii), cases A/B), the 334 "conditional" removals are **unconditional** (independent recount: exactly 334). Against the corrected baseline (Thm 1 + Thm 2 = 492), Prop. U + strong Lemma Q add **69**. The total is **561/6623 (8.5%)**. All removals lie within the top 8 sizes (depth from top: 0:134, 1:127, 2:106, 3:77, 4:56, 5:30, 6:20, 7:11). Per prime, 0–6 sizes are removed (p = 997: 2052, 2055, 2057, 2058 of 1997..2059). So "only top sizes" still holds. At p = 17 the result (44, 45) agrees with the repo's certificate bound ≤ 43. |
| 9 | W28 untried variant: only Bruen (t+1)q−t+2 for line-containing t-fold sets | **holds as a report of what was found** (2512.24689 §2.1 checked verbatim). Not checked: Ball, "On intersection sets in Desarguesian affine spaces", Europ. J. Combin. 21 (2000), which may improve Bruen's affine bound when gcd(t,q) = 1; a web search did not confirm. For scale: an affine bound of tp−1 in branch (ii) would have given 187 extra removals under the weak Lemma Q. Add this as an untried variant, not as a claim. |
| 10 | Prop. K: C_1 ∪ C_n ∪ {O} is a (2p+3,4)-arc, every line through O has load 3; m_4(p) ≥ 2p+3 | **holds.** Proof re-derived. Independent check for every odd prime 3 ≤ p ≤ 61: size 2p+3, max load 4, the loads through O are all 3, and the external-line counts match the stored out-file (869 at p = 61). Novelty wording "probably classical, not found" is appropriate. Note that it improves W33's two-conic remark (2p+2) by one point; cross-reference W33. |
| 11 | Records vs T1 top | **holds with one wording fix**: "at or above the top for p ≤ 23" is false at p = 5 (16 < 17). Say 7 ≤ p ≤ 23. The values 38..40, 48..52, 52..58, 58..70, 70..88, 75..94 match 1808.02702 Table 2/3, and 2106.05908 contains no m_4 improvement. |
| 12 | Reproduced records 48 (p = 17), 58 (p = 23) | **holds** (independent recheck of `out/max_p17_m8.txt`, `out/max_p23_m11.txt`: max load 4, t0 = 55 and 99). "Optimal in class" rests on CP-SAT OPTIMAL status (solver-trusted, no certificate). |
| 13 | Literature attribution "Kurz, arXiv 1808.02702 / 2106.05908" | **WRONG.** Both papers are by **Michael Braun** (Darmstadt). PRIOR_ART already lists them as Braun. Every "Kurz" in the memo, the summary and the TRIED_LOG draft must become "Braun". |
| 14 | "Quartic curves give ≤ p+1+3⌊2√p⌋ (Serre)" | **imprecise**: this holds only for absolutely irreducible smooth (genus 3) quartics. The conic pair of Prop. K is itself a reducible quartic with 2p+2 points. Say "absolutely irreducible quartics". |
| 15 | Random/alteration constructions give O(p^{3/4}) | **holds** (standard first-moment deletion) [heuristic label fine]. |
| 16 | t0-sweep asymmetry | **heuristic, correctly labelled.** The memo itself shows the search misses the unital and the q = 27 54-set, so no inference. The sentence "At p = 11 (c = 4) the search found only s = 21" is unclear. Rephrase it. |
| 17 | "What would remove the whole upper half" (external-line statement; ≈2p excess needed for t-fold sets, factor 3.3–4.7) | **plausible, inherited** from W28 via the mirror symmetry of f. Not independently recomputed. Label it as inherited. |
| 18 | ROUTE TO PROOF: no | **agrees.** After the corrections the cuts still act only on the top ≤ 8 sizes (out of ~2√p ≈ up to 63 at p = 1000), and the middle of the upper half is untouched. |

## Repeat / barrier check

- Not a repeat. BARRIERS_INDEX (W33 row) and TRIED_LOG W33 already state that "the upper half needs m_4(p) ≥
  2p+2.5+2.45√p (open)". This memo answers that remark for 7 ≤ p ≤ 23 (Braun's records already exceed the window top)
  and adds the +1 two-conic-plus-centre construction. Cite W33 explicitly in the TRIED_LOG draft as the source of
  the question.
- W28 (TRIED_LOG line ~1921) recorded that Prop. 3 cannot touch s ≥ 2p+2. Prop. U is the extension, so this is
  consistent.

## REQUIRED edits

- **R1 (attribution).** Replace "Kurz" by "Braun" everywhere: memo §0, §1 table header, §2, §4, §8, §10. Also change
  "Kurz's tables" to "Braun's tables (1808.02702, update 2106.05908)".
- **R2 (W1-A05 case A in the upper half).** Delete "the trivial alternative f ≥ p+1 … is what remains if D contains a
  dual line" and "Every removal listed is valid with either reading" (false: 26 sizes differ). Replace them with the
  pencil argument:
  - Let Q be a point whose whole pencil lies in D. In a minimal set Q ∉ S. Then g3 = a−2 ≥ 1 and g2 = p+3−a ≥ 1.
  - Every point off S has weight ≡ c := s−1−p ≢ 0 (mod 3).
  - So one of the two load classes through Q has the wrong weight. Its ≥ p−3 off-S points other than Q need further
    defect lines, which are pairwise distinct and miss Q.
  - Hence f ≥ 2p−2, valid in the upper half.
- **R3 (Lemma Q).** Restate Lemma Q as f ≥ 2p − 3 − ⌊(a−2)/2⌋, which is what the proof gives, plus f ≥ 2p−2 when g4 = 0.
  Restrict it to p ≥ 7 (or a ≤ 2p−6).
- **R4 (baseline).** Add W1-A05 Thm 2 (case A, f ≥ 3(p+1)/2, valid in the upper half by R2) to the "known" baseline.
  Also mention the repo's exact certificate bounds (p = 17: ≤ 43; p = 19: ≤ 47; p = 13 settled). Then
  "essentially untouched by every known tool" must become "untouched except for the top ≤ 8 sizes".
- **R5 (numbers).** Replace the §0 bullets, the §3.2/§3.3 results, the §6 row "+334 conditional", the §8 rows and the
  TRIED_LOG outcome with the corrected counts (7 ≤ p ≤ 1000, minimal sets):
  - W1-A05 Thm 1: 227.
  - Thm 1 + Thm 2: 492.
  - Prop. U + Lemma Q (as proved): +69.
  - Total: 561/6623, all within the top 8 sizes.
  - The 334 sizes are no longer conditional.
  - Fix `scripts/baseline_vs_new.py` (Lemma Q threshold `p+1` → `2*p-3-(a-2)//2`; add Thm 2 to `known_ok`), rerun it,
    and regenerate `out/baseline_vs_new.out` and `out/noQ_beyond_known.out`. Rewrite the "conditional" paragraph:
    the remaining asymmetric gap is case C plus the middle sizes.
- **R6 (wording).**
  - "records ≥ top for p ≤ 23" → "for 7 ≤ p ≤ 23".
  - Serre bound → "absolutely irreducible quartics".
  - Say "minimal" wherever sizes are said to be removed by Prop. U / Lemma Q.
  - Label §6's "≈2p excess / factor 3.3–4.7" as inherited from W28 (not recomputed).
  - Fix the date line (memo says 13 December, the directory says 12) and the unclear p = 11 sentence in §5.
- **R7 (untried variant).** Add: check Ball, Europ. J. Combin. 21 (2000) "On intersection sets in Desarguesian
  affine spaces" for an improvement of Bruen's affine t-fold bound when gcd(t,p) = 1. This would strengthen branch (ii)
  in case C.
- **R8 (hygiene, minor).**
  - Remove the empty `out/sweep_max.log` and `out/sweep_t0.log`, or note them.
  - The §9 reproduction list omits `noQ_gain.out`'s companion scripts `cpsat_arc.py`, `orbit_arc.py`, `check.py` as
    inputs. Fine, but list all scripts present.
  - Cross-reference W33 for the two-conic remark and the "upper half needs m_4 ≥ …" question.

## GO / NO-GO

**GO for logging (as a barrier/audit entry) after R1–R5 are applied. NO-GO as a route.** The lemmas are correct
(Lemma Q stronger than stated). Prop. K is correct and checked. The headline accounting must be corrected:
561/6623 rather than 227+0, plus the Braun attribution. None of the corrections reach the middle of the upper half,
so the barrier conclusion stands.

SURVIVES AS ROUTE TO PROOF: no — even with Lemma Q strengthened and W1-A05 Thm 2 added, every available cut removes only the top ≤ 8 upper-half sizes (561/6623 for p ≤ 1000), size bounds are blocked by m_4(p) ≥ 2p+3 (Prop. K, verified) and by Braun's records reaching the window top for 7 ≤ p ≤ 23, and the middle of the upper half still needs the missing "bounded loads ⇒ structure" step.
