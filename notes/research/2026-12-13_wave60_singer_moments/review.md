# Adversarial review: W60-singer-J (memo.md, scripts/, out/)

Reviewer compute: about 6 CPU-minutes, 1 core, nice 19. I wrote my own scripts: polynomial-basis F_{p^n} with a
different irreducible polynomial, the trace-zero line found by linear algebra, classes read off from x^{(Q−1)/m}
against a table of a freshly chosen generator of μ_m, a min-violation LP, and an exact Parseval check. They are kept
in the reviewer scratchpad and are not added to the repo. Nothing outside this file was edited, and nothing was
committed. AGY was checked against novelty_log.md (re-read 2026-12-13), not re-fetched.

## 1. Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Prop 2.1: d ≥ q^{1+ε} lies in the size regime, so T0 applies | **CONFIRMED (elementary); not new in substance** | N/(q+1) < q+1, so d > C(q+1) > CN/(q+1) once q^ε > C(1+1/q). deepen2 Cor. SM2 already says "SM … excludes nothing more" in this range, and W29 §3.1 says the same at j = 3. |
| 2 | Lemma 3.1: L* ≥ C+1 excludes all invariant (1..C)-sets and gives η_H ≥ 1/(C(C+1)) | **CONFIRMED; known in substance** | Re-derived: the line gℓ has load Σ_{t∈T} L(t − κ(g)). This is T0 with "orbit size" replaced by L*. Worth adding: every orbit of H has line-maximum exactly L*, because orbit c meets the line gℓ in L(c − κ(g)) points. So "(A_C) ⇔ no orbit is a C-arc ⇔ Z_{C+1} > 0" is exact. |
| 3 | Prop 3.2(1): truncated Poisson matches factorial moments ≤ C for λ ≤ 1 | **CONFIRMED; known (BARRIERS_INDEX, wave-26 row, "factorial-moment LP to order C … truncated Poisson is feasible")** | The inversion formula is right. Small fix: at λ = 1, p_{C−1} = 0, so the law is non-negative but not positive. The citation "row 37" is a file line number, not a row number. |
| 4 | LP table j₁(C, λ) | **REPRODUCED** | An independent min-relative-violation LP gives the same entries: (4, 1.5) → 4; (7, 3) → 5 with a margin of only 1.79%, hence 6 at 2% slack; (10, 4) → 7 with margin 1.99%; (10, 3) → 8; (7, 1) → 8. **The slack-0 value is the right one for "(1+o(1))"**: the feasible sets are compact and monotone in δ, so infeasibility at δ = 0 persists for small δ > 0. Floating point, not a certificate, as labelled. |
| 5 | §1 definition of J and J^{(0)} = "J at the single pattern h = 0" | **IMPRECISE (REQUIRED edit 1)** | §1 defines C_i(h) = Σ_c Π L(c+h_l) "for distinct h_l". That is **J^dist**. At h = 0 the same formula gives Σ L^i, not Z_i = Σ (L)_i. J^{(0)} is J^**full** (deepen2 §4: distinct points, repeated classes allowed) at h = 0. Consequences: (a) the stress test measures J^dist_3, J^dist_4 and the diagonal Z_j, not J^full. Mixed repeated-class patterns such as Σ_c (L(c))₂ L(c+h) are untested (deepen2 Prop. E: −1 ∉ ⟨p⟩ makes A(h) ≠ A(−h)). (b) **At the q = 81 Baer subgroup, J^dist_3 holds**: my full scan gives max\|dev\|/main = 0.0029, the same as out/controls.txt. Only J^full / J^{(0)} fail there (Z_3/main = 7.22). "J is false" in the lead summary and §4.5/§7 must say "J^full (diagonal) is false; J^dist_3 holds". |
| 6 | §4.1 needed saving q^{j/2−1}; square-root cancellation leaves room q^{1/2} | **CONFIRMED** | |
| 7 | §4.2 Deligne dimension count | **CONFIRMED as a statement about one proof template, not a no-go theorem** | Within the template "(1/M)Σ_χ χ̄(z)S(χ), triangle inequality over χ" the conclusion n = 1, B = o(q^{1/2}), M = O(1) holds. The conclusion is the same with the sharper q^{n/2} middle-cohomology bound. It says nothing about cancellation *over χ*, which is exactly the open problem. "solid as stated" should read "solid for that template". |
| 8 | §4.3 Katz/FFK | **SKETCH, acceptable; one factual slip** | "At d ≤ q^{1/2−ε}, J^{(0)} has no content because Z_j → 0". For m ≈ q^{3/2}, Z_j ≈ q^{(3−j)/2}, so Z_j → 0 only for j ≥ 4. Z_3 = O(1), and Z_2 → ∞ (Z_2 is exact anyway). |
| 9 | §4.4 height identity h(g/√p) = (1/4) log p | **CONFIRMED (re-derived)** | g ∈ O_K because the trace-zero line is Frobenius-stable. gḡ = p, and each |σ_a g|² = p (also for non-unit a). p splits completely in K = Q(ζ_m)^{⟨p⟩}. −1 ∉ ⟨p⟩ (Lemma P), so 𝔭̄ ≠ 𝔭 and v_𝔭(g) ∈ {0,1} on exactly half the primes. Archimedean terms vanish, so h(g²/p) = (1/2) log p. This is a routine Stickelberger-type fact. "Not found in the repo" is acceptable, but it should be called routine. Two corrections: (a) "one Galois orbit" is true only for u ∈ (Z/m)^*. For composite m, {g_u} splits into one orbit per divisor gcd(u, m). (b) −1 ∉ ⟨p⟩ also holds for q = p^r with r odd: the order of p mod m divides 3r, which is odd. So this structure does not separate primes from q = 27-type fields. Relevance to the proof: nil (Bilu was never a candidate), and the memo says so. |
| 10 | §4.5 Kestenband: (A_2) fails at square q | **CONFIRMED independently and strengthened** | My code gives L* = 2 at (q, m) = (9, 13) and (81, 91). So (A_C) fails for **every** C ≥ 2 there, not only C = 2. Baer: L* = 4 at q = 9 and L* = 10 at q = 81, as stated. |
| 11 | §4.5 "(A_C) would follow from Theorem B + an arc inverse theorem"; listed as an untried variant | **GAP + NOT A WEAKER INPUT (REQUIRED edit 2)** | (a) Theorem B is exact ("O ⊂ X ⇒ d ≤ e²"), but the inverse theorem allows o(p) exceptions. A robust form is needed. It is easy, but it must be stated. Sketch: let Y be a component of degree ≤ e with ≥ d/(2e) orbit points. Distinct translates hY meet in ≤ e² points, so at most 4e translates exist once d > 8e⁴. Hence Stab_H(Y) has order ≥ d/(4e), and Theorem B for that subgroup gives d/(4e) ≤ e², a contradiction. (b) **More important:** a (1..C)-set is itself a (k; C)-arc with k ≥ p+1. So the arc inverse theorem puts every (1..C)-set within o(p) points of a bounded-degree curve, and the W33-synthesis Closure Lemma (AGY Thm 3.2 / Entin, reviewed "solid mod Entin") then gives NO_C directly. So the inverse theorem **implies NO_C** (it is S*⁺, which W33-synthesis review found equivalent in strength to NO_C at large p). It is not a sub-route to (A_C). It is also a **repeat**: W30-dichotomy untried variant, W33-synthesis S*⁺, W33-nie-adapt untried variant. The memo must say so in §4.5, §9 and the TRIED_LOG "Untried variants". |
| 12 | Prop 5.1 (all-order mean square) | **CONFIRMED independently; novelty wording wrong (REQUIRED edit 3)** | Exact integer equality, from my own profiles, at (q, m) = (13, 61) i = 3, 4; (11, 19) i = 3, 4; (9, 13) and (9, 7) i = 3, 4, 5. The prime-power cases also hold, as they should, since only |g_u|² = q is used. Novelty: W29 memo §4.1 already states "the same Parseval computation gives RMS dev ≍ √p for every fixed j (sketch, not checked)". Change "general i is not found in the repo" to "W29 sketched general j; exact formula and checks here". It is a one-line Parseval computation in any case. |
| 13 | Cor 5.2 "Hence J_i holds at error εq for all but O(…) patterns" | **CORRECT IN CONCLUSION, sloppy derivation** | dev_i is defined as the s = 0 part only. For i = 3 the s = 1 part is the constant −(q+1)q/m² on generic patterns, so this is harmless. For i ≥ 4, generic patterns also carry s ≥ 1 terms of size ≍ λ·dev_{i−1}. The memo itself says this for J_4 in §6. The Chebyshev count holds with the full mean square Σ_{s≤i−2} C(i,s) q^i λ^s ≍ q^i(1+λ)^i: about q^{i−2}(1+λ)^i/ε² bad patterns. Fix the wording. |
| 14 | Stress test (226 pairs) | **REPRODUCED at 3 pairs; reading heuristic, as labelled** | Independent code: (2207, 3607): L* = 5, Z_{3,4,5}/main = 0.959/1.140/1.166, **full** J_3 scan max\|dev\|/main = 0.2048, equal to the sampled value. (7639, 5817): L* = 7, 0.936/0.878/0.825, full J_3 0.0726, equal to the sampled value. (23431, 39553): L* = 7, Z_3/main = 1.182, Z_4/main = 1.818, Z_5/main = 3.868. Frobenius symmetry holds. My L* histogram from out/stress_main.txt matches (5:13, 6:40, 7:34, 8:15, …, 18:1; 84 primes, 226 pairs). Caveat: "norm" divides by √(2 ln #sampled patterns). With the full pattern count the worst pair's norm is 1.42, not 1.55. The "1.0–1.55" range therefore depends on the sample size. This is a cosmetic point and does not affect the p^{−1/2} fit. |
| 15 | Controls (small p; q = 9, 27, 81, 243) | **REPRODUCED exactly** | Every value I recomputed in out/controls.txt matches to the printed digits: p = 7, 29, 61, 67, 211; q = 9 with m = 7, 13; q = 81 with m = 73, 91 (L*, Z_3..Z_5, J_3 full max, frob_ok). N(27) = 757 is prime, and N(243) = 13·4561 has no window divisor. Note: at p = 61, 67, 79, window subgroups with λ ≈ 0.6–0.7 have L* = 3, so (A_3) fails at small primes. This is consistent with the heuristic d ≫ q^{1−1/C}, and the memo should mention it next to "L* ≥ 5 at all sampled p ≥ 2207". |
| 16 | q = 27: Singer link vacuous; failure sits in S2 | **CONFIRMED (consistent with deepen2 §6 and W59 review item 17)** | Nothing in the memo is a NO statement that holds at q = 27. Lemma 3.1 and Prop 2.1 are field-free but conditional or vacuous there. Wording: "any proof must use the primality hypotheses of Lemma P" should read "must use the absence of the pure/lift/sub mechanisms (Lemma P at primes)", as deepen2 says. At q = 3^r with r odd, −1 ∉ ⟨p⟩ still holds, and unflagged window subgroups exist at r = 9. |
| 17 | AGY novelty (Thms 1.2, 1.3, 3.1, 1.4) | **CONFIRMED** | The summaries match novelty_log.md. The objects are Singer-orbit unions with d → ∞. By Theorem B (e ≥ √d) they are not contained in boundedly many bounded-degree curves, and for d ≫ (log q)^2 not in Thm 1.4-type unions either. Bounded degree e and bounded number t of curves is AGY's setting, and nothing here re-proves it. The memo makes no claim about c(PG(2,q)). |
| 18 | "Close the Singer track as a proof route" | **CONFIRMED** | Every sufficient window input (J^full_{≤j₀}, J^{(0)}_{≤j₁}, (A_C)) is a thin-family Gauss-sum phase statement with no tool. The one alternative offered (the arc inverse theorem) implies NO_C by item 11. S2 ≡ NO_C is quoted from the wave-59 synthesis and not re-verified here. |

## 2. REQUIRED edits

1. **J definitions (§1, §3.2, §4.5, §6, §7, lead summary, TRIED_LOG).** State that C_i(h) = Σ_c Π L(c+h_l) over
   distinct h_l is J^dist. Define J^{(0)}_j as J^full at h = 0, with falling factorials. Say that the stress test
   measures J^dist_{3,4} and the diagonal only, not mixed repeated-class patterns. Replace "J fails at the Baer
   subgroup" with "J^full fails (Z_3/main = 7.2, Z_5/main = 262); J^dist_3 holds (max|dev|/main = 0.003)".
2. **Arc inverse theorem (§4.5, §9 "Refuted/closed", TRIED_LOG "Untried variants").**
   - Add the robust form of Theorem B (o(p) exceptions), or flag it as a needed lemma (sketch in item 11).
   - State that the inverse theorem, applied to a (1..C)-set (a (k; C)-arc with k ≥ p+1), plus the W33 Closure
     Lemma, gives NO_C. It is S*⁺ and is therefore not weaker than NO_C.
   - Cite the repeats: W30-dichotomy, W33-synthesis (S*⁺), W33-nie-adapt.
   - Remove it as an "untried variant" route to (A_C), or keep it only with the label "≥ NO_C".
3. **Prop 5.1 novelty.** Replace "general i is not found in the repo" (§5, §9, AGY check, TRIED_LOG) with "W29 §4.1
   sketched every fixed j (not checked); exact formula and integer checks here". Fix the Cor 5.2 derivation as in
   item 13.
4. **Small corrections.**
   - §4.3: Z_j → 0 only for j ≥ 4.
   - §4.4: "one Galois orbit" holds only for u coprime to m. Note that −1 ∉ ⟨p⟩ also holds at q = p^r with r odd.
   - §4.2: "solid for the stated template".
   - Prop 3.2(1): "non-negative" (p_{C−1} = 0 at λ = 1).
   - §4.5/§7: (A_C) fails for every C ≥ 2 at Kestenband subgroups.
   - §7: replace "primality hypotheses of Lemma P" with "absence of the pure/lift/sub mechanisms".
   - BARRIERS_INDEX citations: give route names, not line numbers ("row 37/38").
   - §6: add that (A_3) fails at p = 61, 67, 79 (L* = 3, λ ≈ 0.6–0.7).
   - §6: note that the "norm" uses the sampled pattern count.

## 3. Return summary

Verdict: the memo's negative conclusion stands. Everything checkable was reproduced exactly with independent code:
- the controls at q = 9 and 81 and at small primes;
- three stress pairs, including two full J_3 scans;
- the LP table;
- the all-order Parseval identity, including at prime powers.

The height identity and Lemma 3.1 were re-derived. The q = 27 behaviour is consistent: N = 757 is prime, the Singer
link is vacuous there, and the chain's failure sits in S2.

Three defects need fixing:
1. J^{(0)} / the Baer "J false" are stated against the wrong form of J. At Baer q = 81, J^dist_3 holds and only
   J^full fails.
2. The arc inverse theorem proposed as a route to (A_C) is itself at least as strong as NO_C (S*⁺, via the W33
   Closure Lemma), and it is a repeat. The memo also omits the needed robust form of Theorem B.
3. The general-order mean square was already sketched in W29.

None of these changes the outcome.

SURVIVES AS ROUTE TO PROOF: no — every window input (J^full_{≤j₀}, J^{(0)}_{≤j₁}, (A_C)) is a thin-family Gauss-sum phase statement beyond all available tools, the only alternative offered (large-arc inverse theorem) already implies NO_C, and the chain would still need S2 ≡ NO_C.
