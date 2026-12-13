# Review of W60-torus-narrow (memo.md)

Reviewer date: 13 December 2026. Budget: one core, nice 19, about 15 CPU-minutes. The independent scripts are in
`review_scripts/`. They share no code with `scripts/`.
- `nu_check.py`, `conv.py`: exact generic-load laws compared with the coupled model ν and with the uncoupled model.
- `char3.py`: own GF(3^r) arithmetic; the (1,5) pair at q = 27, 243, 729, 2187.

## Verdict

**CONFIRMED with required edits.** Every proof labelled "solid" was re-derived and holds: Lemma N∞, Theorem B∞,
Lemma Z, Theorems G, G′ and G_rob. The inputs are Lemmas M1, M2 and W of deepen.md (independently re-proved in
W60-monodromy-check) and Lemma R.

One part of §7 is **refuted**: the explanation of the characteristic-3 failure for t = 5. The memo says "char > t"
is needed, that "the inertia is wild" for t = 5, and that the model fails "even asymptotically". All three
statements are wrong.
- The correct condition is char ∤ s·t·(t−s), proved in W60-monodromy-check §5.3.
- For (1,5) in characteristic 3, every inertia order (2, 4, 5) is prime to 3, so the cover is tame and the monodromy
  is S_5².
- The q = 27 and q = 243 failures of the (1,5) pair happen only because q is far below p0, where the error terms are
  vacuous.

The core claims are untouched. ROUTE TO PROOF: no, as the memo itself says.

## Per-claim verdicts

| claim | verdict | notes |
|---|---|---|
| Lemma N∞ | **CONFIRMED** | See note 1. |
| Model ν (Def. 2) | **CONFIRMED** | See note 2. |
| Theorem B∞ | **CONFIRMED** | See note 3. |
| Lemma Z | **CONFIRMED** | See note 4. |
| Bonferroni identity | **CONFIRMED** | Σ_{i≤J}(−1)^i C(L,i) = (−1)^J C(L−1,J) for L ≥ 1. It is 0 for 1 ≤ L ≤ J; for J even it is ≥ 1_{L=0}. |
| Theorem G | **CONFIRMED** | See note 5. |
| Theorem G′ | **CONFIRMED** | See note 6. |
| Theorem G_rob | **CONFIRMED** | See note 7. |
| T (§6) | **CONFIRMED (arithmetic); wording edit** | See note 8. |
| D (§5) | **CONFIRMED (data); nit** | See note 9. |
| Q (§7), t = 3 rows | **CONFIRMED** | Here char = t, M1 fails, and there is no finite branch point (as in monodromy-check). The argument correctly does not pass q = 27. |
| Q (§7), t = 5 rows and the "char > t" statements | **REFUTED** | See note 10. |
| AGY comparison | **CONFIRMED with edit** | See note 11. |
| Chain (§8) | **CONFIRMED** | See note 12. |

### Notes to the table

1. **Lemma N∞.**
   - "Only if": the valuation argument at places over γ = 0 never uses j ≤ 2t; it was re-derived here.
     ord_P(F) ≡ Σ_{A(P)} m_l. One exchange within a curve gives (i) and (ii). Then tΣa ≡ 0 and sΣa ≡ 0 give (iii).
   - "If": Vieta.
   - Consistency check: the γ-sum of a degenerate term carries χ(γ^{u′Σa}). We have gcd(u′, t) = 1 because
     u′(t−s) − v′t = 1. So u′Σa ≡ 0 together with tΣa ≡ 0 is equivalent to Σa ≡ 0. The r-uniform model therefore
     gives the same constraint (r is the class of (−1)^{t+1}β, and β is uniform over generic lines).
   - Corroborated by the monodromy-check brute force (no extra degenerate patterns at j = 2t+1) and by the memo's
     j = 6 check.
2. **Model ν.**
   - The interpretation of r is correct: the product of the roots on λ·ℓ_0(γ) is λ^t(−1)^{t+1}γ^{u′}/κ^v, whose class
     is [(−1)^{t+1}β] − v[κ].
   - The model moment formula was re-derived. The expected number of ordered j_κ-tuples of fixed points is 1. Any
     t−1 coordinates of a hyperplane-uniform vector are iid uniform.
3. **Theorem B∞.**
   - Parseval/Cauchy–Schwarz gives Σ_ψ|B̂_κ(ψ)| ≤ √(eβ_κ) ≤ eβ_κ. This does not depend on j.
   - Degenerate terms are the constant times T_0 (W4). Non-degenerate terms are bounded by W5.
   - Independent numerics, t = 2, e = 3, nine aligned one-class curves, μ = 3, p = 601, 1201, 3001, 6007:
     - TV(exact, ν) = 0.044, 0.027, 0.021, 0.014.
     - P(0) = 0.071 to 0.081 against ν(0) = 0.082 (uncoupled model: 0.054).
     - M_5..M_7 fluctuate ±40 % around ν, against the uncoupled values 218/591/1535. This is inside the (vacuous at
       these p) error bound.
   - Also checked at t = 3, e = 2, 3 (p = 1201): TV 0.023.
4. **Lemma Z.**
   - P(Y_κ = 0 | r) ≥ max(d_t, 1 − β_κ). The chord/concavity step is correct.
   - κ_t = ln(1/d_t)/(1−d_t) is decreasing in d_t, and min_t d_t = d_3 = 1/3, so κ_t ≤ κ_3 = 1.648. Values
     recomputed: κ_4 = 1.569, κ_5 = 1.584, κ_6 = 1.582.
5. **Theorem G.**
   - Side orbits have ≥ (p−1)/(et) points. Generic lines avoid the vertices. μ ≤ C′.
   - p0 recomputed for t = 2, C = 4, e = 1: the right side of (G) gives √p > 2.8·10⁶, so p > 10^{12.9}. ✓
   - Nit: §0 writes C′ = C(1 + 2/p) and §4 writes C(p−1)/(p−2). This is harmless (the first is larger for p ≥ 4) but
     should be unified.
6. **Theorem G′.** Each inequality was re-done:
   - te > p^{1/5} makes the first term < 1;
   - J ≤ C+1;
   - (C+1)log(te log p) ≤ (2/5)log p + log log p;
   - κC′ = o(log p).
7. **Theorem G_rob.**
   - Lemma R (b) caps every line, including the sides, at C, so A ∩ sides ⊂ V.
   - For a law on {0..C} with J ≥ C even, the Bonferroni sum equals P(0) exactly.
   - η(4) recomputed: 3.9·10⁻⁵ (t = 2), 1.4·10⁻⁵ (t = 3).
8. **T (§6).**
   - Recomputed: (2/3)δ₁ + (1/3)δ₄ has (2, 4, 8). The law (1/3, 0, 1/4, 1/3, 0, 0, 1/12) has (3, 9, 27, 78, 210, 420).
     Three iid S_3-fixed-point counts give M_6 = 720·17/24 = 510.
   - For whole curves the energy term is exact (B̂(χ^a) = 0 for a ≠ 0), so the band in deepen.md's j ≤ 6 LP was
     indeed loose at this point.
   - "The q = 27 law" is inaccurate. The q = 27 law is (468, 208)/676 with M_1 = 1.923, not (2/3, 1/3). The memo should
     say "the q → ∞ limit of the char-3 {1,4} laws".
9. **D (§5).** Out files checked: TV(act, ν) ranges over 0.0018–0.0289. However, H_{2,3} is conjugate to H_{1,3}:
   (1,3,0) → (−2,0,−3) → (−2,−3,0) → (2,3,0) under a coordinate permutation and a ↦ a^{−1}. So the (2,3) runs are not
   a separate width class. The coset_aligned rows for (1,3) and (2,3) are identical to four digits. "60 runs" overstates
   the independent coverage.
10. **Q (§7), refuted part.**
    - Theory: W60-monodromy-check §5.3 proves M1, M2, W, N and Theorem B over F_q whenever char ∤ st(t−s). For (1,5)
      in characteristic 3 this holds (3 ∤ 1·5·4). The covers are tame: ramification indices 2, 4 and 5 over the
      critical value, 0 and ∞ respectively, all prime to 3. Monodromy-check measured S_5² with TV decaying like q^{−1/2}.
    - Independent data (`review_scripts/char3.py`), y = ±x⁵:
      - q = 27: P0 = 0, loads {1, 4};
      - q = 243: P0 = 0.165;
      - q = 729: P0 = 0.157, M_3 = 8.04;
      - q = 2187: P0 = 0.115, M_3 = 8.57, M_4 = 20.6 (model ν(0) = 0.134, M_3 = 8, M_4 = 16).
    - At these q the B∞ error for j = 4 is about 5·8·5⁴·2⁴/√q ≫ 1, so these numbers say nothing about the asymptotic
      law. The memo's statement "with t > char the S_t model is not the right one even asymptotically" has no support
      and contradicts a solid sibling result.
11. **AGY comparison.**
    - For bounded e and t the number of curves met is ≤ eC′ = O(1). This is AGY's class: Thm 1.2 for conics, Thm 1.3
      and Thm 3.1 for cubics (char > 3).
    - So the e = 1 and e = 10 entries of the p0 table are effective constants for configurations AGY already exclude.
      They are not new exclusions. The memo says this in its AGY section, but the lead summary presents
      "p0 = 10^{12.9} for t = 2, e = 1" as a headline result.
    - New content: e → ∞ (curves met ≫ log p), effectivity, and the uniformity of G′ for te = p^{o(1)}.
    - No repeat found in TRIED_LOG or BARRIERS_INDEX (grep for root-product, hyperplane, even Bonferroni). The arXiv
      abstract fetched here matches the recorded scope (unions of curves, lower bounds on the number of curves).
      Theorem numbering could not be re-checked from the abstract page.
12. **Chain (§8).** The S1 class is enlarged as stated. The S2 conjecture (equivalent to NO_C via Lemma R + R2) is
    untouched, as the memo says. No inverse statement is claimed. G_rob is an S1-type statement, not an inverse
    statement, so it is not equivalent to NO_C.

## REQUIRED edits

1. **§7, §8 (last bullet), table row Q, TRIED_LOG draft, lead summary.**
   - Replace "char > t" with "char ∤ st(t−s)", citing W60-monodromy-check §5.3.
   - Delete "For t = 5 > char 3 the inertia is wild as well".
   - Delete "with t > char the S_t model is not the right one even asymptotically".
   - Replace "over F_{3^r} it applies only to t = 2" with "over F_{3^r} it applies to (s,t) with 3 ∤ st(t−s), e.g.
     (1,2), (1,5), (2,7). For (1,5) the q = 27/243 failure is a pre-asymptotic effect (q ≪ p0), not a failing lemma."
   - The q = 27 failing step stays Lemma M1/M2 for the t = 3 sets only.
2. **§6 and lead summary.** "the q = 27 law" → "the q → ∞ limit of the char-3 {1,4} laws (q = 27 itself has
   (0.692, 0.308), M_1 = 1.923)".
3. **Lead summary and §0 row G.**
   - Mark the bounded-e entries of the p0 table (e = 1, 10) as AGY's class (effective constants only). The new content
     is e → ∞.
   - "Theorem F is stronger for C ≤ 7" → "for C = 5..7 (same window at C = 4)".
4. **§5 / TRIED_LOG.** Note that (2,3) is conjugate to (1,3) (coordinate permutation and inversion). The (2,3) runs
   are not an independent width class.
5. **§0 / §4.** Unify the definition of C′.
6. **Proof of B∞, step (1).** Add one line: the true γ-average imposes u′Σa ≡ 0, which together with tΣa ≡ 0 is
   equivalent to Σa ≡ 0 since gcd(u′, t) = 1. This justifies the uniform r.

SURVIVES AS ROUTE TO PROOF: no — the results are correct restricted-class (S1) statements. Invariant sets are excluded
by the same zero-mass mechanism that excludes random sets (ν(0) ≥ ℯ^{−1.65μ}). Nothing reduces general (1..C)-sets to
this class: the S2 step is equivalent to NO_C, and the |H| ≤ p^{5/6} range is untouched.
