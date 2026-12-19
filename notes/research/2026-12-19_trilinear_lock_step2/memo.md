# Trilinear lock, second pass: energy, spread regime, step A; non-central classes

Date: 2026-12-19. Status: **no contradiction**. Follows `2026-12-19_cap4_chain` (same notation).
Literature anchor: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217).
TRIED_LOG rows consulted: W66-* (cap-4 chain), W65-theorem-G, W65-golden-false, wave 60 inverse statements.
Novelty wording: "not found in TRIED_LOG" = not found in TRIED_LOG, BARRIERS_INDEX or the literature read.
Labels as in the previous memo. Unless stated, proofs were written and checked once by their author only
(no independent review yet); external theorems cited from memory are marked "to check".

Notation: F(a,r,b) = ψ(det(a,r,b)) on three families A, ℛ, ℬ of n ≍ p lines of PG(2,p), ψ a nontrivial
multiplicative character; μ the six-point invariant of `2026-12-19_cap4_chain` §7; K = maximal concurrence;
J = number of lines carrying a family; N = field size.

## 1. Energy reduction

- **SKETCH** (ENERGY) of the previous memo is stronger than IT: R − 1 = Σ_{m≠0} Box_m²/Box_0², and it is FALSE
  as stated (rich line + √p × √p grid gives R ≥ c·p^{1/2}). Already recorded in the corrected previous memo.
- **SKETCH** (ENERGY*) (value v = 1 removed) + a co-conic count bound implies IT for all characters at once.
  (ENERGY*) is open.

## 2. Bounds by line support (any finite field)

- **SKETCH (self-audited: 58 exact cases over F_13, F_31, F_25, F_49, Baer, degenerate families, 0 violation)**
  W′: ‖ψ(det)‖⁸_□ ≤ 41J²/N + 54K/n when n, |ℬ| ≥ N, for every nontrivial ψ (quadratic included) and K = o(n).
  The short form with 36J²/N is FALSE when |ℬ| < N (F_25, 18 points).
- **SKETCH** The exponent J ≤ p^{1/3} (unconditional) is lost in one counting step (maximum used instead of
  mean); with a co-conic count CC ≤ p^δ it extends to J ≤ p^{1/2−ε}. On cap-4 witnesses (p = 7, 11) CC = 0.17–0.67.
- Baer subplanes break every such bound exactly at J = √N, so 1/2 is optimal without primality.

## 3. Reduction to the spread regime

**SKETCH (self-audited)** M2: IT reduces to families with < p^{1/2+ε} elements on every line and concurrence
< 3p^{1/2+ε}, with error O(p^{−ε/4} + (K/p)^{1/8}) (needs IT uniformly for sizes ≥ θp). Optimal without
primality: Baer is spread (K = √N + 1). Not found in TRIED_LOG.

## 4. Spread regime: dichotomy and step A

- **FALSE** "Energy excess ⇒ μ concentrates on a multiplicative subgroup" (multiplicative Fejér-type
  counterexample). An earlier numerical "subgroup excess" at p = 193 was an artefact (it came from characters of
  order 2–4).
- **SKETCH** Set version: either one character has a large box norm, or μ falls with probability ≥ η/8C₀ in a small
  set S; and Pr[μ ∈ S] ≤ (|S|k_ℬ + 2T_ℬ)/|ℬ| + 4K/n (fibres of the pencil map are conics of the pencil). So the
  concentration branch forces all three families to be conic-rich; Baer is exactly there.
- **SKETCH** Step A1–A3: concentration ⇒ in a θ/2 share of viewpoint pairs (b,b′), the coordinate of ar ∩ bb′ is
  rank one modulo H up to a twist α(a)β(r); the twist is exactly the Steiner conics through b, b′; untwisted case ⇒
  |H| ≥ θp^{1/2−ε}/3 and grids for ≳ p^{1/2−ε} directions (Baer threshold).
- **SKETCH, modulo Stevens–de Zeeuw (2017, to check)** A4: the untwisted case is excluded when
  |H| ≥ cθ^{11/7}p^{4/7}; primality enters through the characteristic condition of that theorem.
  **Gap:** p^{4/7} ≤ |H| ≤ p^{1−δ}. Exact reduction: a bound m^α k^{−β} on k-rich lines gives h ≥ p^{1−(α−2)/(β−2)},
  so closing the gap by incidences needs a near-optimal Szemerédi–Trotter over F_p (open). Rédei–Megyesi–Szőnyi
  directions close only θ = 1. The hypothesis that would close it, a coset version (DIR_H) of the direction
  statement, is open (Paley sums at scale √p).
- **Open** A5 (twisted case). Tao's expanding-polynomials theorem (to check) does not apply: the Steiner twist is
  its multiplicative exception, the complexity is unbounded, and it also holds over F_{q²}.
- **NUMERICAL** p = 61, 97, 193: tori, intervals and random spread families stay at the random level (directions
  ≤ 4.6× expected); Baer over F_121 saturates (10.2×).

## 5. Non-central classes (single colour, N ≡ 2 mod 3)

- **SKETCH** Lemma Z: P(N ≥ 5) ≤ (d − 2)²/2 (discriminant + Bézout on rad(ψ_m) from Theorem G, repeated factors
  handled). LP minimum d: 2.6110 → 2.6180 = (3 + √5)/2. A weighted version gives 2.6665 but stays conditional.
- **NUMERICAL** The missing inequality is P(N ≥ 5) < c(d − 2)² with c < 0.278 (c < 1/4 suffices). Barrier: grids
  of subgroups H_a × H_{2a} give irreducible non-invariant forms with ratio → 1/2, so 1/2 is optimal for any proof
  using only jets of P0.
- **PROVED** A line is a solution iff R ∈ (ℓ, det(u,w)); off Z5 at most 2 solution lines pass; on Z5 their directions
  are roots of a quintic. Incidence/double counting gives at best |Z5| ≤ j² (Szemerédi–Trotter constant > 0.278
  even over ℝ). The missing ingredient is the double covering of F_p² by solution lines, i.e. the original problem.
- **NUMERICAL** No test configuration reaches D/j ≥ 3; forcing ≥ 5 solution lines per point gives ratio 0.056–0.062.
- At d = 3 Theorem G lemmas 2 and 4 are lost; the survivor law (2: 13/18, 5: 2/9, 8: 1/18) is not realised at p = 7
  (all 18 non-central sets there have two colours).

## Summary

The central-class lock is reduced to two statements: (DIR_H) for p^{4/7} ≤ |H| ≤ p^{1−δ} and the twisted case A5.
Non-central classes stay at D ≥ 2.618p; the remaining inequality needs the global double covering.
