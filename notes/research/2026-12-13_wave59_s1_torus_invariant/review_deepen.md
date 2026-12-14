# Adversarial review of deepen.md (W59-S1-torus-deep)

Reviewer date: 13 December 2026. Compute: about 15 min, one core, nice 19. The independent scripts are in the
reviewer scratchpad (`rev59/gf_sets.py`, `model_check.py`, `charsum_check.py`, `lp_check.py`, `slack.py`) and were
not copied into the repo. They share no code with `scripts/deepen_*.py`.

Sources:
- AGY, arXiv:2510.15332. The abstract page lists v1 and v2 (last revised 30 Sep 2026), with no v3. The v2 HTML was
  downloaded again on 2026-12-13. Thm 1.2, 1.3, 1.4, 3.1, Thm 3.2 (Entin), the §3 standing assumption and Remark 3.3
  were extracted verbatim.
- `memo.md` and `review.md` of this directory.
- S2-conjecture-chain memo §5 (Lemma R, Lemma R2).

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | §1 AGY statements and scope | **CONFIRMED** | Re-extracted from v2:<br>• Thm 1.2: q odd, fewer than c₀ log q conics.<br>• Thm 1.3: d ≥ 3, degrees {2..d}, ℓ(q) → ∞ over p > d.<br>• Thm 3.1: no parity hypothesis in the statement; "Throughout the section, we assume that q is odd" opens §3. So the novelty_log correction is right.<br>• Thm 1.4: c_d log q curves of degree d block.<br>Word counts in v2: torus 0, Singer 0, subgroup 0, invariant 0, cyclic 0, moment 0.<br>The bounded-e, bounded-t case (≤ Ce + 3 reflexive curves of degree t, p > t) is AGY's class. deepen.md claims only e → ∞ or t → ∞. |
| 2 | Lemma M1 (trinomial monodromy S_t; transposition / (s)(t−s)-cycle / t-cycle) | **CONFIRMED** (re-derived line by line) | Re-derived:<br>• the normal form σ^s = κγ;<br>• the critical values (s/t)Z'^{t−s}, distinct and nonzero;<br>• the indecomposability argument (b \| gcd(t, t−s) = 1);<br>• Jordan's theorem;<br>• the descent to L (proper normal subgroups of S_t contain no transposition);<br>• w* = (−1)^{t−s}s^s(t−s)^{t−s}/t^t.<br>Newton polygon: the gap is 1/t, the slopes differ by 1/(s(t−s)), and the fractions are in lowest terms (t(u'−v') ≡ 1 mod s, sv' ≡ −1 mod t−s). This is classical in substance (Cohen 1980), as stated. |
| 3 | Lemma M2 (S_t^k; ramification index s(t−s) over 0) | **CONFIRMED** | Goursat plus disjoint branch points γ_c* = w*/κ_c (distinct curves ⇔ distinct κ). Over 0 the inertia is cyclic, so its order is the lcm of the orders of its images = s(t−s). This closes the gap flagged in the W28 and W59 reviews. |
| 4 | Lemma W (2g−2+N ≤ (j+2)D; character sums ≤ (j+4)D√p) | **CONFIRMED** | Riemann–Hurwitz is tame, with k + 2 branch points. The zeros and poles of the a_l lie over {0, ∞}. The constants were checked, including (2j+2)D + 1 ≤ 2D√p for √p ≥ j + 2. |
| 5 | Lemma N (non-degeneracy for j ≤ 2t−1; the only degeneracy at j = 2t is two full curves with exponents a, −a, constant) | **CONFIRMED**, by proof and independently | Proof re-derived: ord_P(F) ≡ Σ_{A(P)} m (mod e), all s-subsets by transitivity, exchange (s + 1 ≤ t), gcd(s,t) = 1, Vieta ratio c'/c.<br>Independent code, p = 4001, **random base points** (so κ need not be an s-th power), (s,t,e) ∈ {(1,2,4), (2,3,2), (1,3,5)}:<br>• non-degenerate configurations: \|T\|/p ≤ 0.051, \|T\|/(D√p) ≤ 0.29;<br>• degenerate configurations: \|T\|/p = 0.999, 0.981, 0.990. |
| 6 | Theorem B, explicit constant 5(j+4) | **CONFIRMED** | Re-derived the λ-orbit reduction, Parseval / Cauchy–Schwarz Σ_ψ ν ≤ eμ (using #{β_c > 0} ≤ eμ), and the final constant (√p/(p−1) ≤ 2/√p). |
| 7 | Prop. B+ (model up to 2t−1; additive-energy term Δ at j = 2t) | **CONFIRMED**, with a text error in §6.1 | Re-derived:<br>• mod_j = j![z^j]Πe_t(β_c z);<br>• Δ = C(2t,t)Σ_{c<c'}(E − β^tβ'^t);<br>• 0 ≤ E ≤ min(…);<br>• the Jensen and Chebyshev relaxations.<br>**Error:** in §6.1 the formula "M_4 ∈ μ⁴ − 4μ²m_2 + **6**μm_3 + […]" (t = 2) is wrong; the correct coefficient is **3** (4!·λ_4 with λ_4 = 1/8). Check: three whole conics have E(X)_4 = 54 = 81 − 36 + 9, measured 55.43 (p = 1009) and 53.96 (p = 2017). The LP script uses the correct series (sympy log e_t), so Theorem F is unaffected. Fix the text. |
| 8 | Theorem D (C ≥ min{(t−1)/ℯ², (1/25)log p/log(te log p), (p−1)/(et)}) | **CONFIRMED** | Re-derived:<br>• Bonferroni sign (J odd);<br>• the tail bound (ℯμ/(J+1))^{J+1} ≤ ℯ^{−ℯ²C};<br>• J ≤ min(t, 9C);<br>• the final log balance 0.36 + 0.04 < ½.<br>D_rob also holds. Nit: memo.md's table still says (t−2)/ℯ². That is weaker and not wrong, but it should be aligned. |
| 9 | Lemma H, Theorem R* | **CONFIRMED** | Lemma H is a one-line triangle inequality. R* = Lemma H + Lemma R + Lemma R2 (S2-conjecture memo §5.1–5.2, whose hypotheses t ≥ j0 and t^{j0}e^{j0−1} ≤ p^{1/2−ε} match). δ(C) is not explicit, as stated. |
| 10 | Theorem E (fractional profiles; t = 2: C ≤ 7, t = 3: C ≤ 11, t = 4..7: C ≤ 14) | **CONFIRMED** | m_i ≤ m_1 = θ and P_k ≤ μθ. The Δ band → 0 with θ. The j0 certificate is open. The fractional column of the LP output (infeasible up to C = 7 at t = 2 and up to C = 11 at t = 3) is consistent with this. |
| 11 | Theorem F (t = 2: no (1..4)-set, e ≤ p^{1/6}; t = 3: no (1..6)-set, e ≤ p^{1/6}; no (1..7)-set, e ≤ p^{1/8}; residual = three whole cubics) | **CONFIRMED as "solid (numerical certificate)"** | Own LP formulation (own λ_k, own Hausdorff rows):<br>• t = 2, C = 4, j ≤ 4: infeasible on 6001 μ-points (step 0.0005);<br>• t = 3, C = 6, j ≤ 4: infeasible on 10001 points;<br>• t = 3, C = 7, j ≤ 5: feasible only at μ = 3 (step 10⁻⁵ on [2.99, 3.01]);<br>• first feasible: C = 5 at t = 2, μ ∈ [2.279, 3.150]; C = 8 at t = 3, μ ∈ [3.000, 3.570].<br>Infeasibility margins (minimal uniform slack over the grid): 0.0088 (t = 2, C = 4), 0.031 (t = 3, C = 6, j ≤ 4), 0.036 (t = 3, C = 6, j ≤ 5). So the grid result is robust, and a Lipschitz bound would make it rigorous.<br>Residual: Σβ(1 − β) = μ(1 − m_1) = o(1) ⇒ within o(p) of three whole cubics. Correct.<br>**Citation precision:** the *statement* of AGY Thm 3.1 gives only "not blocking". The "c·p² lines miss W ∪ V" needs the proof of Thm 3.1 (Entin's Thm 3.2 and eqs. (3.1)–(3.2)). Alternatively it follows directly from Lemma M2 + Lemma W: P(all three Fix = 0) = 1/27, measured 0.036. Write "AGY Thm 3.1 (proof, Entin Thm 3.2)" or cite M2. |
| 12 | Prop. 3M ((1..4)-sets have law (2/3)δ₁ + (1/3)δ₄; (1..5)-sets have μ ∈ [2, 2.6507]) | **CONFIRMED** (first part re-derived exactly) | The sympy solution of the 4×4 system gives p₂ = (μ−2)(μ²−3μ+6)/2 and p₃ = −(μ−2)(μ²−2μ+4)/2, both ≥ 0 only at μ = 2, where p₁ = 2/3 and p₄ = 1/3. It is a structure statement, not an exclusion, as labelled. |
| 13 | §7 q = 9, 27, 31, 37, 243 counts | **CONFIRMED** (own GF(3^r) code) | All table entries were reproduced exactly:<br>• q = 27: all four sets are (1..4)-sets, 55 points, {1: 468, 4: 208};<br>• q = 243: H_{1,3} gives {1: 39204, 4: 19360}, and H_{1,5}, H_{2,5} each leave 9680 empty lines;<br>• q = 9: 16 / blocking {1: 16, 2: 48} / 16 / 16;<br>• q = 31, 37: 120/180/60/60 and 144/144/72/72 empty lines.<br>Nit: at q = 27, −1 is a non-square, so the "ν non-square" column is the same set as c = ±1. The AGL(1,3) wording is correct. |
| 14 | §8 model numerics | **CONFIRMED (qualitative)**, independently | Own exact-count code, p ∈ {1009, 2017, 4001}, all orbits (including κ not an s-th power):<br>• j ≤ 2t − 1: M_j/mod_j ∈ [0.95, 1.05] for whole profiles, mixed profiles and e ≤ 2;<br>• j = 2t: some runs fall outside the Δ band (e.g. p = 4001, (2,3), e = 2: M_6 − mod_6 = +68). This is within the (vacuous at these p) error term, as deepen.md says. The direct character sums of item 5 show no missed degeneracy.<br>These tests do not prove the asymptotics. |
| 15 | Notation §0/§3: curves C_c = {(a^s, c a^t)}, c ∈ F_p^* ("base point (1,c)") | **GAP (notational, fixable)** | When gcd(s, p−1) > 1 (e.g. s = 2), the orbits with κ = y^s/x^t not an s-th power do not pass through x = 1 and are not of the form C_c. memo.md (B0) uses a general base point (x_c, y_c). The proofs carry over verbatim with P(a) = y_c a^t − γ^{v'}x_c a^s − γ^{u'} and σ^s = κγ, and item 5 checks this numerically. Replace the notation by memo (B0). |
| 16 | §9 citable lemma | **CONFIRMED with the fixes above** | Cases (a)–(d) and the robust part follow from items 6–11. AGY is cited for the bounded case. The wording "false as stated at q = 27" is loose: it is asymptotic. Better: "its analogue over q = 3^r fails for the two-graph family, where p > t is violated". |
| 17 | Novelty | **CONFIRMED** | Novelty wording is "not found in the repo / literature read". AGY has no subgroup-invariant or moment content. Lemma M1 is attributed to Cohen, and the scheme to W28 §4 Prop. S. The Singer track is not advanced, and deepen.md says so. The user's Singer request is therefore still open. |
| 18 | memo.md review edits 1–6 | **CONFIRMED** | All six are present: q = 27 H_{1,5}/H_{2,5} with the failure mode, AGL(1,3), labels and pointers to deepen.md, Prop. S attribution, the t⁴e³ ≤ p^{1/2−ε} condition, compute time. |
| 19 | novelty_log.md entry | **CONFIRMED** | It matches deepen.md and AGY v2. The Thm 3.1 "(q odd)" correction is correct. |
| 20 | ROUTE TO PROOF: no | **CONFIRMED** | See the final line. |

## REQUIRED edits (small)

1. deepen.md §6.1: replace "+ 6μm_3" by "+ 3μm_3" in the t = 2 formula for M_4.
2. deepen.md §0, §3: use general base points (memo (B0)) instead of "C_c, base point (1, c)". Otherwise orbits with
   non-s-th-power invariant are missing when gcd(s, p−1) > 1.
3. deepen.md §6.1 (Theorem F residual): cite "AGY Thm 3.1 *proof* (Entin Thm 3.2, eqs. (3.1)–(3.2))", or
   Lemma M2 + Lemma W (zero-load density 1/27), for the c·p² empty lines. The statement of Thm 3.1 gives only one.
4. Nits:
   - memo.md Theorem D: change (t−2)/ℯ² to (t−1)/ℯ².
   - §9: reword "false as stated at q = 27".
   - §7: the q = 27 "ν non-square" column is the same set.

## Answer to the user's request (AGY check before continuing the torus and Singer tracks)

- AGY v2 was re-read. Thms 1.2, 1.3 and 3.1 are as recorded, and unions of boundedly many curves of bounded degree are
  covered there.
- Every claim in deepen.md is in the regime of unbounded index e or unbounded width t, asymptotic in p prime.
- The one place where AGY's class appears (the Thm F residual) cites AGY.
- No Singer statement was made, so the Singer track with unbounded degree or index remains to be done.

SURVIVES AS ROUTE TO PROOF: no — all results (now correct up to the small fixes above) concern sets exactly or Hamming-nearly invariant under a split-torus subgroup with large width or index; nothing reduces a general (1..C)-set to this class (S2-AI unproved), invariance forces Poisson-like statistics so the class excludes itself as random sets do, and |H| ≤ p^{3/4} (where the class becomes everything at |H| = O(1)) is untouched.
