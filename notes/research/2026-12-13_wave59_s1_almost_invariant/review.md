# Review of W59-S1-robust (almost-invariant sets, stability form)

Reviewer, 13 December 2026. Compute: about 6 minutes on one core at nice 19. The independent scripts live in the
session scratchpad and are not committed; they are described below.
Sources re-read:
- AGY: arXiv:2510.15332 v2 HTML, downloaded again today. Read: Thm 1.2, Thm 1.3, §3 (Thm 3.1, Thm 3.2 Entin, eqs. (3.1)–(3.2)) and Remark 3.3.
- W59-S1-torus memo and review (Theorem B).
- W59-S2-conjecture memo (Lemma R, Lemma R2, Prop U).
- W59-S2-bridge memo.
- W49-proportion-AGY (Thm 1).
- BARRIERS_INDEX row 130 (W46 union barrier).
- TRIED_LOG.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| L1 | d_1, \|S\|(1−E_H) and the L² mass off invariant functions agree up to a factor 4 | **CONFIRMED** | Re-derived: Σ_{P∈S}(1−f) = Σ_{P∉S} f = \|S\|(1−E). Independent test computes d_1 exactly (Σ over orbits of min(a_O, \|O\|−a_O)): p = 7, 11, 13; (s,t) ∈ {(1,2),(1,3),(2,3)}; three indices each; 30 random or near-invariant sets per case. 0 violations of \|S\|(1−E) ≤ d_1 ≤ 4\|S\|(1−E). Standard. |
| L2 | approximate stabiliser of density θ ⇒ d_1(S,H') ≤ (4/θ)δ\|S\|, [H:H'] ≤ 1/θ | **CONFIRMED** | Kneser step re-derived: \|BA\| ≥ \|BK\| + \|AK\| − \|K\| ≥ \|B\| + \|A\|/2 when A ⊄ K. k = ⌈2/θ⌉ − 1 suffices. Standard. |
| S1 | one-sided stability, no cap: \|S \ S''\| ≥ (Z_r(K) − o(1))(p−1) | **CONFIRMED, conditional on Theorem B** | Bonferroni direction (odd J gives a lower bound on P(L = 0)) is correct. The counts p−2 / p−1 / 0 of generic lines through torus, side and vertex points are correct. The 3C side correction is correct. **Label must be "solid given W59-S1-torus Theorem B", and Theorem B is itself "solid given W28 K\*3 (Goursat step at sketch level)" per the S1-torus review.** Part (i) is the Bonferroni scheme of W28 §4 Prop. S / S1-torus Thm D, applied without a cap (the memo's Remark 3 says so). Part (ii) is one line of counting. Z_r(K) recomputed independently: Z_7(2) = 0.1302, Z_9(3) = 0.0371, Z_13(4) = 0.0159; least r with Z ≥ e^{−K}/2 is 7, 9, 13, 17, 19 for K = 2..6. Matches. |
| S2 | two-sided Hamming stability for (1..C)-sets, δ0 = 0.0218, 0.0162, 0.0094, 0.0017 | **CONFIRMED as mathematics (conditional on Theorem B); NOVELTY WITHDRAWN (repeat in substance)** | See (a)–(c) below. ρ(C) recomputed with independent code (family = all ±Π_{r∈R}(x−r), R ⊂ {1..C}, \|R\| ≤ 4, nonnegative on {1..C}; family sizes 12/18/25/33 match). Result: ρ² = 0.02185, 0.01617, 0.00939, 0.00170, minimisers μ = 2.31, 2.81, 2.94, 3.04. Matches. |
| T | transfer to any group with a moment theorem; Singer conditional | **CONFIRMED (conditional)** | Nothing in L1, L2, S1 or S2 uses more than abelian H and (MH_r). The Singer case stays conditional on W28 Conjecture J. That matches W59-S2-conjecture V6. |
| R1 | fractional invariance vacuous | **CONFIRMED** (trivial) | Repeat of W35 "fractional model is YES"; the memo says so. |
| R2 | density increment automatic by factor e/C | **CONFIRMED** (trivial) | — |
| R3 | correlation barrier: S_1 ∪ (one H-orbit) is a (1..c+t)-set with E_H ≥ (1−o(1))/(e(c+t)) | **CONFIRMED; NOVELTY WITHDRAWN (repeat in substance)** | Orbit–line bound ≤ t checked by brute force: p = 11..19, five groups, max = t or less. The E_H bound is re-derived. But this is the union barrier: W46 (BARRIERS row 130: "union with a conic or cubic costs only +2/+3 in C"), W49-proportion-AGY Thm 1 (union–averaging), and W59-S2-conjecture Prop U ("density increments are free", which kills increment/correlation conjectures). The only new piece is the E_H form with the constant 1/(e(c+t)). Also: "contains the full problem" needs the theorem for every C (it gives NO_{C−t}). In the S2 range t ≥ 8, so the barrier only reaches cap C − 8 for each fixed C. |
| §7 | q = 27 failure located in Theorem B (prime p > t, t ≥ r / t ≥ 8) | **CONFIRMED, with a correction** | See "q = 27" below. |
| §8.2 | invariant torus sets at primes are ≥ 0.13–0.15q from every (1..4)-set (exact at p = 31, 61) | **DATA, MISSTATED** | X ranges over unions of torus orbits and vertices only. In `out/run_grid_with_sides.log`, with side orbits allowed, the optimum drops at p = 31 (H_{1,3}, C = 4) from V = 135 to V = 27, i.e. V/(q+1) < 1 point. Side orbits cover the zero-load lines at the cost of a few overloaded side lines; the memo's Files list says "a side line wins". So the table bounds the distance to torus+vertex invariant sets, **not** d_1(S,H) as defined in the memo (side points allowed). Through the memo's own side correction, d_1 ≥ V/(q+1) − 3C, which is vacuous at p = 31, 61 for C = 4 (0.151·61 ≈ 9.2 < 12). |
| §8.2 pt | p = 31, H_{1,3}, C = 5: \|S Δ X\| ≥ 12 for every (1..5)-set | **DATA (uncertified)** | Applies to one optimal X only. That is stated correctly in the memo but not in the summary handed off. |
| §8.3 | stored witnesses: d_1/p ≥ 1.27 at full order (4 exceptions), ≥ 1.71 for \|H\| ≥ √p | **DATA, CONFIRMED from `out/witness_energy_summary.txt`; summary wording wrong** | For \|H\| ≥ √p there are **22** exceptions with E_H ≥ 0.5, not 4. The memo body is correct. The hand-off summary and the TRIED_LOG draft ("except one p = 53 set") are not. In addition, at p ≤ 103 the S2/S1 range (t^8 e^7 ≤ p^{1/2−ε}) is **empty**, so these data say nothing about the conjecture in the range where it is stated. |
| AGY | Thm 1.2, 1.3, 3.1 statements; eq. (3.2) gives a positive fraction, a product over components | **CONFIRMED** | Verbatim check of v2: (3.1) is Entin's count Π(1/d_i)·q²(1+O(q^{−1/2})); (3.2) is the final bound ≥ q²/d̃^m − (q+1)d̃²/4. §3 opens with "Throughout the section, we assume that q is odd", so the memo's "(q odd)" for Thm 3.1 is right. This corrects the nit in the S1-torus review: the Thm 3.1 statement has no parity hypothesis, but the section-wide assumption does. Text search of v2: 0 hits each for torus, Singer, subgroup, cyclic, stabil, invariant, almost. "Bounded e, t = already treated" is confirmed: S'' lies in ≤ Ke curves y^s = c x^t, and lines skew to the full union are skew to S''. |
| Route | ROUTE TO PROOF: no | **CONFIRMED, and stronger** | The bridge conjecture is **equivalent** to NO_C (for each C, p large). Conjecture + S2 ⇒ NO_C. Conversely, if NO_C holds, the conjecture is vacuously true. So the "single conjecture" is a restatement of the problem in a fixed form, not a reduction. This is the same vacuity as W59-S2-bridge Prop R (RB(C) ⟺ X_C). |

**(a) S2 duplicates W59-S2-conjecture Lemma R + Lemma R2.**
- That memo was written the same day, and neither memo cites the other.
- Lemma R (majority rounding, any group, any plane) turns average defect η = 1 − E_H(S) into an H-invariant A with loads ≤ C, at most C(C+1)ηN missed lines, and |S Δ A| ≤ 2(C+1)η|S|.
- Lemma R2 says no such A exists for t ≥ j0(C), t^{j0}e^{j0−1} ≤ p^{1/2−ε}.
- Together they give "a (1..C)-set has 1 − E_H ≥ η*(C)". By L1 this is the same as S2's d_1 ≥ δ0 p, and it holds in a **wider** width range (t ≥ j0 = 4, against S2's t ≥ 2j0 = 8). The S2-conjecture constant is η ≈ ξ*/(C(C+1)) ≈ 0.019 at C = 4 (compactness, LP illustration). S2 gives 1 − E_H ≥ δ0/(4C) ≈ 0.0014.
- What S2 adds:
  - a direct proof (Cauchy–Schwarz on bad lines, no rounding, no compactness);
  - a constant δ0(C) that is explicit, though computed in floating point;
  - the Hölder variant for t ≥ j0 + 1, with δ0 ≈ 10^{−15}.
- Novelty wording must become "a direct, explicit-constant variant of W59-S2-conjecture Lemma R + R2 (and of the S1-torus §8 robustness remark)".

**(b) A-priori size bound missing in the S2 proof.**
- Theorem B needs |S'_0| ≤ K(p−1), but the proof only assumes β small. β small does not bound |Δ|, and so does not bound |S'_0|.
- Fix: assume |Δ| < δ0(p−1) at the outset (otherwise there is nothing to prove). Then |S'_0| ≤ |S| + |Δ| ≤ (C+1)(p−1), and Theorem B applies with K = C+1.
- Alternative: Lemma R2 step 1 shows non-vertex side orbits have > C points, so the side handling is cleaner.

**(c) "Equivalently (L1, L2)" after S2 should read "Consequently".** These are one-way implications.

## Does it fail at q = 27 where it must?

**Yes.**
- S1 and S2 use the field only through Theorem B, which is stated for primes p > t with t^j e^{j−1} = o(√p). L1, L2, the Bonferroni step, the counting and Cauchy–Schwarz are field-free.
- At q = 27 every hypothesis fails: q is not prime; t = 3 = char for the two-graph class; and t^j/√q ≫ 1 for t = 5, 8.

Independent check (own GF(27) arithmetic, x³ + 2x + 1, full 757 × 757 incidence):
- For H_{1,3} the set {y = x³} ∪ {y = −x³} ∪ {(1:0:0), (0:1:0)} has loads {1: 470, 2: 27, 3: 52, 4: 208}: a (1..4)-set, exactly H_{1,3}-invariant (d_1 = 0).
- 338 of the (c1, c2, vertex-set) choices give (1..4)-sets for t = 3.
- For t = 5 and t = 8, exactly the pairs c2 = −c1 (26 choices each) give (1..4)-sets. They do so already with **two** vertices (54 points), not only with all three (55 points as in the memo).
- t = 4 and t = 7 give none.
- At q = 9, 32 two-curve H_{1,3} choices give (1..4)-sets; t = 2, 5, 7 give none.
- Persistence at q = 243 was not re-run. The S1-torus review already found 9680 empty generic lines for the H_{1,5} and H_{2,5} sets, which is consistent with the memo's V = 240.
- The memo should say why H_{1,5} and H_{1,8} appear at n = 26: Frobenius-twisted exponent classes, as explained in the S1-torus review.

## REQUIRED edits

1. **Labels (§0, §3, §4, §10, TRIED_LOG):**
   - S1 and S2: "solid, given W59-S1-torus Theorem B (itself solid given W28 K\*3, Goursat step reviewed at sketch level)".
   - Δ0 / Z_r values: "solid (numerical constant)". Already so.
2. **Attribution and novelty of S2 (§0, §4, §10, TRIED_LOG):**
   - Cite W59-S2-conjecture Lemma R + Lemma R2 as the same statement in energy form, valid in the wider range t ≥ j0(C).
   - Describe S2 as a direct, explicit-constant variant.
   - Remove "not found in the repo" for S2.
3. **Attribution and novelty of R3 (§0, §6, §10, TRIED_LOG):**
   - Cite the union barrier: BARRIERS row 130 / W46, W49-proportion-AGY Thm 1, W59-S2-conjecture Prop U.
   - Label R3 "repeat in substance; new only in the E_H constant 1/(e(c+t))".
   - Add that the "full problem" conclusion needs the correlation theorem for every C (it yields NO_{C−t}).
4. **S2 proof:** add the a-priori reduction |Δ| < δ0(p−1) ⇒ |S'_0| ≤ (C+1)(p−1) before invoking Theorem B. Replace "Equivalently" by "Consequently".
5. **§8.2 and the summary:**
   - State that X excludes side orbits.
   - Report the with-sides optima (p = 31: V = 27, i.e. < 1 point) and explain why (side orbits).
   - Say that the table bounds the distance to torus+vertex invariant sets only. For d_1 as defined, the bound is V/(q+1) − 3C, vacuous at p ≤ 61 for C = 4.
   - Replace "invariant sets are ≥ 0.13q from any (1..4)-set" by this restricted statement.
6. **§8.3, the summary and TRIED_LOG:**
   - The exceptions are 4 at full order and 22 for |H| ≥ √p.
   - The TRIED_LOG draft must list p = 7, 11, 19 as well as p = 53.
   - Add: at p ≤ 103 the S1/S2 range is empty, so the witness data neither support nor refute the conjecture in its stated range.
7. **§9 honest assessment:**
   - Add that the bridge conjecture is equivalent to NO_C (vacuous if NO_C holds; NO_C via S2 otherwise), the same vacuity as W59-S2-bridge Prop R.
   - So "S1/S2 reduce the chain to one conjecture" is a reformulation, not progress toward NO.
8. **§7:**
   - The t = 5, 8 cap-4 sets at q = 27 exist already with two vertices (54 points).
   - Point to the S1-torus review for the Frobenius-twist explanation ({0,1,5}, {0,1,8} classes at n = 26) instead of "projective equivalence not tested".
9. **AGY wording:** keep "(q odd)" for Thm 3.1, citing the §3 assumption. Keep the AGY citation (arXiv:2510.15332, DCC 94 (2026) 217) in every write-up.

SURVIVES AS ROUTE TO PROOF: no — S1/S2 are correct conditional stability theorems (S2 a repeat in substance of W59-S2-conjecture Lemma R+R2, R3 of the W46/W49/Prop U union barrier), but the bridge conjecture they isolate is equivalent to NO_C itself, and the small-p data cannot test it (the S1/S2 range is empty at p ≤ 103).
