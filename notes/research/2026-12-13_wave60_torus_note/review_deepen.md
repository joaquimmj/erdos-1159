# Adversarial review of W60-torus-note deepen pass (deepen.md + paper/torus_note.pdf, v2), with W60-monodromy-check merged

Date: 13 December 2026. Reviewer code: `review_deepen_scripts/` (own GF(p^r) log-table arithmetic, written from scratch;
nothing imported from `scripts/` or `deepen_scripts/`). The PDF rebuilds cleanly from the .tex (14 pages, two pdflatex runs).

## Verdict table

| claim | verdict | how checked |
|---|---|---|
| E1: κ(4..14) floors 1.20e-3, 6.62e-4, 2.34e-4, 6.87e-5, 9.76e-5, 3.68e-5, 1.10e-5, 4.73e-7, 5.99e-6, 2.08e-6, 6.24e-7 | **CONFIRMED** | `kappa.py`: own factorial-basis conversion (Stirling S(n,k)), exact cell maxima of g_F, Ψ, Ψ' from the certificate JSON cells. This gives κ = 1.2086e-3, 6.6291e-4, 2.3460e-4, 6.8766e-5, 9.7642e-5, 3.6802e-5, 1.1061e-5, 4.7358e-7, 5.9932e-6, 2.0891e-6, 6.2484e-7. Every cell's F is valid on {1..C}, has m > 0 and degree ≤ j0, and the cells tile [1, C]. The P1 printed in the PDF is ≥ my pass-K value for every C, so it is conservative. |
| E1: v1 also rounded up at C = 6 and C = 10; the review missed them | **CONFIRMED** | note.md line 364 prints 2.35e-4 and 1.11e-5. The exact values are 2.3460e-4 and 1.1061e-5. review.md E1 does not list C = 6 or C = 10. |
| C = 4 threshold: 4.552e10 (4.56e10 suffices); exact κ gives 4.487e10 | **CONFIRMED** | (256/1.20e-3)² = 4.551e10 and (256/1.2086e-3)² = 4.487e10. |
| Prop 11.1 (E2): S_r = {y = ±x³} ∪ V is a (1..4)-set for odd r | **CONFIRMED** (proof re-derived) | Brute force over all lines (`e2.py`): q = 27 gives {1:468, 2:3, 3:78, 4:208}; q = 243 gives {1:39204, 2:3, 3:726, 4:19360}; q = 9 has 16 empty lines; q = 81 has 1440 empty lines. All match. |
| E2 literature: BF Thm 12 (upper bound), BI Állítás 2.1 / AGY22 Rem 3.7 (lower bound) | **CONSISTENT WITH REPO RECORDS, NOT RE-READ** | PRIOR_ART.md and RESEARCH_BRIEF_2026-12-05 mark BF Thm 12 and BI 2.1 as [read]. msp.org is blocked here. AGY v2 independently says Bruen–Fisher gave a union of irreducible cubics in PG(2,3^r) with k ≤ 5, where AGY's k means \|B∩L\| < k. So the cap is 4, which is consistent. |
| E3: inertia wording; explicit list of the uses of (T); primality of q never used | **CONFIRMED** | Re-read M1 steps 1–6, M2, W1–W4. Every use of the characteristic is p ∤ s, p ∤ t, p ∤ t−s or p odd. |
| Lemma M1 over F_q under (T) | **CONFIRMED** | Re-derived the normal form (σ^s = κγ, ρ^s = κ^{-u}γ^{u'-v'}), the critical values and f(Z')^s = w*, primitivity (Lüroth argument, b \| gcd(t, t−s)), and the Newton polygons at 0 (gap 1/t, slopes in lowest terms) and at ∞ (gcd(u', t) = 1). |
| Lemma M2 | **CONFIRMED** (wording nit) | The argument is correct. "None of these contains a transposition" refers to the kernels {1, A_t, V_4}, not the quotients; it should say so. Goursat is not needed, since A∩B = L already gives the direct product. |
| Lemma W, Lemma N | **CONFIRMED** | Riemann–Hurwitz gives 2g ≤ kD − k ≤ jD. The W3/W4 error terms fit because q ≥ (2j+3)². In N, the ord_P identity (t−s)(u'−v') − sv' = 1 is correct, and so is the s-subset exchange. |
| Theorem B / B♭ over F_q | **CONFIRMED** | Re-derived. The Fourier weight bound Σ_ψ ν(ψ) ≤ eμ uses √(eβ) ≤ eβ for curves that are met. Own data (`mom.py`), normalised error √q\|M_j/μ^j − 1\|/t^j: q = 625 (1,3) gives 0.011 and 0.002; q = 625 (2,3) gives 0.011 and **0.0178**; q = 343 (1,4) gives 0.009 and 0.003. All are ≤ the claimed max of 0.018. |
| Prop 4.3: sharpness of (T), including p \| s; disc = cκ^aγ^b; b odd means M2 fails, b even means M1 fails | **CONFIRMED** (nit: p odd) | `disc.py` computes sympy discriminants **directly** (not via Swan's formula) for all coprime s < t ≤ 8 and p ∈ {3,5,7} with p \| st(t−s). All are nonzero monomials. Examples: (1,3) p=3 gives κγ³; (3,4) p=3 gives −κ⁹γ³; (2,5) p=3 gives −κ¹²γ⁸; (1,6) p=3 is even; (1,5) p=5 is odd. All match. The proposition assumes p odd; p = 2 is excluded by (T) anyway. So "sharp" means "sharp among odd p". |
| Cor C, Thm D, D♭, R* over F_q | **CONFIRMED** | Re-derived the step-1 side-orbit bound (≥ n/(et)), M_1 = μ(n−1)/n, the window algebra, the Bonferroni main term and the final checks: 6.80 and 7.50 < 7.92 at L = 80. |
| Prop 11.2(i): every tame rep of H_{1,3}^{(e)} has t' > n/(3e) | **CONFIRMED** | The difference-triple argument was re-derived. The strictness \|y\|A + \|x\|B < 3t' holds because only one label has absolute value 3 and A, B ≥ 1. The enumeration in reps.txt agrees. |
| Prop 11.2(ii): every tame rep of a cyclic K ≤ Stab_T(S_r) has et' > n/6 | **CONFIRMED** | Re-derived. My own enumeration in `tau.py` agrees: min et' = 5, 14, 41, 122 at q = 27, 81, 243, 729. |
| Prop 11.2 "Consequently none of Thms B, **B♭**, D, R*, Cor C applies" | **GAP (conclusion true, proof incomplete)** | See §1. The proof treats only the e^{j−1} branch. It does not treat the (1+Φ) profile branch of Cor C and Thm B♭, nor D♭. I supply the missing step and check it numerically. |
| Theorem P (planted line) and corollary | **CONFIRMED** (nit) | Re-derived. My own code (`planted.py`) at q = 27, (1,4), e = 13, k = 25 gives M_4/μ⁴ = 65.675, and the bound is attained exactly. Nit: that example's H is {1, diag(−1,1,1)}, a homology of order 2. This is legal for Theorem P but degenerate. |
| §char3 table (H_{1,5}, H_{2,5} two-curve sets) | **CONFIRMED** | `tab.py`: at q = 27 both have the same law as S_3. At q = 243 both have 9680 empty lines. |
| Failure modes I/II/III at q = 27; the error factor 842; H_{1,5} needs q ≳ 2.7e11 (r ≥ 24) | **CONFIRMED** | 5·7·125/√27 = 842. (625/1.2e-3)² = 2.71e11. 3^23 < 2.71e11 < 3^24. |
| AGY quotes (Remark 3.3, Thm 3.1, "not explicit", no torus/invariant statements) | **CONFIRMED** (nit) | Re-fetched arxiv.org/html/2510.15332v2. Remark 3.3 is quoted verbatim. Thm 3.1 says "for q sufficiently large with respect to d̃". There are 0 hits for torus, Singer and invariant. Nit: AGY Thm 1.2 assumes q is an **odd** prime power, and §2 of the PDF omits "odd". |
| Novelty: regime e → ∞ or t → ∞ (unbounded total degree) is outside AGY | **AGREE** | The curves are singular for t ≥ 3, so Remark 3.3 does not reach them. I did not search the wider literature on group-invariant blocking sets (offline). |
| "Prop 11.1 likely folklore" | **REVISE** | AGY's own description makes it very likely that this is Bruen–Fisher's construction. Credit it to BF rather than "also given by the following self-contained construction". |

## 1. The gap in Prop 11.2 "Consequently" and its repair

The PDF bounds only the quantity 5(j+4)t'^j e^{j−1}/√q. But Cor C's window is t^{j0}·min(e^{j0−1}, 1+Φ_{j0}(τ,e)) ≤ κ√q, Thm B♭ has the factor (1+Φ_j), and D♭ puts 1+√e·τ inside the logarithm.

Cor C's side condition only needs C < n/(et'). With et' slightly above n/6, the ratio n/(et') can lie in (4, 6), so C = 4 is not excluded. Small t' together with large e then leaves the window decided by τ alone.

Such representations exist: q = 81 has t' = 2, e = 8 inside the stabiliser, and q = 729 has t' = 5, e = 26 or e = 28. So the claimed consequence is not proved as written.

**Repair (2 lines, verified).** Let K = H'^{(e)} ≤ Stab, where H' = H_{s',t'} (after permuting coordinates) has log-generator (X', Y').
- The curves of H' are its orbits. Every orbit that meets S_0 contains exactly c = #{k ∈ Z_n : k(Y'−3X') ∈ {0, n/2}} points of S_0, and c ∈ {g, 2g} with g = gcd(Y'−3X', n).
- So β_κ = c/n on 2n/c curves, and τ = √(n/c − 1).
- **Case c = n.** S_0 is H'-invariant, so e = 1 and t' > n/6 by (ii).
- **Case c ≤ n/2.** Then τ ≥ 1, so 1+Φ_{j0} ≥ e^{(j0−2)/2}τ^{j0} ≥ e^{(j0−2)/2}, and t'^{j0}(1+Φ_{j0}) ≥ (et')^{(j0−2)/2}·t'^{(j0+2)/2} > (n/6)^{(j0−2)/2}·4^3, which is far above κ√q.
- **D♭.** The quantity t'(1+√e·τ) is ≥ √(t'·et') ≥ √(n/6) (when τ ≥ 1), or equals t' > n/6 (when e = 1). Either way the second term of D♭ is < 4.

**Numerical check (`tau.py`).** τ was computed by brute force over orbits for q ≤ 243 and matches the formula. Over all tame representations of cyclic K ≤ Stab with 4 < n/(et'), at q = 27 ... 2187: τ = 0 only when e = 1, and otherwise τ ≥ 2.6. The minimum of t'^4·min(e³, 1+Φ_4) is 625, 8192, 8.3e5, 1.1e7 and 1.8e10, against κ√q ≤ 0.06.

**Required edit.** Add this paragraph to the proof of Prop 11.2 and to deepen §1.3.

## 2. The even-r consistency check: closed for an explicit set

Take S'_r = {y = x³} ∪ {y = νx³} ∪ V with ν a non-square of F_{3^r}. Prop 11.1's proof goes through verbatim for **every** r, because exactly one of α and α/ν is a square. Own brute force (`e2nu.py`):

| q | load law over all lines |
|---|---|
| 9 | {1:48, 2:3, 3:24, 4:16} |
| 27 | {1:468, 2:3, 3:78, 4:208} |
| 81 | {1:4320, 2:3, 3:240, 4:2080} |

For even r we have ν² ≠ 1, so nothing in T swaps the two curves. Hence Stab_T(S'_r) = H_{1,3}, and Prop 11.2(i) (all e) together with the τ-argument of §1 covers it.

Consequences:
- **Recommended:** state Prop 11.1 with ν for all r ≥ 2. Then c(PG(2,3^r)) ≤ 4 is self-contained for every r, and BF is still credited.
- deepen §1.3 / §5 "remaining check" is closed for this set. Bruen–Fisher's actual even-r set is unread.

**Boros-type sets (sketch, data).** Take {y = ±x^5} ∪ V at q = 125 (−1 is not a 4th power for odd r).
- It is a (1..6)-set (`boros.py`): {1:6262, 2:7691, 3:248, 5:62, 6:1488}.
- The minimum of et' over tame representations of cyclic stabiliser subgroups is 14, against n/10 = 12.4.
- The same difference-triple argument with labels {1, p−1, −p} gives et' > n/(2p) in general. The τ-argument then applies unchanged.
- So no conflict with Cor C. This is a sketch, not part of the note.

## 3. Other points

- The deepen summary and the brief call the C = 4 threshold "p ≥ 4.55e10". The PDF correctly uses q and 4.56e10.
- Theorem P's corollary needs k ≥ k0(j, η) with k ≤ (q−2)/t. This holds for fixed t and large q; it would be clearer to say so.
- Data claims I did not re-run: the Part C monodromy TV ratios and moments_q at q = 3^7, 5^4, 7^3. My own q = 625 and 343 runs are consistent with them.

## Assessment

- **Mathematics.** Every proof I re-derived holds. The one defect is the incomplete "Consequently" in Prop 11.2: the conclusion is true and is repaired above, but it is not proved in the PDF.
- **Constants, E2 data, sharpness discriminants, Theorem P example and AGY quotes.** All independently reproduced.
- **Required before submission:**
  - (R1) add the τ-argument to Prop 11.2;
  - (R2) credit Prop 11.1 to Bruen–Fisher and state it with a non-square ν for all r, which also closes the even-r check;
  - (R3) say "odd q" in the AGY Thm 1.2 paraphrase and "for odd p" in Prop 4.3's sharpness claim;
  - (R4) fix the M2 kernel wording.
- **Labels after the edits:** all "solid" labels stand.
- **Standing:** the note is a correct restricted-class (torus-invariant or near-invariant) result.
- **Route to proof:** the S2 bridge from general (1..C)-sets to this class is untouched and equivalent to NO_C, and Theorem P caps the cap-free moment method near |H| ≈ q^{(j−2)/(j−1)}.

SURVIVES AS ROUTE TO PROOF: no — the note is a correct restricted-class result for torus (near-)invariant sets (with one fixable gap in Prop 11.2's consequences). Theorem P bounds the cap-free moment method, and the S2 reduction of general (1..C)-sets to this class is untouched and equivalent to NO_C, so nothing here bounds c(PG(2,p)).
