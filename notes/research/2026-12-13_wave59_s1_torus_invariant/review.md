# Adversarial review: W59-S1-torus (split-torus subgroups of unbounded order and index)

Reviewer date: 13 December 2026. Compute: about 25 min, one core, nice 19. Independent scripts are in the reviewer
scratchpad and were not copied into the repo. Each check below says how it was reproduced.

Sources re-read:
- AGY, arXiv:2510.15332 v2 HTML, downloaded again on 2026-12-13 (DCC 94 (2026) 217). Thm 1.2, 1.3, 1.4, 3.1 and
  Remark 3.3 were extracted verbatim.
- W28 memo and review: K*3, Cor. K*e, §2.5, §4 Prop. S and the moment LP.
- TRIED_LOG and BARRIERS_INDEX, searched for moment, Poisson and Bonferroni entries.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | AGY scope: bounded e and bounded t are AGY Thm 3.1/1.3 (total degree ≤ Cet, reflexive for p > t); e → ∞ or t → ∞ are outside AGY | **CONFIRMED** | The v2 statements match the memo. Thm 3.1 needs bounded *total* degree d̃. Thm 1.3 needs char p > d. Thm 1.4 says ~c_d log q curves block. The v2 text has no "torus", "Singer", "subgroup", "invariant", "cyclic" or "moment". AGY is cited correctly. |
| 2 | Thm A (A1 repeat of W15/W28; A2 \|H\| ≤ C(p−1), H ≅ Z_a×Z_b with b ≤ C; A3 cyclic H = H_{s,t}^{(e)}) | **CONFIRMED** | Re-derived. In A3, gcd(x/e, y/e, n) can be > 1 for the naive lift. A CRT lift of order n always exists, and the memo's phrase "unique up to e-torsion" covers this. The window p^{1+ε} ≤ \|H\| is indeed empty. |
| 3 | Thm B: M_j = μ_0^j + O(t^j e^{j−1} μ_0^j p^{−1/2}) for j ≤ t, p > t | **CONFIRMED (proof re-derived at review level), conditional on W28 K*3** | See (a)–(f) below the table. |
| 4 | j0(C) = 4 (C = 4..7), 6 (8..11), 8 (12..14), exact | **CONFIRMED** (two independent methods) | (i) HiGHS LP on a 2001-point μ-grid for C = 4..14: the infeasibility thresholds and the feasible intervals at j0−1 match `out/poisson_cert_*.txt`, e.g. C = 5, j = 3: [2.000, 2.650]; C = 8, j = 5: [3.117, 3.373]; C = 12, j = 7: [4.146, 4.686]; C = 14, j = 7: [4.146, 6.090]. (ii) Independent exact sympy certificate: own Gale-evenness facet list and exact real-root isolation. C = 11, j = 6: 77 facets (as in the memo), no uncovered μ in [1, 11]. C = 11, j = 5: not excluded on [4.318, 5.519] ⊂ memo interval. C = 7, j = 4: certified, 14 facets. C = 4, j = 3: only μ = 2 is feasible (grid and law (2/3)δ1 + (1/3)δ4). This closes the C = 11 gap flagged in the W28 review. |
| 5 | Cor. C (no H_{s,t}^{(e)}-invariant (1..C)-set for C ≤ 14, t ≥ j0, t^{j0}e^{j0−1} ≤ p^{1/2−ε}, p ≥ p0) | **CONFIRMED** | Side orbits > C force S ∩ sides ⊂ V; the vertices are on no generic line; compactness plus an open certificate. Any representation (s,t) of H may be used. A small-t representation is unique when t ≪ √n, because 3s' ≡ t' (mod n) with small s', t' forces equality. So there is no clash with Remark (i) at primes. |
| 6 | Thm D (Bonferroni growth bound) | **CONFIRMED at sketch level** | The direction of Bonferroni (odd J, lower bound on P0) is correct, and so is the tail estimate. "A_i grows at most exponentially" is asserted without proof. It holds: 2g−2+N ≤ (j+4)t^j by Riemann–Hurwitz over the γ-line, so A'_j = O(j). The bound must be written out (REQUIRED). |
| 7 | §6: failure at q = 3^r for the two-graph sets (t = 3 < j0(4), wild), exact moments | **CONFIRMED (numbers), mechanism wording REFUTED in part** | Independent GF(27), GF(243) code reproduces the generic histograms {1: 468, 4: 208} and {1: 39204, 4: 19360}, and moments 1.923, 3.692, 7.385, 7.385. Wording: "x³ − Ax − B … its monodromy is Z/3" is wrong over the (α, β)-family. The geometric monodromy is AGL(1,3) ≅ S_3, with the same fixed-point law as prime S_3. The real defect is in the Goursat step: the quadratic resolvents √(α/c) of c = ±1 coincide geometrically, so the pair has monodromy of index 2 in S_3 × S_3. Frobenius signs are opposite because −1 is a non-square for r odd. |
| 8 | §6/§7.2: "the only cyclic torus groups carrying cap-4 sets [at q = 9, 27] contain H_{1,3}-type exponents" | **REFUTED / unsupported** | See "Does it fail at q = 27 where it must?" below. |
| 9 | §7.1, §7.3 numerics of Thm B | **CONFIRMED** (independent code) | p = 1009, (s,t) ∈ {(1,3), (1,4), (2,5)}, e ∈ {1, 3, 6, 12}, K = 3e random orbits, two seeds. For j ≤ t, \|M_j/M_1^j − 1\| ≤ 0.08 except one value 0.096 (t = 4, e = 1, j = 4), with 1/√p = 0.031 and t^j/√p ≫ 1, so this is consistent with Theorem B. P0 is within 0.006 of e^{−μ} for e ≥ 3. |
| 10 | §7.2 CP-SAT least caps | **data, partially reproduced** | Independent CP-SAT at q = 27: H_{1,3}, H_{1,5} and H_{2,5} all carry (1..4)-sets. The H_{1,3} set is the two-graph set (54 points). The H_{1,5} and H_{2,5} sets have 55 points (below). The prime-field verdicts were not re-run; they are uncertified as stated. |
| 11 | §8 robustness remark, Strategy-2 assessment | sketch / heuristic as labelled | No objection. "Not plausible as stated" is justified by Remark (iii). |
| 12 | Novelty: Thm B, Cor. C (e → ∞ or t → ∞), Thm D not in repo or literature read | **CONFIRMED with an attribution fix** | The *scheme* is not new in the repo. Poisson factorial moments + moment LP / Bonferroni ⇒ no bounded-cap invariant set is W28 §4 Prop. S (Singer, conditional on Conjecture J_j) together with `moment_lp.py`. What is new is the unconditional split-torus input (Thm B) with error polynomial in t and e. TRIED_LOG W26-arith-momentLP (LP with free moments, "tautological") is a different LP and is not repeated. |
| 13 | ROUTE TO PROOF: no | **CONFIRMED** | Structured class only. The bridge "bounded loads ⇒ near-invariance under a large-width, small-index torus subgroup" is unproved, and Thm B (iii) makes it implausible. |

**Notes on claim 3 (Theorem B).**
- (a) The free action λ·(α, β, a⃗) = (λ^{t−s}α, λ^tβ, λa⃗) was checked, and only Πχ_l = 1 survives.
- (b) Normalisation n^{−1}Σ_{c⃗}Σ_{P∈X} was checked.
- (c) Degeneracy (B5) was re-derived. Above ρ = 0, e_P = t−s and ord_P(Z_small) = 1. Above ∞, ord_P(Z) = −1. Swapping one root of A_c at a time (1 ≤ t−s ≤ t−1) gives equal coefficients on each curve, and zero on non-full curves. One full curve gives (t−s)a ≡ ta ≡ 0, so a ≡ 0. This also covers s = t−1, where the place above 0 is unramified.
- (d) Checking e-th powers in the Galois closure X̃ is sufficient, because X̃ ⊇ F̄_p(X).
- (e) The error sum via ν(χ) and Parseval was checked: Σν ≤ eμ_0.
- (f) Theorem B inherits the S_t^k (Goursat) step from W28 K*3, which the W28 review confirmed only at sketch level. The label must say so (REQUIRED).

## Does it fail at q = 27 where it must?

**Yes, but the memo's account of q = 27 is incomplete.**
- The theorem is stated only for primes, so q = 3^r cannot contradict it.
- For the two-graph sets (H_{1,3}) the memo's diagnosis is right: t = 3 < j0(4), and the setting is wild.
- At q = 27 there are other cap-4 sets that the memo does not explain. The reviewer found them by independent CP-SAT and full line counts:
  - S = {y = c x⁵} ∪ {y = −c x⁵} ∪ V (55 points, any c ≠ 0, since all c are torus-equivalent) is a (1..4)-set of PG(2,27), invariant under the full-order group H_{1,5}.
  - The same holds for the H_{2,5} analogue (curves y² = ±c x⁵).
  - Both have the generic law {1: 468, 4: 208}, the same as the two-graph set.
  - The width-minimal representation (1,5) is **tame** in characteristic 3: 3 ∤ 5·4, and Z⁵ + Z⁴ has a simple critical point at Z = 1. So the memo's stated failure mode ("t < j0 and wild") does not apply to it.
- These sets are a q = 27 coincidence, not a char-3 family:
  - At n = 26 the classes of {0,1,5} and {0,1,8} contain Frobenius-twisted representations ({0,2,9}, {0,7,9}; {0,3,5}, {0,3,7}), because 27 ≡ 1 mod 26.
  - At q = 243 the same two-curve sets are **not blocking**:
    - H_{1,5}: generic loads 0..6, with 9680 zero-load generic lines out of 58564.
    - H_{2,5}: generic loads 0..4, with 9680 zero-load generic lines.
  - The H_{1,3} two-graph set stays a (1..4)-set at q = 243.
- Within the theorem's logic, what fails at q = 27 for H_{1,5} is only quantitative: t^j/√q ≫ 1, and p0 is astronomically large. The memo must say this instead of claiming that only H_{1,3}-type groups occur.

## REQUIRED edits

1. **§6 and §7.2 (and the summary):**
   - Delete "the only cyclic torus groups carrying cap-4 sets there contain H_{1,3}-type exponents".
   - Record the q = 27 sets {y = ±c x⁵} ∪ V (H_{1,5}, tame in char 3) and {y² = ±c x⁵} ∪ V (H_{2,5}): 55 points, generic law {1: 468, 4: 208}.
   - Record that they are not blocking at q = 243 (9680 empty generic lines each), so they are a small-q coincidence, explained by Frobenius-twisted representations at n = 26.
   - State the q = 27 failure mode for them: Theorem B is stated for primes, and t^j/√q is not small.
2. **§6(b):** replace "its monodromy is Z/3" by the following. The geometric monodromy of cx³ − αx − β over the line family is AGL(1,3) ≅ S_3. The two curves c = ±1 have the same geometric quadratic resolvent, so the Goursat step of (B3) fails: the covers are wild and their branch data coincide. Their Frobenius signs are opposite because −1 is a non-square (r odd), which gives loads {1, 4} only.
3. **Labels:**
   - Theorem B: "solid, given W28 K*3 (Goursat step reviewed at sketch level)".
   - Theorem D: either add the explicit bound 2g−2+N ≤ (j+4)t^j (so A_j = O(j)), or label D "solid at sketch level".
4. **Attribution:** state that the moment-LP + Bonferroni scheme of Cor. C and Thm D is the W28 §4 Prop. S scheme. Theorem B is the unconditional split-torus analogue of W28 Conjecture J_j, and the certificate replaces W28 `moment_lp.py`. Adjust the novelty sentence accordingly; Theorem B stays "not found in the repo / literature read".
5. **Summary bullet** "|H| ≥ p^{5/6+ε} and t ≥ 4 give cap ≥ 8": add "with t^4 e^3 ≤ p^{1/2−ε} (e.g. t bounded)". The memo body (§5, last line) is correct.
6. Minor: the compute time is given as 40 min in the summary and 45 min in the memo; make them agree.

Nit outside this lead: `novelty_log.md` (first AGY entry) lists Thm 3.1 with "(q odd)". The v2 statement of Thm 3.1 has no parity hypothesis; only Thm 1.2 assumes q odd.

SURVIVES AS ROUTE TO PROOF: no — it proves NO only for split-torus-invariant sets of width t ≥ j0(C) and index e with t^{j0}e^{j0−1} ≤ p^{1/2−ε} (plus the Theorem D regime); invariance forces Poisson statistics, and nothing reduces general (1..C)-sets to this class.
