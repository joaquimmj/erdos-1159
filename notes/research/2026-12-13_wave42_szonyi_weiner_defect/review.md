# Adversarial review: W42-szonyi-weiner-defect

Reviewer run: 2026-12-13, one core, nice 19, about 12 CPU-minutes. The reviewer's own code is independent: a polynomial-basis GF(p^h), its own PG(2,q), annealer, S_A builder, F_3 rank routine and brute-force pencil-combination search. It lives in the session scratchpad and was not added to the repo. No repo file other than this review was touched, and nothing was committed.

## Verdict summary

| Claim | Label in memo | Verdict |
|---|---|---|
| Prop 1: e_X = 4(q+1) − s − q[X∈S] − 3n1(X); load functions reduce to n1, n3 mod p; exact k mod p only for p = 3 | solid | **CONFIRMED.** Re-derived; checked numerically on q7_cap4, q11_cap4 and all q = 9 and q = 27 sets |
| Prop 2: t-fold (Ball/Blokhuis) form is vacuous in the k = 0 branch for (u − 5/2)² ≤ p − 11/4 | solid | **CONFIRMED** (algebra re-derived). Partial repeat, see R5 |
| δ_min data vs the SW Thm 1.1 threshold | data | **CONFIRMED** on q7_cap4 (26), q11_cap4 (49 after removing functions affine on the occurring loads) and q13_cap5 (100). Thresholds 10.6, 19.9 and 25.2 agree |
| F_3 ranks of PG(2,p), p ≤ 19 | solid | **CONFIRMED**: 30/31, 57/57, 132/133, 183/183, 306/307, 381/381 |
| Lemma 3.1: v = (1 − x_L) mod 3 lies in the dual line code, with weight F | solid | **CONFIRMED**, including an explicit rank test at q = 9 (rank A = 37, v in the span for S_A(9) and for the s = 20 set) |
| SW Thm 4.3 as quoted | citation | **CONFIRMED** against the arXiv:1901.09649v1 full text: 27 < q, h > 2, w < (⌊√q⌋+1)(q+1−⌊√q⌋) gives exactly ⌈w/(q+1)⌉ lines. For p = 3 this means h ≥ 4 |
| Support sizes of combinations of ≤ 3 lines | solid | **CONFIRMED** |
| Theorem C3 (a): 0 ≤ u ≤ 5 for h ≥ 4 | solid mod SW | **CONFIRMED** (F(u) table re-derived). There is a slip in the side computation, see R2 |
| Theorem C3 (b), (c), (d) and the type table | solid mod SW | **CONFIRMED** row by row, including the pencil counts. The sentence "each fixes u" contradicts the table's own collinear-BBB row, see R1 |
| Window counts: 38 of 44 sizes at q = 81, 3566 of 3572 at q = 3^12 | solid | **CONFIRMED** (odd values of 2u − 5 with \|2u − 5\| ≤ √(24q+9)) |
| Char-3 data: S_A(9), S_A(27), S_A(27, Q=9) are AAB; annealed q = 9 types | data | **REPRODUCED independently.** S_A(9) and S_A(27) (Q = 3 and Q = 9) are AAB with side loads {1,1,2}, e = 4 and d = 3 off the sides, and every k = 0 point on a side. Own annealing (6 seeds per size, s = 15..26) found s = 18 AAB, s = 19 AAA, s = 22 BBB, s = 23 ABB and s = 20 with d ∈ {1,4} (dual unital). Nothing found for 15–17, 21 or 24–26. S_A(81) was not rebuilt |
| Count of "172 k = 0 points" and the annealed-set counts | data | **NOT REPRODUCIBLE / inconsistent**, see R3 |
| "s = 20 set: v is not a combination of pencils" | data | **FALSE as worded**, see R4 |
| Prop 4: separation in planes of order ≢ 0 mod 3 | solid | **CONFIRMED** (A⁻¹ = q⁻¹(Aᵀ − (q+1)⁻¹J) checked; both bounds re-derived). Mechanism is W28-p1 Prop 1, see R5 |
| Novelty of Theorem C3 | hedged | Acceptable as hedged. Not in the repo: W28-p1 explicitly excludes 3 \| q, and W37-recombine A4 works in point coordinates. A brief web search found nothing |
| ROUTE TO PROOF: no | — | **AGREED** |

## Attempts to refute (all failed)

- **Pencil-count step in (c).** If x − ε = 1, then s ≤ q + 8 < 2q. If x − ε = 3, then s ≥ 3(q − 1) > 2q + 5. So x − ε = 2 is forced. I recomputed all eight rows. For example, ABB gives x12 = x13 = 4, x23 = 3 and s = 2q + 5; BBB gives sides 3 and s = 2q + 4. All rows are consistent with (a).
- **Can a codeword of weight 3q+1, 3q or 3q−2 arise from c ≠ 3 lines?** No. Thm 4.3 says *exactly* ⌈w/(q+1)⌉ = 3 lines.
- **A (1..4)-set at q = 9 off the predicted list.** None was found. The s = 20 dual-unital set is outside SW's range (q = 9 ≤ 27), as the memo says. My brute force over every point with d ≥ q − 1 found no candidate centre (max d = 4), so it is not a combination of ≤ 3 pencils.
- **Is Thm 4.3 misquoted, or does it exclude p = 3?** No. The only conditions are 27 < q, h > 2 and the weight bound.

## REQUIRED edits

- **R1 (type table / §0 item 3 / TRIED_LOG draft).** "There are exactly 8 configuration types, and each fixes u" is false by the memo's own table: collinear BBB allows u ∈ {1, 4} (u = x_m). Write "8 types; each fixes u except collinear BBB, where u = x_m ∈ {1, 4}" or split that row into two. Apply the same fix to the lead summary wording.
- **R2 (proof of (a), memo line ~169).**
  - The discriminant for F = q + 1 is 16q + 1, not 16q + 17. It is not "impossible mod 3": 16·3^h + 1 is a square only for h = 1 (q = 3).
  - Also make the exceptional list precise. F = 2q + 1 happens only at q = 3. F = 2q happens only at q ∈ {9, 27} (s = 16, 25 and 49, 64). F = 0 happens only at q ∈ {3, 9}.
  - The conclusion for h ≥ 4 is unaffected.
- **R3 (counts).**
  - §0 item 4 says "all 11 annealed (1..4)-sets ... with |S| ∈ {18,19,22,23}". The data has 10 (3 + 2 + 2 + 3).
  - The TRIED_LOG draft says "13 annealed PG(2,9) sets". The data has 12, including the two s = 20 sets.
  - "All 172 k = 0 points" cannot be reproduced from data/char3_codeword.json. Per set the counts are: S_A(9) 16, annealed s = 18 3×16, s = 23 3×15, S_A(27) 52, S_A(27, Q=9) 52, S_A(81, Q=3) 160, S_A(81, Q=27) 160 (total 674; q = 9 only: 109). Replace 172 with the per-set counts.
  - Also state that the s = 19 and s = 22 sets have no k = 0 points.
  - State that every k = 0 point lying on a side is automatic from (d): off the sides e ≥ 3 > r.
- **R4 (§3 data, line ~197).** "v is **not** a combination of pencils" contradicts Lemma 3.1. v is always in the ternary span; I confirmed this by rank at q = 9 for the s = 20 set. Write "v is not a combination of ≤ 3 pencils (indeed of any few pencils: max d_X = 4 < q − 1)".
  - Also note that defect.pencil_combination only searches high-d candidates. A None from it is evidence for "no few-pencil combination", not for "no combination".
- **R5 (prior work / repeat status).**
  - Prime side: the vacuity of SW/Blokhuis on cap-4 objects is already W1-A05 Prop V and W28-p1 Prop 2 (f ≈ 2× the 3(p+1)/2 threshold). The Ball t-fold on dual objects is W28-p6 / W39-mixed-order. Cite them, and label the prime-side Prop 2 and δ data as a refinement or partial repeat (new only in using the defect weighting and the k = 0 branch).
  - Prop 4: its mechanism (A invertible mod 3 iff 3 ∤ q(q+1); the 𝟙ᵀA obstruction when 3 | q+1) is W28-p1 Prop 1 / W1-A05 Lemma 0. Cite it, and claim only the Hamming-distance corollary as new.
- **R6 (Prop 2 wording).** Ball's t-fold theorem and Blokhuis's theorem are stated for point sets. Say "even granting a multiset version, the size hypothesis fails". The vacuity conclusion does not depend on it.
- **R7 (evidence strength).**
  - The annealed q = 9 sets of a given size all have identical line-type vectors and are very likely projectively equivalent. Say "one example per type (up to apparent equivalence)", not "10 independent confirmations".
  - S_A(27, Q=9) has the same t-vector as S_A(27). Note whether it is equivalent.
- **R8 (hygiene).**
  - data/sat_sizes.txt and data/sat_sizes.out are byte-identical; drop one or say why both exist.
  - Status line: change "not yet reviewed" to reviewed, and point to this review.md.

## Optional

- Theorem C3 gives, for h ≥ 4, a clean classification target: which of the 8(+1) types exist. Only AAB (S_A) is known for q ≥ 27. This is worth keeping as the untried variant it already is. It is a YES-side or characteristic-3 question and does not help NO at primes.

## GO / NO-GO

- **GO** to log the memo, after R1–R8, as a barrier plus a characteristic-3 structure theorem (solid mod SW Thm 4.3, with the citation verified).
- **NO-GO** as a route to proof. The structure is forced only where 3 is the characteristic, and S_A realises it there. At primes neither the t-fold nor the k mod p hypothesis holds: δ_min = 0.37–0.67·N against 0.12–0.19·N (reproduced). The prime statement that would be needed, "tangent counts nearly constant mod p", is W37-recombine A4 / the standing "bounded loads ⇒ structure" gap.

SURVIVES AS ROUTE TO PROOF: no — the Szőnyi–Weiner step has its hypothesis only in characteristic 3, where Theorem C3 (verified, mod SW Thm 4.3) forces a three-pencil structure that S_A(3^r) realises; at primes both the t-fold and the k mod p forms are vacuous (independently reproduced), and the needed prime input is the known "bounded loads ⇒ structure" gap.
