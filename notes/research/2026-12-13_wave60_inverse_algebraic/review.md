# Adversarial review: W60-inverse-algebraic (memo.md)

Reviewer, 13 December 2026. One core, nice 19, under 5 CPU-minutes. The reviewer's code is independent of the memo's
scripts: its own GF(q) tables (including GF(27) from an irreducible cubic), its own rank routine and loads. It lives in
the scratchpad and is not stored in the repo. Literature and repo checks used `TRIED_LOG.md`, `BARRIERS_INDEX.md`,
`novelty_log.md` (the AGY entries), the W33-synthesis and W59 memos, and the W59-S1-torus j0 table.

## Independent re-computations

| claim | memo | reviewer | verdict |
|---|---|---|---|
| q = 27 set S2G = {yz² = x³} ∪ {yz² = −x³} ∪ {(0:1:0)}: \|S\|, loads, D_0, d_gen | 54, (1..4), 6, 9 | 54, loads 1..4, D_0 = 6, d_gen = 9 | reproduced |
| points of S2G on yz² = x³ | 28 | 28 | reproduced |
| skew lines to S2G at q = 27 | 0 | 0. Hand proof: x³ ∓ mx is additive, so both equations miss c only if m and −m are both nonzero squares, which is impossible because −1 is a non-square in F_27 | reproduced and proved |
| p59_C7_f1_r0 / p59_C7_f0.5_r0_fb: D_0 vs d_gen | 19 = 19 | 19 = 19 | reproduced |
| same sets: t, E/C(2t+2,2), E/C(t+2,2) | 153, 0.70, 2.79; 156, 0.69, 2.74 | 153, 0.705, 2.79; 156, 0.691, 2.74 | reproduced |
| p53_K6_mm_4 on x⁴y¹² + 4z¹⁶ = 0 | 209 (after removing 2 points on a line) | 210 of 211 (one of the 2 removed points, (0:1:0), is also on the curve) | consistent; state it as 210/211 |
| p53_K6_mm_4: D_0 | 17 | 17 | reproduced |

## Per-claim verdicts

**Theorem A.** The proof was re-derived and is CORRECT modulo the AGY/Entin skew-line count:
- the line, Ξ and Γ′ decomposition is sound;
- Π d_i ≤ 3^{D/3} holds for parts ≥ 2 with sum ≤ D;
- the final inequality is sound;
- reflexivity holds for p > D.

It is a **REPEAT**, and the memo cites the wrong main precedent. W33-synthesis already has two pieces:
- the Closure Lemma: S ⊆ Γ ∪ E, with Γ at most k curves of degree ≤ D, loads ≤ C and |E| < 3^{−k}p/2, implies S is not blocking for p > p₁. This is Theorem A with 3^{−k} in place of 3^{−D/3}.
- the statement "S\*(C) ⇒ NO, and S\*(C) is equivalent to NO_C at large p (vacuity): a reformulation, not a reduction". This is Corollary A′.

BARRIERS row "inverse step S\*" records the same. The memo cites only W30-stepanov Thm 7 and novelty_log.

**Corollary A′.** CORRECT. It is the W33-synthesis vacuity observation and W59b M1.

**Triage (i), (ii).** CORRECT and elementary. Part (ii) uses |T| ≥ p+1, which holds because T is blocking.

**Lemma B1 and Theorem B.** CORRECT; re-derived in full.
- (a) The union bound p²(e p^{−ε}/m)^m → 0 holds for m = ⌊2/ε⌋+1.
- (b) Serre's bound gives |Z(F)(F_p)| ≤ Dp+1. There are fewer than p^M forms, and the condition r = p^{1−ε} ≫ p^{2θ} is exactly 1−ε > 2θ.
- The choice of ε with ⌊2/ε⌋ ≤ 1+⌊2/(1−2θ)⌋ exists.

Defects:
- (1) There is an internal inconsistency. §4 says "k = 3 at θ = 0 (any bounded degree)" and then "for a bounded degree bound … k = 2". The lead summary says k = 2. Both values are correct for different statements: the formula k(0) = 3 is for degree ≤ p^0, and the direct argument with ε ∈ (2/3,1) and r → ∞ gives k = 2 for any bounded degree. Fix the sentence. Also note that k = 2 is optimal for this device, since r random points produce lines with 2 points once r → ∞.
- (2) "Every exact algebraic inverse statement below degree √p" overstates the result. Theorem B needs θ < 1/2 fixed, and k(θ) → ∞ as θ → 1/2. Degrees p^{1/2}/ω(p) and c√p are not covered (see Prop D).
- Novelty: the sparse random addition is not found in the repo as a device against inverse statements. W59 Prop M(ii) is its dual, as the memo says.

**Proposition C.** The proof is CORRECT. The size bound |∪Q_i| ≥ k(p+1)/2 needs k ≤ (p+5)/4, and that is checked. The derived thresholds are WRONG or overstated:
- (1) "At fixed cap C, tolerance δ ≥ 4C′/(C−C′) implies NO_{C′}" needs k = (C−C′)/2 to be an integer. In general the threshold is 2C′/⌊(C−C′)/2⌋. For example, C = 9 and C′ = 4 give 4, not 3.2.
- (2) δ is a fraction of |S|, so any δ ≥ 1 is vacuous. With C′ = 4 the threshold 16/(C−4) is ≥ 1 for every C ≤ 20, and with the floor the first non-vacuous cap is C = 22 (k = 9, δ = 8/9). **For 4 ≤ C ≤ 21 Prop C says nothing.** At those caps the "surviving zone" is all of δ < 1.
- (3) "As hard as an open NO *exactly when* δ ≥ 16/(C−4)" should read "at least when". The conic device gives a sufficient condition only; K-arcs with more points per unit of load would lower it.
- k ≥ 2 is not needed (k = 1 also works).

**Proposition D.** CORRECT: d_gen(n) ≤ ⌈√(2n)⌉ − 1 ≤ √(2n). The memo and lead summary misstate where vacuity starts. The statement is vacuous for degree bounds ≥ √(2C(p+1)), that is θ > 1/2 or θ = 1/2 with constant ≥ √(2C), not "θ ≥ 1/2". For a degree bound c√p with c < √(2C), the statement is non-vacuous: generic window sets of size about (C/2)p have d_gen ≈ √(Cp) > c√p, and the witnesses are generic. It is also not covered by Theorem B, because a sparse R has D_0(R) ≈ p^{(1−ε)/2} < c√p and need not raise D_0(T ∪ R) above c√p when T is very algebraic. **This is a second uncovered zone** (exact and robust, degree in [p^{1/2−o(1)}, √(2Cp))). Like zone G, it hangs on a Question-A-type statement: "linear-size K-arcs of size m > c²p/2 have D_0 > c√p".

**Proposition E.** CORRECT:
- the orbit of (x₀:y₀:1) under diag(a^s,a^t,1) lies on y^s z^{t−s} = c x^t with c = y₀^s/x₀^t;
- the action is free on the torus;
- (te)^{j0−1} ≤ t^{j0}e^{j0−1} ≤ p^{1/2} gives te ≤ p^{1/(2(j0−1))};
- the j0 table (4, 6, 8 for C = 4–7, 8–11, 12–14) matches W59-S1-torus.

Prop E is only an upper bound. "R\* reaches degree up to p^{1/6}, beyond AGY" also needs a lower bound. One is easy: y^s z^{t−s} − cx^t is absolutely irreducible when gcd(s,t) = 1, and an orbit has (p−1)/e > Dt points. So by Bezout a curve of degree D < t contains a whole orbit curve or misses all but ≤ Dt points of the orbit, and invariant sets with t → ∞ have D_δ → ∞. Add this sketch, or soften the wording.

**Proposition F.**
- Reduced form: CORRECT. The deficiency formula was re-derived, and t ≥ √2(p+1) follows from |S| ≤ (C−1−√2)(p+1)+1.
- Multiplicity counts: reproduced at p = 59. The label "data + heuristic" undersells part of it. E < C(2t+2,2) proves that a class-2t envelope with the multiplicities exists (more unknowns than equations), so the "vacuous by count" statement is solid for each set. Only "class t would carry information" and the "no Segre lemma for C ≥ 3" remark are heuristic.
- Rédei gcd identity: CORRECT and trivial; it is a reformulation.
- Dvir/Guth–Katz remark: CORRECT, elementary.

**Proposition G.** The implication is CORRECT (|S| < (C′+K)(p+1) and S \ Γ ⊇ A \ Γ). Its consequence is OVERCLAIMED. A negative answer to Question A at one (K, η) kills Q_{θ,δ}(C′+K) only for δ < η p/(2(C′+K)(p+1)) ≈ η/(2C). The zone δ ∈ [η/(2C), min(1, 16/(C−4))) is untouched. Since η ≤ K−1 (Ball), killing the whole zone would need near-maximal non-algebraic K-arcs. Replace "A negative answer for one K kills the last zone" with the quantified statement. "Necessary for Strategy 2" should read "necessary for Q_{θ,δ}(C) (δ < η/(2C)) not to imply an open NO_{C′}".

**Question A.** Status: open; not found in the repo or the literature read; plausible as a question.
- A remark for the memo: random or alteration constructions cannot answer it negatively. A set of ηp random points has Θ(p²) lines of load > K for every fixed K, so linear-size K-arcs are necessarily highly non-random. This is heuristic support for a positive answer, and it is the same difficulty as NO itself.
- Literature line: "Segre, Voloch: arcs of size > p − √p/4 + 7/4 lie on conics" conflates two results. The √q/4 bound is Segre's (q odd). For primes, Voloch (1990) gives a linear bound (reviewer's recollection: about 44p/45). Check and cite separately.

**§8, "exactly one zone".** WRONG. Theorems A–D leave at least:
- (i) zone G (robust, 0 < θ < 1/2, δ < min(1, 16/(C−4)));
- (ii) bounded degree with δ_AGY ≤ δ < min(1, 16/(C−4)). §5 itself says "nothing is known" there;
- (iii) degree in [p^{1/2−o(1)}, √(2Cp)), exact or robust (see Prop D).

(ii) is the θ = 0 end of (i). (iii) needs its own Question-A variant.

**q = 3^r, Prop H.**
- Data: reproduced.
- Failing step: correctly identified. The S1 half (AGY/Entin) fails at q = 27 because the cubics have degree = characteristic and are non-reflexive. So the argument fails at q = 27 where it must, and visibly. Theorem B and Props C, D, G are characteristic-free logic about statements and prove no NO, so their validity at q = 27 is not a problem.
- Overclaims:
  - (1) "Q_alg(4; 6, 0) holds at q = 27" and "the inverse statement holds at q = 27" (lead) were checked only on the stored sets. The two stored sets are the same 54-point configuration, as all statistics coincide. Q_alg quantifies over every (1..4)-set of PG(2,27), which is not known. §9 itself says "Whether Q_{θ,δ} holds for all (1..4)-sets at 3^r is not known", which contradicts §11's "the S2 half is algebraically *true* at q = 27" and the lead's "an algebraic S2 is true in characteristic 3".
  - (2) The ν = −1 two-graph is a (1..4)-set only for r odd, because −1 is a square in F_{3^r} for r even (q = 9 has max load 5 in the memo's own table). For all r, cite the W19 family with a suitable ν.
- REPEAT: the skew-line data are a repeat. W33-synthesis already reports 0 skew lines at q = 27 and 0.107–0.133 ≈ 1/9 at p = 29, 101, 233, 1009 for {y = x³} ∪ {y = νx³}, together with "every known bounded-cap family is a union of non-reflexive curves". Cite it.
- The tame falsity at 3^r is CORRECT mod AGY over F_{3^r}: conics are reflexive in odd characteristic, and c(PG(2,3^r)) = 4. It is weak in content.

**Census (§10).**
- Reproduced where checked.
- "Best conic below random control 18/18": both sides are RANSAC lower bounds, and degenerate conics confound them. The memo says this, so it is acceptable as weak data.
- Greedy K-arcs: |A|/p^{1−1/K} rises monotonically with p for every K (K = 2: 2.99 → 3.85). This is consistent with the known √(p log p) growth of greedy arcs, not "essentially constant". Sublinearity is unaffected.
- "Every greedy arc has D_0 = d_gen" is expected at these sizes and has little bearing on Question A.

**AGY check.** Against AGY Thms 1.2, 1.3, 1.4 and 3.1, as recorded in novelty_log:
- Only Theorem A (and the tame 3^r corollary) lies in AGY's class (bounded e, t, degree and number of curves), and the memo labels it a repeat. This is correct, but the repo precedent to cite is W33-synthesis (Closure Lemma), not only W30-stepanov.
- Theorem B, Props C, D, G and Question A concern inverse statements, unbounded numbers of curves or unbounded degree. AGY has nothing of this kind. "Not found in the repo / literature read" is acceptable.
- Prop E needs the lower-bound sketch above before "beyond AGY" can be quantitative.

**Equivalence with NO_C.**
- Q_alg (δ < δ_AGY) is provably equivalent to NO_C (A′).
- Q^ex_θ(C+k) implies NO_C (Theorem B); no equivalence is claimed, which is correct.
- Q_{θ,δ} and the c√p versions are not shown equivalent to NO_C, and are not shown to imply it.

**Estimates.** "Under 1%" for this route is reasonable. "About 15% for a publishable no-go note" is generous: Theorem B is a two-line probabilistic remark, Prop C is vacuous below cap 22, and Question A is unquantified. Suggest at most 5–10%.

## REQUIRED edits

1. Theorem A, A′, AGY check and TRIED_LOG draft: cite W33-synthesis (Closure Lemma; S\*(C) ⇔ NO_C at large p) as the main precedent, and label Theorem A "repeat of W33-synthesis Closure Lemma (with 3^{−D/3} in place of 3^{−k})".
2. §9, §11, §0 table row H and the lead summary: replace "Q_alg(4;6,0) holds at q = 27", "the inverse statement holds at q = 27" and "the S2 half is algebraically true at q = 27 / in characteristic 3" with "holds for the stored q = 27 set (one configuration); unknown for all (1..4)-sets of PG(2,27)". Remove the contradiction with §9's last bullet.
3. §9 / §11: cite W33-synthesis for the two-cubic skew data (0 at q = 27, ≈ 1/9 at primes) and for the non-reflexivity observation (repeat). Note that ν = −1 gives a (1..4)-set only for r odd.
4. Prop C:
   - replace 4C′/(C−C′) with 2C′/⌊(C−C′)/2⌋;
   - state that the conclusion is vacuous (δ ≥ 1) for C ≤ 21 when C′ = 4;
   - change "exactly when" to "at least when";
   - propagate these changes to §0 row C, §5, §8, §11, §12, the TRIED_LOG draft and the zone definition "δ < 16/(C−4)", which becomes "δ < min(1, 2C′/⌊(C−C′)/2⌋)".
5. Prop D and lead: replace "θ ≥ 1/2 vacuous" with "vacuous for degree bounds ≥ √(2C(p+1)) (θ > 1/2, or θ = 1/2 with constant ≥ √(2C))". Add the uncovered zone of degrees in [p^{1/2−o(1)}, c√p], c < √(2C), with its Question-A variant.
6. §8: replace "exactly one zone" with the three pieces (i)–(iii) above, and update §0, §12 and the summary.
7. Prop G and Question A: quantify the kill as "for δ < η/(2(C′+K)) (up to (p+1)/p)", drop "kills the last zone", and qualify "necessary".
8. Theorem B / §4: fix the k = 3 vs k = 2 statement for bounded degree, and replace "below degree √p" with "at degree p^θ, θ < 1/2 fixed".
9. Prop E: add the Bezout/irreducibility lower-bound sketch, or soften "R\* reaches degree up to p^{1/6}" to "the R\* class is contained in degree ≤ 3 + 2Cp^{1/6}".
10. Minor:
    - Prop F: relabel the class-2t count as solid per set;
    - greedy arcs: "slowly increasing, consistent with a log factor", not "constant";
    - p53_K6_mm_4: 210/211 on the degree-16 curve;
    - split the Segre / Voloch attribution;
    - lower the 15% publishability estimate.

SURVIVES AS ROUTE TO PROOF: no — every algebraic inverse statement examined is a reformulation of NO_C (Theorem A ≡ the W33-synthesis S\* vacuity), implies NO for a smaller cap (Theorem B), or is vacuous. The zones that remain (robust degree p^θ, bounded degree with intermediate tolerance, and degree ≈ c√p) hang on Question-A-type statements about linear-size K-arcs, for which there is no mechanism, and on an S1 half with no tool beyond AGY and the torus class.
