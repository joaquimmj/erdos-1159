# Review: W29-conjJ-lit (adversarial)

Reviewer date: 2026-12-12. Scope: `memo.md`, `scripts/`, `data/`. Independent code was kept outside the repository and is
not committed. It uses its own field model: a random irreducible cubic, a random primitive element (not x), and
projective normalisation by the first nonzero coordinate. Line profiles come from a direct count on the coordinate line
{a = 0}, and 40 random lines u·x = 0 were checked to be cyclic shifts of it. The Gaussian periods use the trace of the
multiplication matrix. The LP is my own (scipy/HiGHS). Compute: about 6 CPU-min, nice 19, one core.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Weil is vacuous: main term q/m² ≍ p, error √q = p^{3/2}; nontrivial only for m < p^{3/4}, which is already excluded by λ > C | CONFIRMED (arithmetic; needs p > C⁴, which holds for large p) |
| 2 | Jacobi-sum equidistribution (LZZ 1305.3405, Xi 1809.04286, Lu–Zheng 2005.14358, Rojas-León 2207.12439) needs \|X\|\|Y\|/q → ∞ or \|X\| ≥ q^{1/2+ε}; ours is m ≍ q^{1/3} | CONFIRMED against the abstracts (Xi's abstract quotes LZZ's condition as \|X\|\|Y\| > q log² q). "No rate against twists" is a reading of the abstracts only, and is labelled that way |
| 3 | FFK 2109.11961 v6: tori of dimension ≥ 2 "is however not yet known" | CONFIRMED verbatim (`equidistribution.tex`, Remark rm-horizontal (2), horizontal / p → ∞ setting) |
| 4 | (D4) T = R_{F_{p³}/F_p}G_m/G_m has no proper F_p-subtori | CONFIRMED. The character lattice is Z[C3]/(1+σ+σ²) ≅ Z[ζ3], which is Q-irreducible. T(F_p) = F_{p³}^*/F_p^* by Hilbert 90 |
| 5 | Uniform cyclotomy is inapplicable: ord_m p = 3 | CONFIRMED (gcd(p−1, N) \| 3, so p ≢ 1 mod m for m > 3) |
| 6 | HJP 2406.16805: Δ(C_k^e, C_0^e) = ∪_{j∈S_k∖{0,k}} C_j^e, with orders ε \| e obtained by summing; W28 Identity 4.1 "known in substance" | CONFIRMED from the TeX (Lemma for n = 3, Theorem GeneralCycTheorem). The "known in substance" wording is fair |
| 7 | (D1) η_γ = pL(γ) − d | CONFIRMED independently: max error 5e−12 and 6e−12 at (67,31) and (79,43), using the trace from the multiplication matrix |
| 8 | (D2) g(χ) = p·Σ_{ℓ0}χ, so \|L̂\|² = p | CONFIRMED (derivation, and max \|\|L̂\|²−p\| < 3e−13 at all four (p,m)) |
| 9 | W28 Identity 4.1 (C_3 = cyclotomic numbers with log(1−x)) | CONFIRMED independently: 0/870 and 0/1722 generic mismatches, counted over all x ∈ F_{p³} |
| 10 | Σ_h dev(h)² = (m−1)(m−2)p³/m² exactly | CONFIRMED (Parseval on Z_m²; generic frequencies give \|L̂\|⁶ = p³). Independent values agree to all printed digits at (67,31), (79,43), (211,111), (373,147) |
| 11 | max\|dev\|/mean = 0.137, 0.175, 0.250, 0.086 | CONFIRMED (0.1374, 0.1746, 0.2503, 0.0861) |
| 12 | J_3 fails on at most a fraction O(λ²/(ε²p)) of patterns | CONFIRMED (Chebyshev) |
| 13 | "W28's std/√mean = 0.92–0.99 IS this identity" | PARTLY WRONG, conclusion stands. See R3 |
| 14 | §3.4: "every nontrivial Gaussian period already has modulus exactly ≍ √q" | WRONG. See R1 |
| 15 | (M3) Σ_{χ,η∈X_m} χ(α)η(β)J(χ,η) = o(m²p) | WRONG AS WRITTEN (the trivial pair is included). See R2 |
| 16 | LP: upper bounds "never exclude"; lower bounds only at j = C+1 (j = 4 for C = 4) | REPRODUCED with independent code (C = 4..12). The upper-side wording overstates. See R4 |
| 17 | Sizes: trivial m²√q, saving q^{1/6}; random phases m√q | CONFIRMED |
| 18 | Stepanov \|H∩(H+a)\| ≪ \|H\|^{2/3} gives p^{4/3} against a true ≍ p | CONFIRMED as arithmetic. The bound is for prime fields ([recalled]), so it does not even apply in F_{p³}. Say so |
| 19 | Mean-square identity, (D1) and (D4) are "not found in the repo" | CONFIRMED by grep. W25 S2/S4 have the global second moment and the third central moment, not the two-variable Parseval over patterns. These are elementary, so claim nothing beyond "not in repo" (the memo already does this) |
| 20 | Hygiene | OK. Logs mark the 429 failures (about 24 query headers). Labels are present. Scripts are deterministic. No other file was touched |

## REQUIRED edits

- **R1 (§3.4, false statement).** Replace "Every nontrivial Gaussian period already has modulus exactly ≍ √q (by D1 and
  D2)" with the correct statement:
  - By D1, |η_γ| = |pL(γ) − d| ≤ max(d, p·max L − d) ≍ p = q^{1/3}, far below √q. Measured: max|η| = 188 at (67,31)
    and 248 at (79,43), against √q = 548 and 702.
  - It is the Gauss sums g(χ) that have modulus exactly √q.
  - Subgroup-sum bounds of the form |H|q^{−δ} are therefore much weaker than what D1 already gives.
  - A pointwise bound on η_γ is equivalent to a one-sided bound on loads, so §4.2 applies to it.
- **R2 ((M3) in §0, §5 and the TRIED_LOG draft).** As written, the sum includes χ = η = 1, and J(1,1) = q − 2 ≍ λ²·m²p.
  The sum is therefore ≈ q, not o(m²p). Restrict it to generic pairs (χ, η, χη all nontrivial), or write
  "= q + o(m²p)". Pairs with exactly one trivial character contribute O(m) in total. Also note that "χ|F_p^* = 1" is
  automatic, since m | N.
- **R3 (§0(a), §4.1, §6, TRIED_LOG).** The identity fixes the RMS of dev over all m² patterns at (1+O(1/p))√mean. My
  measured ratio is 1.0000–1.0001. W28's statistic is taken over generic patterns only, and it is bounded above by this
  forced value:
  - independent values 0.916, 0.960, 0.943, 0.981 at the four (p,m);
  - the gap is the 4–16% of Σdev² that sits on the ≈ 3m degenerate patterns.

  Reword "is this identity" to "is bounded by, and asymptotically forced by, this identity". Add that W28's
  random-phase comparison is forced by the same identity, because it uses the same |L̂|. "Not evidence" stands.
- **R4 (§0(b), §4.2, TRIED_LOG).** "Upper bounds never exclude" holds only in the sense "never exclude the whole μ-grid".
  The j = 3 upper bound does cut μ < 2. For C = 5 the two-moment range [1.38, 3.63] shrinks to [1.99, 3.63], and C = 8
  and 12 are similar. Upper bounds for j ≥ 4 add nothing on the grid. Because μ = kλ is chosen by the adversary, the
  conclusion (two-sided asymptotics are needed) stands. State the cut explicitly.
- **R5 (TRIED_LOG draft).** Make "O(1/(ε²p))" consistent with the memo's O(λ²/(ε²p)), or add "λ ≤ C".
- **R6 (§3.4).** Add that the Heath-Brown–Konyagin / Stepanov bound is a prime-field result. In F_{p³}, with H ⊇ F_p^*,
  it is not available at all, so the p^{4/3} comparison is only illustrative.

Optional: add to §4.1 that max_h |C_3 − (p+1)_3/m²|/p = 0.67, 0.61, 0.92, 0.56 at the four points. The data shows no
visible decay toward o(p) at these sizes. It neither supports nor refutes J_3, and it agrees with the memo's position.

## Final

GO for commit after R1–R5 (R6 recommended). The edits are to wording and statements. No numbers change, and the
headline conclusion is unaffected: no literature result proves Conjecture J, and (M3)/(M4), stated correctly, are open
thin-family equidistribution problems for Jacobi sums.

SURVIVES AS ROUTE TO PROOF: no
