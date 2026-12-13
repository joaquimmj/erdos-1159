# Review of W60-torus-note (note.md, memo.md)

Reviewer: adversarial review, 13 Dec 2026. Budget: one core, nice 19, about 25 min. The reviewer's own code is in a
scratch directory, not committed. It is summarised below and is independent of `scripts/`.

## Independent checks run

1. **j0 certificate (all C = 4..14), own checker.** It reads `out/j0_certificate_C*.json` and does the following:
   - Converts each F to falling-factorial coefficients by Stirling numbers of the second kind. This is a third method;
     the note's scripts use direct Stirling numbers and Newton differences.
   - Checks that each F has degree ≤ j0 and that F(x) ≥ 0 for x = 1..C.
   - Checks that the cells are contiguous, covering [1, C] and [1/2, C].
   - Computes the exact maximum of g_F on each cell from the real roots of g_F′ (sympy). Every maximum is < 0.
   - Recomputes κ, P1 and ξ with the true margins.
   - Checks every witness law exactly.

   Result: everything verified. My κ, P1 and ξ agree with `out/j0_certificate.txt`; mine are slightly better because
   they use the true margins. I also solved C = 4 symbolically: the law with three Poisson factorial moments is
   unique (p2 ≥ 0 forces μ ≥ 2 and p3 ≥ 0 forces μ ≤ 2), which confirms the §11 remark.
2. **q = 9, 27, 243 and p = 31, 37, own field code** (different primitive-polynomial search, brute-force line loads).
   Every number in the §11 table matches:
   - q = 9: H13 and H25 leave 16 lines empty; H15 is blocking with maximum load 9.
   - q = 27: all three sets have 55 points and generic loads {1: 468, 4: 208}; M = 1.923, 3.692, 7.385, 7.385.
   - q = 243: H13 has generic loads {1: 39204, 4: 19360} and all loads in {1, 2, 3, 4}; H15 and H25 leave 9680
     lines empty.
   - p = 31: 120, 180 and 60 empty lines. p = 37: 144, 144 and 72.
3. **Theorem B, small-prime sanity check, own code.** p = 211, thin profiles (one class per curve, 2e curves, μ = 2),
   (s,t) ∈ {(1,4),(2,5),(1,3)}, e ∈ {1,2,3,5}.
   - For j ≤ t, |M_j/μ^j − 1| ≤ 0.19.
   - The normalised error √p·err/t^j ≤ 0.012, consistent with the note's ≤ 0.034.
4. **AGY metadata.** The arXiv abstract page confirms v2 (30 Sep 2026) and Des. Codes Cryptogr. 94 (2026), no. 10,
   Paper 217. The theorem statements were not re-read beyond what the earlier reviews recorded.
5. **Proofs re-derived line by line:** Prop. A, M1 (steps 1–6, including the identities
   ρ^s = κ^{−u}γ^{u′−v′}, σ^s = κγ, the critical values (s/t)Z′^{t−s}, the Newton-polygon gap 1/t and the lowest
   terms), M2, W1–W4, N, C, B, B♭, Corollary C, D, H, R and R*.

## Per-claim verdicts

| claim | verdict | notes |
|---|---|---|
| Prop. A (A1–A3) | **CORRECT** | A3: the least width can be ≥ p, so the representation then lies outside every theorem (harmless; say so). |
| Lemma M1 | **CORRECT** | Descent: ρ = cσ_0^{u′−v′} ∈ L(σ) and L(σ) = L_σ, so N_κ(σ) = M and the S_t action transfers. The simplification is valid. |
| Lemma M2 | **CORRECT** | Goursat via the transposition inertia at the distinct γ*_κ. The inertia order s(t−s) over 0 is the lcm of the factor orders. |
| Lemma W (W1–W4) | **CORRECT** for p > t | W1 justifies tameness by "inertia orders divide \|S_t^k\|, prime to p". That holds only for p > t. It is fine for the theorems, but wrong as written for the F_q remark (see E3). |
| Lemma N | **CORRECT** | The A-set exchange argument and the degenerate case at j = 2t are right. The numerics confirm the degeneracy is real. |
| Theorem B | **CORRECT** | Parseval/Cauchy–Schwarz gives Σ_ψ ν ≤ eμ. Constant 5: (j+4)t^j(1+e^{j−1})·2/√p + 1/(p−1) ≤ 5(j+4)t^je^{j−1}/√p. |
| Lemma C, Theorem B♭, Remark (iv) | **CORRECT** | The constant 12 in (iv) checks out: 6τ² + 4√e τ³ + eτ⁴ + 1 ≤ 12e^{1+2a} for τ ≤ e^{a/2}. |
| Prop. J (j0 = 4,4,4,4,6,6,6,6,8,8,8) | **CORRECT (independently re-certified)** | — |
| κ(C), P1(C), ξ(C) table | **MINOR ERROR** | The note says κ is "rounded down", but six of the eleven printed κ are rounded **up** (E1). |
| Corollary C (explicit), C♭, ε-form | **CORRECT**, once E1 is fixed | — |
| Theorem D (p ≥ ℯ^80) | **CORRECT** | Bonferroni identity, tail bound, 6.80 < 7.92 at L = 80 and J ≤ 9C all re-checked. The D♭ proof is one line. With constant 10 the log term at L = 80 is 7.50 < 7.92, so it still holds; the note should say so. |
| Lemmas H, R; Theorem R* (explicit δ) | **CORRECT** | ν(0) < 1.01ξ, the two m/4 terms and p − 1 > 4Ψ′/m from p ≥ 2P1 all re-checked. δ = ξ/(C(C+1)) gives δ(4) = 1.55e−3, δ(7) = 2.86e−4, δ(14) = 8.6e−6. η* = ξ/(2C(C+1)) gives 7.7e−4 and 1.4e−4. |
| §11 exact counts | **CONFIRMED** (independent code) | — |
| "(1..4)-set for every odd r" (abstract, §11) | **TRUE, but the note's support is data at r = 3, 5 only** | A short proof exists (E2). |
| Representation widths 11 / 83 (H_{1,3}), 8 / 56 (H_{2,5}) | data, consistent with `out/representations.txt` | Not re-enumerated. |
| Fails at q = 27 where it must | **YES** | H_{1,3}: p = t, so M1 step 2 loses the finite branch point. H_{2,5}: wild. H_{1,5}: tame, but the bound is vacuous (842). No theorem is claimed for F_q. |
| Novelty vs AGY | **ACCEPTABLE** | Bounded e and t, and t bounded with fixed fill fraction, are correctly ceded to AGY Thm 3.1 (through its proof, for the vertices). The only new content is e → ∞ with unboundedly many curves met, or t → ∞, plus explicit constants. AGY has no torus or moment statements. The theorems repeat W59 (logged); only the constants and the rewrite are new, and the memo says so. |
| "S2-AI ⟺ NO_C for p large", route to proof: no | **AGREE** | Matches BARRIERS_INDEX and the W59-S2 review edit 7. Theorem R* supplies only S1 for the torus class; the bridge is a reformulation of NO_C. |

## REQUIRED edits

- **E1 (κ rounding; the stated constant is false as printed).** §7 says κ is "rounded down", yet these printed values
  are larger than the exact ones:

  | C | printed | exact (≥) | use |
  |---|---|---|---|
  | 4 | 1.21e−3 | 1.2086e−3 | 1.20e−3 |
  | 5 | 6.63e−4 | 6.6291e−4 | 6.62e−4 |
  | 7 | 6.88e−5 | 6.8766e−5 | 6.87e−5 |
  | 11 | 4.74e−7 | 4.7358e−7 | 4.73e−7 |
  | 13 | 2.09e−6 | 2.0891e−6 | 2.08e−6 |
  | 14 | 6.25e−7 | 6.2484e−7 | 6.24e−7 |

  Corollary C uses κ ≤ min m/(2Ψ), so the window must use floored values. Apply the same fix to the memo
  (κ(4) = 1.21e−3 → 1.20e−3) and to the TRIED_LOG draft. The p ≥ 4.5·10^10 example becomes p ≥ 4.55·10^10.
- **E2 ("every odd r" needs a proof, not data).** Add this proof to §11 (or restrict the claim to r = 3, 5).
  - Generic lines: for y = αx + β with αβ ≠ 0, the map x ↦ cx³ − αx is F_3-linear. Its kernel is nontrivial iff
    α/c is a square, so cx³ − αx = β has 0 or 3 roots when α/c is a square and exactly 1 root otherwise. For r odd,
    −1 is a non-square, so exactly one of α, −α is a square, and the generic load is 1 or 4.
  - Lines through a vertex: y = αx and x = x₀ give load 3, and y = β gives 3, since cubing is bijective.
  - The sides have load 2.

  Then label the claim solid. Also give a source for "c(PG(2,3^r)) = 4 for r ≥ 2". For even r the H_{1,3} set does
  not apply, and the lower bound c ≥ 4 needs a citation.
- **E3 (tameness wording, which the §4 Remark relies on).**
  - In W1, replace "inertia orders divide |S_t^k|, prime to p" with "inertia groups are cyclic of orders 2, s(t−s) and
    t (M1, M2), prime to p".
  - In M1 step 2, replace "all indices are < p" with "prime to p".
  - Otherwise the F_q Remark ("verbatim when p ∤ st(t−s)") is false as written when p < t.
  - Also rephrase the abstract's "primality is used exactly once, in Lemma M1". p > t (or p ∤ st(t−s)) is also used
    for tameness in W1 and in the hypotheses of B, C and D.

## Nits

- Theorem D♭: write out the 20.2ℯ constant (7.50 < 7.92 at L = 80).
- C♭: |H| ≥ (p−1)p^{−1/3}(12t⁴/κ)^{2/3} is the exact form.
- Prop. A3: say that a least width ≥ p falls outside all theorems.
- Memo AGY check: add the arXiv metadata confirmed here.

## Assessment

Every mathematical claim survived re-derivation and independent computation. The only defects are E1 (rounding
direction of a proved constant) and E3 (a wording slip that matters only for the sketch extension), plus missing proof
support for an abstract claim that is true (E2). The note is a correct restricted-class result. It reduces nothing
about general (1..C)-sets: the bridge S2-AI is equivalent to NO_C, and the class is excluded by Poisson statistics,
like random sets. The argument fails at q = 27 exactly where it must (M1 step 2 for H_{1,3}).

SURVIVES AS ROUTE TO PROOF: no — the results are correct (after E1–E3) but apply only to split-torus-invariant or near-invariant sets. The bridge from general (1..C)-sets (S2-AI) is provably equivalent to NO_C, so nothing here bounds c(PG(2,p)).
