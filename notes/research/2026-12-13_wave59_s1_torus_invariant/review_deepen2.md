# Adversarial review of deepen2.md (W60-S1-torus-extend)

Reviewer date: 13 December 2026. Compute: about 5 min on one core at nice 19. The independent scripts are in the
reviewer scratchpad `rev60/` and were not copied into the repo; they share no code with `scripts/deepen2_*.py`:
- `gf_check.py`: own GF(9) and GF(27) arithmetic, with all lines of PG(2,q).
- `lemmaC.py`: brute-force Lemma C and Prop. L.
- `bflat_moments.py`: actual moments of invariant sets compared with the B♭ bound.
- `sr_indep.py`: the SR counts over **all** generic lines, without the section ℓ_0(γ), divided by n.

Sources:
- AGY arXiv:2510.15332. The abstract page and the v2 HTML were downloaded again today. The abstract lists only
  [v1] and [v2]. Extracted from v2: Thms 1.2, 1.3, 3.1, the §3 standing assumption, and §5 (eq. (5.1), Thm 5.1,
  Remark 5.3, Question 5.4).
- From this repository: deepen2.md, deepen.md, memo.md, review_deepen.md, and the novelty_log.md entries.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| A | §1 AGY statements | **CONFIRMED** | All checked against the v2 text:<br>• Thm 1.2: "Let q be an odd prime power … fewer than c₀ log q geometrically irreducible conics".<br>• Thm 1.3: as stated.<br>• Thm 3.1: no parity in the statement. "Throughout the section, we assume that q is an odd prime power" is the standing assumption. The theorem asks for components of degree ≥ 2 that are reflexive, and degree < p implies reflexive.<br>• §5: the pencil y z^{d−1} = x^d − α z^d, i.e. translates (unipotent), and Remark 5.3 uses d′ = gcd(d, q−1).<br>• Stripped text: 0 hits each for torus, Singer, subgroup, invariant, cyclic, moment, coset. |
| A′ | §2 table, "by AGY Thm 1.4, ≍ log q curves of degree t can block, so with e ≥ c log p invariance alone does not prevent blocking" | **OVERREACH (nit)** | Thm 1.4 and §5 construct blocking unions from the translate pencil x^d − α, not from torus orbits y^s = κx^t. AGY gives no statement that ≍ log p whole torus curves block. Reword to: "AGY Thm 1.4 shows that bounded degree with unboundedly many curves can block in general; for torus orbits this is not known from AGY". |
| A″ | §2 Case 1/2: the AGY class through subset monotonicity | **CONFIRMED, small precision** | The curves y^s = κx^t (gcd(s,t) = 1) are rational, geometrically irreducible, of degree t < p, hence reflexive. In Case 2 the count of curves met is ≤ C/θ because μ = M_1 ≤ C. Precision: the vertex (1:0:0) is not on W. The *statement* of Thm 3.1 gives one skew line, which could pass through it. Use the positive proportion from the *proof* (Entin), or Lemma M2. This is harmless, but should be said. |
| F1 | λ_k and the M_4, M_5, M_6 formulas | **CONFIRMED** | Recomputed by hand:<br>• λ_4 = 1/8 (t = 2) gives the coefficient 3μm_3. Three conics: 81 − 36 + 9 = 54.<br>• t = 3: −15μ³m_3 + 24μ²m_4 − 10μm_5.<br>• The Δ_6 band [−10μ²m_4, 10μ²m_3] follows from C(6,3)/2 = 10 and the log-convexity inequalities P_2P_3 ≤ P_1P_4 and P_3² ≤ P_1P_5. |
| F2 | Curves indexed by κ, canonical base points (κ^u, κ^v), σ^s = κγ | **CONFIRMED** | κ̃ is onto because the indices gcd(s,n) and gcd(t,n) are coprime. Kernel = H_{s,t}. The exponent check u′(t−s) − v′t = 1 is deepen.md's definition, so σ^s = κ^{sv−tu}γ = κγ. The product of roots is (−1)^{t+1}γ^{u′}/κ^v.<br>Own code checks that the n orbits partition the torus for (s,t) = (1,4) and (2,5) at p = 1009 (s = 2 with p − 1 even is the case the earlier review flagged). |
| F3 | Residual density 1/27 + O(p^{−1/2}) | **CONFIRMED** | 1[F=0] = Σ_{i≤3}(−1)^iC(F,i) is exact for F ≤ 3. The mixed factorial moments → 1 under S_3³ (Lemma M2), so Π(1 − 1 + 1/2 − 1/6) = 1/27, which is also the 3-cycle proportion in Entin. Generic lines avoid V. The o(p) extra points kill only o(p²) lines. AGY is cited correctly (proof, not statement). |
| F4 | Errata (memo Thm D (t−1)/ℯ²; §9 rewording; q = 27 column) | **CONFIRMED** | Matches review_deepen.md. |
| L | Prop. L: W_j = (e^{j−1} − 1)μ^j for single-class profiles | **CONFIRMED** | Own brute force (e = 5, 12; j = 3, 4; μ = 2) gives exact equality. The claim that the method cannot gain there is a correct statement about the method (the worst case of the phases), not a lower bound on M_j − μ^j. |
| C | Lemma C (Parseval / Cauchy–Schwarz on the two free positions) | **CONFIRMED** | Re-derived: B̂ normalisation, ‖B̂′‖_2² = β − β², ‖B̂′‖_1 ≤ √(e−1)σ, last pair ≤ σ_aσ_b by Cauchy–Schwarz for every shift.<br>Own brute force: 400 random sequences, e ≤ 12, j = 2..4. No violation; max lhs/rhs = 1.000 (attained). |
| B♭ | \|M_j − μ^j\| ≤ 5(j+4)t^j(1+Φ_j)μ^jp^{−1/2}; Φ_j ≤ e^{−1}(1+√eτ)^j; τ ≤ √e | **CONFIRMED** (solid) | The summation over c⃗ factorises. Σβ_c = μ, and N ≤ eμ gives τ ≤ √e. Lemma N covers every m⃗ ≠ 0 for j ≤ t.<br>Own actual moments (p = 1009, (1,4) and (2,5), e = 6, 12, 36, thin/half/thick): \|M_j − μ^j\| ≤ 7 against B♭ bounds of 10²–10⁸. The bounds are vacuous at this p; there is no contradiction.<br>**Note:** for single-class profiles 1 + Φ_j > e^{j−1}, e.g. e = 6, j = 3: 43.4 against 36. So B♭ alone is *weaker* than B there. The text's "(and also … Theorem B)", i.e. take the min, is needed and correct. |
| B♭-num | "μ^jΦ_j within a factor 1.0–1.3 of the exact W_j" | **INCORRECT (numerical nit)** | Their own `out/deepen2_bflat_check.txt` gives refined/exact from 1.01 to **2.13** (random density 1/2, e = 12, j = 4: 2003/941.8; e = 101, j = 4: 1.54). Write "1.0–2.2". The "old bound overshoots up to 4.5·10⁵" figure is correct (thick, e = 101, j = 4). |
| C♭ | Profile form τ ≤ e^{a/2}; 1 + Φ_4 ≤ 12e^{1+2a}; window table; a = 1/4 gives \|H\| ≥ p^{2/3}·t^{8/3} (constants aside) | **CONFIRMED** | √β ≤ e^{a/2}β when β ≥ e^{−a}. Each of the four terms is ≤ e^{1+2a}. The exponents 1/(1+2a) give p^{1/2}, p^{1/3}, p^{1/4}, p^{1/5}, p^{1/6}. j0(C) = 4 for C ≤ 7 (memo certificate), and t ≥ 4 is needed. AGY scope: a > 0 allows up to e^aμ → ∞ curves, outside AGY's statements. Correct. |
| D♭ | (1 + Φ_i ≤ 2(1+√eτ)^i; same log balance) | **CONFIRMED** | Re-derived: 9C log(tC(1+√eτ)) ≤ (9/25) log p. |
| F♭ | LP with the B♭ error | **CONFIRMED as solid (numerical certificate)** | The LP inputs are unchanged and only the error size changes. Lemma C bounds all m⃗ ≠ 0, the degenerate ones included, so it is valid for B+ with j ≤ 2t. |
| R*♭ | Window read on the rounding A | **CONFIRMED (conditional on S2-memo Lemmas R, R2, as before)** | The remark that τ is not Hamming-stable is correct and important. |
| §4.4 | j = 2 carries no information; the other negative remarks | **CONFIRMED** (j = 2 solid; others plausible sketches) | Only O(p) non-generic lines exist, each with ≤ C points, so M_2 = μ² + O(C²/p). Check: (2/3)δ₁ + (1/3)δ₄ has M_2 = 4 = μ². |
| SR-exact | Exact formula M_j = (ne)^{−1}ΣN·R; ΣR = e^jΠβ; SR ⇒ e^{(j−1)/2} | **CONFIRMED** (solid implication) | Re-derived the error e^{j−1}μ^j max\|err\|/n. Under SR this gives e^{(j−1)/2}p^{δ−1/2}. At j = 4, e ≤ p^{1/3} meets both terms. |
| SR | Hypothesis SR_j | **HEURISTIC, correctly labelled; plausible** | It is a random-phase (Deligne–Katz type) uniformity over a growing number of twists, and it is not proved. For e^{j−1} ≈ p it becomes a no-concentration statement (every class tuple hit ≤ p^δ times), which is stronger than it looks. |
| SR-data | Dispersion 0.56–2.42, flat in e; max dev ≤ 8.3√mean | **CONFIRMED qualitatively, with two caveats** | Own independent counts (all generic lines, divided by n; integrality checked) at p = 1009, (1,3), j = 3, e up to 63. The curve sequences include structured and repeated ones: κ-ratios of small order, (κ, −κ, κ) with j_c = 2, one full curve j_c = 3. Results: dispersion 0.03–1.78, max dev/√mean ≤ 9.5, nothing growing with e.<br>(i) The deepen2 column "maxdev/sqrt" is the **average over 20 tuples of the max**, not the max over tuples; one random tuple gave 9.54 > 8.3. Say "≤ ≈10".<br>(ii) Their data use only distinct curves (j_c = 1). SR is stated for repeated curves too. My repeated-curve runs behave the same.<br>Minor: §0 says "1.0–8.2", the §4.5 table says 8.3. |
| Q | q = 9, 27, 31: two-curve sets, e = 1, τ = 0, B♭ = B vacuous (1455, 6736); M_1..M_4 | **CONFIRMED** (own GF(27) code, x³ = x + 1) | (1,3), (1,5) and (2,5) at q = 27: \|S_0\| = 52, generic {1: 468, 4: 208}, all 757 lines have loads in [1, 4], M = (1.923, 3.692, 7.385, 7.385).<br>q = 9: (1,3) generic {0: 16, 2: 32, 3: 16}; (1,5) {1: 16, 2: 48}, with a line of load 9.<br>The failing step (Lemma M1: char > t and a prime field, i.e. AGY's p > d / reflexivity) is correctly identified. M_1 = μ(n−1)/n explains 1.923. |
| CH | Plug-in: widens the torus part of K; the S2 conjecture is untouched (≡ NO_C) | **CONFIRMED** | — |
| N | Novelty | **CONFIRMED** | Worded as "not found in repo / literature read". AGY has no torus, subgroup, invariant or moment content. The bounded-e/t case (and bounded t with boundedly many curves) is not claimed. AGY is cited. Lemma M1 is attributed to Cohen and the scheme to W28. |
| S | Singer | **NOT ADVANCED (as stated)** | The user's request (subgroups of the torus **and Singer** of unbounded degree or index) is met here only for the torus. Singer is handled separately in W60-S1-singer-moments. |
| novelty_log | W60-S1-torus-extend entry | **CONFIRMED** | Accurate. The two numerical nits above (1.0–1.3; 8.3) are not repeated there. |

## Required edits (small)

1. §4.2: "within 1.0–1.3" → "within 1.0–2.2" (per the bflat output).
2. §4.5 / §0: state that max dev/√mean is averaged over tuples, and harmonise 8.2 vs 8.3 (the single-tuple max can reach about 10).
3. §2 table: soften the Thm 1.4 inference (AGY's blocking unions are translates x^d − α, not torus orbits).
4. §2 Case 2: the vertex (1:0:0) ∉ W; to keep V, use the positive proportion of skew lines (proof of Thm 3.1, or Lemma M2), not the bare statement.

## Answer to the user's request

- AGY v2 was re-read today.
  - Thm 1.2: q odd, fewer than c₀ log q conics.
  - Thm 1.3: char p > d, ℓ(q) → ∞, no rate.
  - Thm 3.1: bounded total degree, reflexive components, no parity in the statement.
  - Unions of curves of bounded degree (boundedly many) are AGY's and are not claimed.
- deepen2.md claims only the asymptotic (p prime) regime where e → ∞ and the number of curves met is unbounded, or t → ∞. AGY is cited throughout.
- Singer of unbounded order or index: not advanced in this file.

SURVIVES AS ROUTE TO PROOF: no — B♭/C♭ are correct (|H| ≥ p^{2/3} for curves filled to ≥ e^{−1/4}, p^{1/2} for fixed fractions), but they concern only (near-)invariant sets; the bridge S2-AI from general (1..C)-sets is unproved and equivalent to NO_C, and the thin one-orbit-per-curve profiles it would produce are exactly where B♭ gains nothing (Prop. L) and only the unproved Hypothesis SR would help.
