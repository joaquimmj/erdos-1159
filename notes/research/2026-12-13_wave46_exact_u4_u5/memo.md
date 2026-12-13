# Wave 46: exact U⁴ / U⁵ of the dual load on the 3^r family and on prime witnesses (R1 of W44-dual-gowers)

Status: research memo, reviewed (review.md; deepening in deepen.md, reviewed in review_deepen.md); GO as a solid negative (barrier) result, NO-GO as a route: Theorem A (verified step by step) refutes the field-agnostic fixed-d T1 in every order on the q = 3^r (1..4) family; it says nothing about a prime-only T1, which the prime data at |G| ≤ 961 cannot test. The remark "bounded algebraic degree ⇒ uniform" was FALSE (counterexample: additive M) and is corrected. Required edits E1–E7 applied.

TRIED_LOG id: **W46-exact-u4-u5**. Direction: NO (testing a proposed field-agnostic input). R1 settled, negatively for the route: the **field-agnostic** fixed-d T1 is refuted on the 3^r YES family for every d. This is a theorem (Thm A, §3), confirmed by exact numbers at q = 243 and 2187 (N₄(243) and the q = 2187 phase counts not independently re-checked in review). Route to proof: **no**.

## 0. Summary

Setting (as in W44). S ⊂ PG(2, q). The dual load is h(m, b) = |S ∩ {y = mx + b}| on G = F_q² (non-vertical lines; plus 1 if the point at infinity of slope m is in S). Put f = h − E h, v = E f², and

  N_d = |G|·‖f‖_{U^d}^{2^d} / v^{2^{d−1}},  ρ_d = ‖f‖_{U^d}/‖f‖₂ = (N_d/|G|)^{2^{−d}}.

T1 (W44) says: for some fixed d and δ(C) > 0, every (1..C)-set at the centre has ρ_d ≥ δ. R1 (W44 review) asked whether ρ_4 also decays on the YES family. W44 had shown this only for d = 3.

Results, with labels:

1. **Exact numbers on the two-graph family** S = {(x, ±x³)} ∪ {V∞} at q = 3^r. These are FFT-exact and orbit-reduced under the 2r(q − 1)-element linear symmetry group of f, with no sampling (§2):

   | q | \|G\| | N₃ | ρ₃ | N₄ | ρ₄ | N₅ | ρ₅ |
   |---|---|---|---|---|---|---|---|
   | 27 | 729 | 4.0803 | 0.523 | 8.4672 | 0.757 | 8.5731 | 0.870 |
   | 243 | 59 049 | 5.9931 | 0.317 | **5.8177** | **0.562** | not feasible (§2.3) | — |
   | 2187 | 4 782 969 | 5.5380 | 0.181 | not feasible by FFT; rigorous ρ₄ ≤ 0.833 (§4) | — | not feasible | — |

   At q = 27 the order d = 4 = r + 1 is the structured order. W44's Prop 5 gives ρ_{r+1} ≥ (1 − O(1/q))/√2 there. So the first informative U⁴ point is q = 243, where ρ₄ = 0.562 and N₄ = 5.82 sits inside the prime/random range (§5). N₃(243), N₄(243), N₃(2187) and N₅(27) were not independently recomputed in review (plausible; the engine was validated at q = 27 and p = 11, 13, 31).

2. **Pure-phase identity (solid).** f = ω^P + ω^{−P} + 1/q − 1[b = 0] − 2·1[m = 0], with P(m, b) = Tr(m^a b), a = 3(q − 3)/4, ω = e^{2πi/3}. Checked to 1e-15 at q = 27, 243. The frequency map M(m) = m^a satisfies **M(m)² m³ = χ(m)** (χ the quadratic character). So M has unbounded F₃-degree (r − 1) but bounded algebraic degree (§3). Note (E5): M = χ(m)·m^{(q−7)/4}, i.e. W44's exponent times χ, so this identity is W44 Prop 4 with β renormalised; the new ingredient is reading M²m³ = χ as a bounded-degree algebraic relation ramified at the single finite point m = 0, not the β formula itself.

3. **Theorem A (solid, proof in §3).** For q = 3^r (r odd) and every d ≥ 2,
   ‖ω^P‖_{U^d}^{2^d} ≤ K_d/q, with K_d = 3^{d−1}/2 + 2^{d−1} + 10^{2^{d−1}}.
   Hence ‖f‖_{U^d} ≤ 2(K_d/q)^{2^{−d}} + 1/q + 3q^{−(d+1)/2^d} → 0, while ‖f‖₂ → √2. **For every fixed d, ρ_d(f) → 0 along q = 3^r.** So the field-agnostic fixed-d T1 is false on a (1..4)-family for every d. R1 is answered: yes, ρ₄ also decays (and every fixed ρ_d does). A prime-only T1 (ρ_d ≥ δ on (1..C)-sets in PG(2, p)) is neither refuted nor supported: Thm A does not address it, and the prime data at |G| ≤ 961 cannot test it (item 5, §5).
4. **Exact pure-phase norms (cube-event count, exact integers, validated against complex FFT on 15 cases).** q²·‖ω^P‖_{U⁴}^{16} = 15.0999 (q = 243) and 15.1006 (q = 2187). q²·‖ω^P‖_{U³}^8 = 2.93, 5.45, 4.77 (q = 27, 243, 2187). So the phase-level N₄ is flat in q: the "bounded N_d" form is numerically clean, and the decay rate is |G|^{−1/16}. At q = 2187 this gives the rigorous bound ρ₄(f) ≤ 0.833 (triangle inequality, §4), and ‖ω^P‖_{U⁴} = 0.453.
5. **Prime witnesses (6) vs 20 uniform random sets each, exact N₃/N₄ (N₅ for p ≤ 19), z-scores (§5).**
   - Uniform null: N₄ z ∈ [−2.5, +1.0]. The two largest-p witnesses (p = 23, 31) lie **below all 20** random N₄ values (z = −1.0, −2.5).
   - N₅ against the uniform null is dominated by high-load lines (random values up to 10^{10}). At these sizes it is a max-load statistic, not a structure statistic.
   - Cap-matched null (random greedy (0..C)-sets of the same size): the small-prime witnesses are **high**. N₄ z = +3.3, +1.0, +7.4, +32 and N₅ z = +0.8, +3.6, +24, +55 at p = 11, 13, 17, 19. A large share of this excess sits in pencil-collapsed cubes, and it is at the 1/|G| scale (ρ₄ 0.79 vs 0.78 at p = 17).
   - At p = 31 the witness is typical against the cap-matched null (N₄ z = −0.7). No null could be built at p = 23 (greedy saturation).
   - Caveat (E3): at |G| ≤ 961 every set tested, witnesses and nulls alike, has ρ₄ ≳ 0.7 (p31 witness: (4.08/961)^{1/16} = 0.711), so these data cannot support or falsify a prime-only T1 with any δ ≤ 0.7. The p = 31 witness is Singer-invariant (a single structured point, not a generic witness); p11, p17, p19 have |S| < 2p (k < 2, outside W44's centre); the cap-matched null is (0..C), non-blocking and affine-only, whereas the witnesses are blocking and include points at infinity.

ROUTE TO PROOF: no. The **field-agnostic** fixed-d T1 is false in every order (Thm A, solid): the 3^r YES family's dual load is an algebraic phase whose frequency map satisfies M² = χ·m^{−3} (shifts Kummer-independent), and such a phase is Gowers-uniform at every fixed order. A prime-only T1 (ρ_d ≥ δ on (1..C)-sets at primes) is neither refuted nor supported: Thm A does not address it, and the prime data at |G| ≤ 961 cannot test it (ρ₄ ≳ 0.7 for every set there). Any prime-only version needs the known missing step "bounded loads ⇒ intermediate-scale structure".

## 1. Setup, conventions, code

- G = F_q² is indexed (m, b) ↦ m + q·b. Field elements are integers whose base-p digits are polynomial coordinates (primitive polynomial found by search). The additive group is F_p^{2r}, and its characters are the products of DFTs over the digit axes.
- `scripts/gowers.c` (exact engine). It computes S_d = Σ_{h₁..h_{d−2}} Σ_ξ |FFT(Δ_{h₁..h_{d−2}} f)(ξ)|⁴, so that ‖f‖_{U^d}^{2^d} = S_d/|G|^{d+2}. It uses only exact symmetries: h_i ↦ −h_i (f real), permutations of the h_i, and (mode 1) an automorphism group A of G with f∘A = f, applied to h₁. Two real transforms are packed into one complex transform. Validated against the brute-force definition on Z₃², Z₅² (d = 3, 4, 5; agreement to 1e-12), and against W44 and its review: q27 N₃ = 4.0803, N₄ = 8.4672 (review: 8.467 exact); p11 N₃ = 4.2548, N₄ = 5.5724 (review: 5.57). See `scripts/selftest.py`.
- `scripts/phase_event.c` (exact pure-phase norms, §4). It is validated against a complex FFT computation (`scripts/phase.py`) on 15 (q, a, d) cases, q = 9, 27, d = 3, 4, 5, all equal to 10 digits (`data/phase_validate_out.txt`).
- Compute: 1 core, nice 19, about 52 CPU-min in total. The q = 243 exact N₄ alone took 533 s (413 350 transforms of size 59 049).

## 2. Exact N_d on the two-graph family

### 2.1 Symmetry reduction (solid)

S = {(x, x³)} ∪ {(x, −x³)} ∪ {V∞} is invariant under (x, y) ↦ (λx, λ³y), (x, y) ↦ (x, −y) and (x, y) ↦ (x³, y³). On G these act linearly (F₃-linearly): (m, b) ↦ (λ²m, λ³b), (m, b) ↦ (−m, −b), (m, b) ↦ (m³, b³). The script checks f∘α = f for each generator α. Since ‖Δ_{αh}f‖_{U^{d−1}} = ‖Δ_h f‖_{U^{d−1}} when f∘α = f, h₁ only needs to run over orbit representatives (weighted by orbit size). Number of orbits: 8 (q = 27) and 28 (q = 243).

### 2.2 Results (`data/run_3r_out.txt`)

| q | v | N₃ | N₄ | N₅ | transforms |
|---|---|---|---|---|---|
| 27 | 1.81893 | 4.080263 | 8.467184 | 8.573140 | 4 / 1460 / 267 180 |
| 243 | 1.97948 | 5.993075 | 5.817674 | — | 14 / 413 350 |

N₃(243) = 5.9931 is now exact. W44's stratified estimate was 5.992 ± 0.001. ρ₄ = (N₄/|G|)^{1/16} = 0.757 → 0.562.

### 2.3 Why N₅(243), N₄(2187), N₅(2187) are not computed by FFT

With the 2r(q − 1)-element group used on h₁ only, exact N₄ needs (#orbits)·|G|/2 transforms of size |G|, and N₅ needs (#orbits)·|G|²/4. At q = 243, N₅ is 28 · 8.7·10⁸ transforms of size 59 049, about 3·10⁵ CPU-hours. At q = 2187 (about 160+ orbits), N₄ is ≈ 3.8·10⁸ transforms of size 4.8·10⁶, which is out of reach. These cases are covered instead by the exact pure-phase count (§4) and Theorem A (§3), which together give a rigorous bound and the exact phase-level N_d. Exact random-set comparisons at q = 243 are also out of reach for N₄ (no symmetry: |G|²/8 ≈ 4.4·10⁸ transforms). So the q = 243 two-graph value is compared with the prime/q = 27 null ranges, not with a q = 243 null. This is a limitation, stated as such.

### 2.4 q = 2187, N₃

The orbits have a normal form. −1 is a non-square, so (m, b) ↦ (ελ²m, ελ³b) moves any m ≠ 0 to m = 1. The stabiliser acts on b by ± and Frobenius, and m = 0 splits into 2 orbits. This gives 160 orbits; at q = 243 the normal form reproduces the 28 union-find orbits exactly. Exact result: **N₃(2187) = 5.537979, ρ₃ = 0.1811** (80 packed transforms of size 4 782 969, 23 s). W44's sampled 5.538 is confirmed. So the exact two-graph N₃ sequence is 4.080, 5.993, 5.538 (q = 27, 243, 2187), bounded, and ρ₃ = 0.523, 0.317, 0.181.

## 3. Theorem A: the two-graph dual load is U^d-uniform for every fixed d (solid)

**Lemma 1 (identity).** Let q = 3^r with r odd, a = 3(q − 3)/4, M(m) = m^a, P(m, b) = Tr(M(m)b). Then the two-graph dual load satisfies
  f(m, b) = ω^{P(m,b)} + ω^{−P(m,b)} + 1/q − 1[b = 0] − 2·1[m = 0].

*Proof.* For m ≠ 0, the load of y = mx + b is #{x³ − mx = b} + #{x³ + mx = −b}, minus 1 when b = 0 (the point (0, 0) lies on both cubics). Exactly one of ±m, say s, is a nonzero square. The map x ↦ x³ − sx is F₃-linear with a 3-element kernel, and its image is the hyperplane {b : Tr(β b) = 0} with β^{−2} = s³ (W44 Prop 4). The other term is a bijection. So h = 1 + 3·1[Tr(βb) = 0] − 1[b = 0]. Now β² = s^{−3} = χ(m)m^{−3}, while M(m)² = m^{3(q−3)/2} = m^{3(q−1)/2}·m^{−3} = χ(m)m^{−3}. So M(m) = ±β, and the zero sets agree. Then 3·1[P = 0] − 1 = ω^P + ω^{−P}. For m = 0: h = 2 − 1[b = 0]. Finally E h = 2 − 1/q. ∎ (Numerical check: max error 7.8e-16 at q = 27 and 243, `data/phase_validate_out.txt`; the relation M(m)²m³ = χ(m) is asserted in `run_phase.py` at q = 27, 243, 2187.)

**Lemma 2 (cube event).** For any map M: F_q → F_q and g(m, b) = ω^{Tr(M(m)b)}:
  ‖g‖_{U^d}^{2^d} = Pr_{m, k₁..k_d ∈ F_q}[ ∀i: Δ_{k_{−i}}M(m) = 0 and Δ_{k_{−i}}M(m + k_i) = 0 ],
where Δ is the finite difference in (F_q, +) and k_{−i} = (k_j)_{j≠i}.

*Proof.* Write cube vertices as (m + ω·k, b + ω·c). Average over b and c₁..c_d first. The average of Π_ω C^{|ω|} g is 1 iff Σ_ω ε_ω M(m_ω) = 0 and, for each i, Σ_{ω_i = 1} ε_ω M(m_ω) = 0 (ε_ω = (−1)^{|ω|}), and 0 otherwise. These sums are ±Δ_k M(m) and ±Δ_{k_{−i}}M(m + k_i), and Δ_k M(m) = Δ_{k_{−i}}M(m + k_i) − Δ_{k_{−i}}M(m). ∎

**Theorem A.** In the setting of Lemma 1, for every d ≥ 2:
  ‖ω^P‖_{U^d}^{2^d} ≤ π_{d−1} := Pr_{m,k₂..k_d}[Δ_{k₂..k_d}M(m) = 0] ≤ K_d/q,  K_d = 3^{d−1}/2 + 2^{d−1} + 10^{2^{d−1}}.
Consequently ‖f‖_{U^d} ≤ 2(K_d/q)^{2^{−d}} + 1/q + 3q^{−(d+1)/2^d}, and ρ_d(f) → 0 as r → ∞ (r odd), since v = E f² → 2.

*Proof.* The first inequality holds because the event of Lemma 2 contains the condition Δ_{k₂..k_d}M(m) = 0 (i = 1).

Put k' = (k₂, …, k_d), n = 2^{d−1}, and s_ε = ε·k' for ε ∈ {0,1}^{d−1}.

(i) *Non-generic k'.* If s_ε = s_{ε'} for some ε ≠ ε', then λ·k' = 0 with λ = ε − ε' ∈ {−1,0,1}^{d−1}∖{0}, which is nonzero mod 3. That is a hyperplane of F_q^{d−1}. There are at most (3^{d−1} − 1)/2 such λ up to sign, so these k' have measure ≤ 3^{d−1}/(2q).

(ii) *Generic k', degenerate m.* There are at most n values of m with m + s_ε = 0 for some ε.

(iii) *Generic k', other m.* Put u_ε = M(m + s_ε). Then u_ε²(m + s_ε)³ = χ(m + s_ε) =: σ_ε ∈ {±1}, so (m, u) is an F_q-point of X_σ = {(m, u) ∈ A^{1+n} : u_ε²(m + s_ε)³ = σ_ε ∀ε}, on which ℓ := Σ_ε (−1)^{d−1−|ε|}u_ε = 0 (this is D_{k'}M(m) = 0).
- X_σ is irreducible over F̄_q. It is finite étale over A¹ ∖ {−s_ε}, and its generic fibre is K(√(m + s_ε) : ε), K = F̄_q(m). This has degree 2^n by Kummer theory: char ≠ 2, and the m + s_ε are distinct primes of F̄_q[m].
- ℓ is a nonzero function on X_σ. Indeed u_ε = c_ε (m + s_ε)^{−2}√(m + s_ε) with c_ε ≠ 0, and the √(m + s_ε) belong to a K-basis (the products over subsets) of that field.
- X_σ is the full zero set of its n equations, because m = −s_ε is excluded by σ_ε ≠ 0 (u_ε²(m + s_ε)³ = σ_ε ≠ 0).
- Hence X_σ ∩ {ℓ = 0} is finite. It is cut out by n equations of degree 5 and one linear equation, so it has at most 5^n points (Bézout inequality for isolated points: Fulton, *Intersection Theory*, Example 8.4.6; Heintz, Theoret. Comput. Sci. 24 (1983)).
- Summing over the 2^n sign vectors σ gives #{m} ≤ 10^n.

Together, π_{d−1} ≤ 3^{d−1}/(2q) + (2^{d−1} + 10^{2^{d−1}})/q.

For f: use the triangle inequality on Lemma 1, ‖ω^{−P}‖ = ‖ω^P‖, ‖c‖_{U^d} = |c|, and ‖1_H‖_{U^d} = (|H|/|G|)^{(d+1)/2^d} for the subgroups H = {b = 0}, {m = 0}. Finally v = E h² − (E h)² → (16/3 + 2/3) − 4 = 2. ∎

**Remarks.**
- (a) The constant K_d is astronomically large (K₄ ≈ 10⁸), so the bound becomes non-trivial only for q > K_d. The actual decay is far faster and is exactly flat at the |G|^{−1} level (§4). The qualitative statement is what refutes T1: for each fixed d, δ(4) would have to be 0.
- (b) Consistency with W44's Prop 5 / review: at d = r + 1 the bound is vacuous (10^{2^r} ≫ 3^r), as it must be, since ρ_{r+1} ≥ 1/√2.
- (c) (Corrected, E2.) Bounded algebraic degree of M alone does **not** imply uniformity: for M(m) = m³, or any additive M such as M(m) = m, ω^{Tr(M(m)b)} is a classical quadratic phase with ‖·‖_{U³} = 1. What the proof uses is a specific non-degeneracy: M² = χ(m)·m^{−3} is a ramified, non-polynomial algebraic function, so the shifts (m + s)^{−3}, s distinct, are independent modulo squares in F̄_q(m) (Kummer independence of the shifts of M²). Under that condition, M behaves like a trace-function phase despite its unbounded F₃-degree r − 1. Compare the Gowers uniformity of trace functions over F_p (Fouvry–Kowalski–Michel, arXiv:1211.3282 and arXiv:1405.2293). Those are over prime fields, so they are an analogy, not a source.
- (d) (Corrected, E2.) Nothing in the proof uses char 3 beyond Lemma 1. The same argument applies to any YES family whose dual rows are hyperplane indicators with an algebraic frequency map M such that M^e = (unit)·g(m), where the shifts g(m + s) for distinct s are independent modulo e-th powers (e.g. M^e a χ-twisted rational function with an isolated simple ramification point). deepen.md §3 (Theorem B, hypothesis (R)) states and proves a criterion of this kind; it is a sufficient condition, not a characterisation.

## 4. Exact pure-phase norms (cube-event count; `data/run_phase_out.txt`)

`phase_event.c` counts the event of Lemma 2 exactly. The scaling (m, k) ↦ (λm, λk) multiplies every difference by λ^a, so the first nonzero of (k₂..k_d) is set to 1. Frobenius fixes 1 and commutes with M, so k₃ runs over Frobenius orbits. Configurations with a zero among k₂..k_d are evaluated in closed form:
- at least 2 zeros: the event always holds;
- exactly one zero: the count is a row sum of the table Zc(k₃..k_d) = #{x : Δ_{1,k₃..k_d}M(x) = 0}, by symmetry of Zc.

The other configurations are counted by pairs (m, m + k₁) in the zero set of Δ_{1,k₃..k_d}M.

| q | d | ‖ω^P‖_{U^d}^{2^d} (exact) | q²·(that) | ‖ω^P‖_{U^d} | rigorous ρ_d(f) ≤ | exact ρ_d(f) |
|---|---|---|---|---|---|---|
| 27 | 3 | 2133/27⁴ | 2.926 | 0.502 | 1.20 | 0.523 |
| 27 | 4 | 1 (d = r + 1: classical degree-3 phase) | 729 | 1 | — | 0.757 |
| 243 | 3 | 321 861/243⁴ | 5.451 | 0.313 | 0.585 | 0.317 |
| 243 | 4 | 216 667 683/243⁵ | **15.0999** | 0.596 | 1.23 | 0.562 |
| 243 | 5 | 52 650 246 969/243⁶ (= the d = 4 value) | 15.0999 | 0.772 | 1.86 | — |
| 2187 | 3 | 22 791 237/2187⁴ | 4.765 | 0.178 | **0.297** | — |
| 2187 | 4 | 157 957 301 787/2187⁵ | **15.1006** | 0.453 | **0.833** | — |

Reading:
- q²‖ω^P‖_{U⁴}^{16} is 15.10 at both q = 243 and 2187, i.e. "N₄ of the phase" is constant. This is the sharp form: ‖ω^P‖_{U⁴} ≈ (15.1/|G|)^{1/16}.
- The heuristic count (degenerate cubes with at least 2 zero directions give C(d,2), exactly one zero gives d·(1/q)·q, non-degenerate solutions are O(q^{−(d+1)})) predicts d(d+1)/2 = 10 for d = 4. The observed 15.1 means some non-generic structure adds about 5; it is still bounded (heuristic, 2 points).
- The equality of the d = 4 and d = 5 values at q = 243 (r = 5) is exact. It matches the same coincidence at q = 9 (a = 8: d = 4 and d = 5 both 0.2358888381, confirmed by FFT; a = 8 is a test phase only, outside Lemma 1, since r = 2 is even and 3(q − 3)/4 is not an integer). It is the top-order Gauss-sum identity ‖·‖_{U^{D−1}}^{2^{D−1}} = ‖·‖_{U^D}^{2^D} for these phases (observed, not proved here).
- At q = 2187 the rigorous ρ₃(f) ≤ 0.297 and ρ₄(f) ≤ 0.833 are fully rigorous numbers (exact count plus triangle inequality). The bounds are lossy by the factor 2 from ω^P + ω^{−P}. At q = 243 the exact ρ₄(f) = 0.562 sits below the phase-only norm 0.596, so the factor is not tight.

**Answer to R1:** ρ₄ decays on the YES family. It is rigorous as q → ∞ (Thm A), with exact values 0.562 (q = 243) and ≤ 0.833 (q = 2187, rigorous, conditional on the unreviewed q = 2187 phase counts), and the phase-level N₄ is constant 15.10. The field-agnostic fixed-d T1 is refuted for every d, not only d = 3.

## 5. Prime witnesses vs random sets (exact; z-scores)

### 5.1 Uniform null (20 uniformly random affine sets of the witness size; `data/run_primes_out.txt`)

z = (N − mean)/sd. Robust z = (N − median)/(1.4826·MAD). z(log) is computed on log N. "#≥" counts random sets with N ≥ witness.

| witness | N₃ (z) | N₄ | random N₄ mean ± sd [range] | z / robust z / z(log), #≥ | N₅ | random N₅ median [range] | z(log), #≥ |
|---|---|---|---|---|---|---|---|
| p11 cap4 [1..4] | 4.255 (+18.2) | 5.572 | 18.95 ± 26.6 [5.04, 126] | −0.50 / −0.77 / −1.00, 18/20 | 183.3 | 4.7·10⁶ [181, 1.2·10¹⁰] | −1.90, 19/20 |
| p13 cap5 | 2.946 (−0.9) | 5.415 | 9.36 ± 9.06 [5.10, 46.8] | −0.43 / −0.87 / −0.75, 18/20 | 1383 | 5.1·10⁴ [635, 2.4·10⁹] | −1.41, 19/20 |
| p17 s33 | 2.992 (−0.5) | 6.714 | 10.60 ± 11.7 [4.67, 55.9] | −0.33 / +0.30 / −0.29, 9/20 | 8152 | 2.2·10⁵ [503, 4.4·10⁹] | −0.88, 18/20 |
| p19 s33 | 3.151 (+4.3) | 15.06 | 8.36 ± 6.63 [5.05, 34.6] | +1.01 / +7.14 / +1.57, 1/20 | 3.6·10⁵ | 5.7·10⁵ [4.9·10³, 1.1·10⁹] | −0.29, 10/20 |
| p23 s69 | 2.983 (−1.9) | 4.027 | 5.47 ± 1.42 [4.38, 10.8] | −1.02 / −1.69 / −1.37, **20/20** | — | — | — |
| p31 s75 | 3.000 (−0.5) | 4.081 | 4.69 ± 0.24 [4.41, 5.47] | **−2.51** / −2.57 / −2.76, **20/20** | — | — | — |
| q27 two-graph [1..4] | 4.080 (+95.6) | 8.467 | 5.24 ± 0.54 [4.52, 6.66] | +5.96 / +7.98 / +4.88, 0/20 | 8.573 | 8.1·10⁵ [1.8·10³, 1.5·10⁷] (6 sets) | −3.39, 6/6 |

Reading (data):
- The uniform null is dominated by its upper tail. N_d with d ≥ 4 at these |G| is a high-moment statistic. One line of load 6–7 in a random set contributes c^{2^d}/|G|^{d+1}-type terms, which explains N₅ up to 10^{10}.
- A (1..C)-set has no such lines, so it sits at or below the random median: p23 and p31 lie below all 20 random N₄. The N₃ excesses are the known symmetry counts (p11 homology, W44 §4; p19 near-symmetry, W44 P₃ = 3.188).
- The uniform-null z-scores therefore mostly measure the cap, not structure.

### 5.2 Cap-matched null (random greedy (0..C)-sets of the same size, C = witness max load; `data/run_capnull_out.txt`)

| witness | N₄ vs null mean ± sd | z (#≥) | N₅ vs null mean ± sd | z (#≥) |
|---|---|---|---|---|
| p11 cap4 | 5.572 vs 4.82 ± 0.23 | +3.3 (0/20) | 183 vs 141 ± 52 | +0.8 (6/20) |
| p13 cap5 | 5.415 vs 5.14 ± 0.29 | +1.0 (3/20) | 1383 vs 484 ± 252 | +3.6 (0/20) |
| p17 s33 | 6.714 vs 4.94 ± 0.24 | +7.4 (0/20) | 8152 vs 1289 ± 281 | +24 (0/8) |
| p19 s33 | 15.06 vs 5.13 ± 0.31 | +32 (0/20) | 3.6·10⁵ vs 9.4·10³ ± 6.3·10³ | +55 (0/8) |
| p23 s69 | greedy random (0..5)-sets saturate below size 69: null not constructible | — | — | — |
| p31 s75 | 4.081 vs 4.092 ± 0.015 | **−0.7** (7/10) | — | — |
| q27 two-graph | 8.467 vs 4.065 ± 0.005 | +825 (0/20) | 8.573 vs 8.02 ± 0.18 | +3.2 (0/3) |

Reading (data plus heuristic):
1. The cap-matched null is much tighter. Against it the small-prime witnesses (p = 11..19) are high at U⁴/U⁵, and the effect is largest where N₃ already shows (near-)symmetry (p19).
2. The excess lives at the 1/|G| scale. For p17, ρ₄ = (6.71/289)^{1/16} = 0.79 against 0.78 for the null. At p ≤ 19, N₅/|G| > 1 for both, i.e. ‖f‖_{U⁵} > ‖f‖₂: U⁵ is in its degenerate regime there.
3. A split of the cubes (`scripts/run_pencil.py`, `data/run_pencil_out.txt`; 10 null sets) puts a large share of the excess in **pencil-collapsed cubes** (all directions in one 1-dimensional subgroup of G, i.e. cubes of lines through one affine point or in one parallel class):
   - p13 N₄: pencil part z +6.0, rest z +0.3;
   - p17 N₄: pencil +7.9, rest +5.2; N₅: pencil +6.4, rest +9.2;
   - p11 N₄: pencil −0.2, rest +2.5.

   So the excess is a pencil/degenerate-configuration statistic of extremal small sets: blocking means no zero-load lines, and the pencil load vectors are rigid. It is not a higher-order phase.
4. At p = 31, the largest prime where the null exists, the witness is typical (z = −0.7). The two-graph's +825 at q = 27 is the order-(r + 1) structure (d = 4 = r + 1, Prop 5 of W44), which Thm A says disappears at every fixed order as r grows.

Labels: all numbers are exact (no sampling). The interpretation in items 3–4 is heuristic and largely uninformative (E3): at |G| ≤ 961 every set tested, witnesses and nulls alike, has ρ₄ ≳ 0.7, so these data cannot test a prime-only T1. The p = 31 point rests on one prime and one Singer-invariant (structured) witness, because the greedy null fails at p = 23. p11, p17, p19 have k = |S|/p < 2, outside W44's centre. The cap-matched null is non-blocking and affine-only, the witnesses are blocking and include points at infinity.

## 6. What this means for the NO architecture

- **The field-agnostic fixed-d T1 is false in every order (solid).** Thm A gives, for every d, a (1..4)-family with ρ_d → 0. Any NO proof whose first step is "a bounded-load set has a U^d-large dual load" must use primality (or characteristic ≥ C) already in that step, and then it is the missing step "bounded loads ⇒ intermediate-scale structure" again (Barrier F-energy / LF). A prime-only T1 is neither refuted nor supported here.
- **The YES family is structured, but not at any fixed Gowers order.** Its structure is an algebraic frequency map (M²m³ = χ) ramified at an isolated point, with unbounded F₃-degree. Fixed-order Gowers norms over (F_q, +) are blind to this kind of algebraic structure (bounded degree **with** Kummer-independent shifts; not to bounded algebraic degree in general, e.g. not to polynomial or additive M) and see the F₃-degree only at order r + 1. A statistic that distinguishes it would have to be algebraic (curve/variety detection on rows, i.e. row hyperplanes moving along a bounded-degree curve in the dual). That is the Fourier-sparse pencil structure already recorded (W30 Lemma U, W38-joint-uncertainty, W32-vosper-critical Prop K), and it is invisible for C < p at primes (W33: additive structure forces a line with ≥ p points).
- **The prime witnesses: data, uninformative about a prime-only T1 (6 witnesses).**
  - Against the uniform null, bounded loads push N₄/N₅ down: the high-moment degenerate part is smaller. p = 23 and 31 are below all 20 random sets.
  - Against a cap-matched null, the small witnesses (p ≤ 19) are up by z = +1 to +55. That excess is mostly a pencil-collapsed, 1/|G|-scale effect. It is not seen at p = 31 (z = −0.7), but that is one Singer-invariant witness.
  - At |G| ≤ 961 every set has ρ₄ ≳ 0.7, so the data can neither support nor falsify a prime-only T1 with δ ≤ 0.7.

## 7. Scripts and data (relative to this directory)

- `scripts/common.py`: GF(p^r), dual load, exact-engine driver (compiles `gowers.c` into a temporary directory).
- `scripts/gowers.c`: exact S_d for d = 3, 4, 5 with ± / permutation / orbit reduction and packed real transforms.
- `scripts/selftest.py`: brute-force and W44/review reproductions.
- `scripts/twograph.py`: two-graph set, load check, automorphism generators, orbits.
- `scripts/run_3r.py q27 | q243 | q2187n3` → `data/run_3r_out.txt`.
- `scripts/phase.py` (Lemma 1 check, event-count vs complex-FFT validation) → `data/phase_validate_out.txt`. `scripts/phase_event.c` is the exact cube-event counter.
- `scripts/run_phase.py 27:3,4,5 243:3,4,5 2187:3,4` → `data/run_phase_out.txt`.
- `scripts/run_primes.py primes | q27 6` → `data/run_primes_out.txt`, `data/raw_values.jsonl`.
- `scripts/run_capnull.py primes | q27 | p31` → `data/run_capnull_out.txt`, `data/raw_values_capnull.jsonl` (the `primes` section stops at p = 23 with "greedy failed"; p = 31 is the separate `p31` section).
- `scripts/run_pencil.py` → `data/run_pencil_out.txt` (pencil-collapsed / rest split of N₄, N₅ at p = 11, 13, 17).
- Witness inputs: `results/q11_cap4.txt`, `results/q13_cap5.txt`, `notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/PG2_{17,19}_cap5_s33_1.txt`, `PG2_23_cap5_s69_1.txt`, `PG2_31_cap5_s75_1.txt`.

Novelty: the exact U⁴/U⁵ values, the reading of the pure-phase identity as the algebraic relation M²m³ = χ (the identity itself is W44 Prop 4 renormalised), the cube-event formula used as an exact counter, and Theorem A as a Gowers-norm statement were not found in the repo / literature read. Gowers uniformity of algebraic (trace-function) phases over prime fields is known (Fouvry–Kowalski–Michel, arXiv:1211.3282, 1405.2293). Theorem A is an elementary instance of the same phenomenon over F_{3^r}, proved here by Kummer independence plus Bézout. The d = 3 cube-event count Pr[Δ_{k₂,k₃}M = 0] for a power map is the second-order zero differential spectrum of m^a, studied in cryptography (Boukerrou et al., IACR ToSC 2020; arXiv:2309.04219, 2310.18568, 2409.11693; higher orders: vanishing flats, arXiv:2006.01941). Whether a = 3(q − 3)/4 over F_{3^r} is covered there was not checked.

---

## TRIED_LOG entry draft

### W46-exact-u4-u5 — Exact U⁴/U⁵ of the dual load on the 3^r two-graph family and on prime witnesses (R1 of W44-dual-gowers)
- **Wave / dir:** wave 46, `2026-12-13_wave46_exact_u4_u5/` (memo.md, review.md; scripts/common.py, gowers.c, selftest.py, twograph.py, run_3r.py, phase.py, phase_event.c, run_phase.py, run_primes.py, run_capnull.py, run_pencil.py; data/)
- **Direction:** NO (tests the field-agnostic input T1 of W44-dual-gowers-nonclassical at d ≥ 4; settles its review item R1).
- **Method & exact parameters:**
  - Exact (no sampling) Gowers sums S_d = Σ_h Σ_ξ |FFT(Δ_h f)|⁴ in C. Reductions: ±h, permutations, the 2r(q − 1)-element automorphism group of the two-graph load on h₁ (8 / 28 / 160 orbits at q = 27 / 243 / 2187); packed real transforms.
  - Two-graph S = {(x, ±x³)} ∪ {V∞}: N₃, N₄, N₅ at q = 27; N₃, N₄ at q = 243 (413 350 transforms of size 59 049); N₃ at q = 2187.
  - Pure-phase identity f = ω^P + ω^{−P} + 1/q − 1[b = 0] − 2·1[m = 0], P = Tr(m^{3(q−3)/4}b).
  - Exact cube-event counter for ‖ω^P‖_{U^d}, validated against complex FFT on 15 cases; run at q = 27, 243 (d ≤ 5) and 2187 (d ≤ 4).
  - Six prime witnesses (p = 11, 13, 17, 19, 23, 31) vs 20 uniform random sets each (N₃, N₄; N₅ for p ≤ 19). Cap-matched null: random greedy (0..C)-sets, 20 (N₅: 8) per prime, 10 at p = 31. Pencil-collapsed split at p = 11, 13, 17.
  - About 52 CPU-min, 1 core, nice 19.
- **Outcome:**
  - SOLID, Theorem A: for q = 3^r (r odd) and every d ≥ 2, ‖ω^P‖_{U^d}^{2^d} ≤ Pr[Δ_{k₂..k_d}M(m) = 0] ≤ K_d/q, with K_d = 3^{d−1}/2 + 2^{d−1} + 10^{2^{d−1}}. The proof uses M(m)²m³ = χ(m) (Lemma 1 = W44 Prop 4 renormalised), Kummer independence of the shifts √(m + s) and the Bézout inequality (Fulton Ex. 8.4.6 / Heintz). Hence ‖f‖_{U^d} → 0 and ρ_d(f) → 0 for every fixed d. **The field-agnostic fixed-d T1 is false in every order on the (1..4)-family**, which answers R1. CORRECTED: "bounded algebraic degree ⇒ uniform" is false (additive M, U³ = 1); the condition used is Kummer independence of the shifts of M² = χ·m^{−3}. The bound is vacuous at d = r + 1, consistent with W44 Prop 5.
  - EXACT DATA, two-graph:
    - N₃ = 4.0803, 5.9931, 5.5380 (q = 27, 243, 2187; ρ₃ = 0.523, 0.317, 0.181).
    - N₄ = 8.4672 (q = 27, the structured order r + 1; ρ₄ = 0.757; independently confirmed) and **5.8177 (q = 243, ρ₄ = 0.562; not independently re-checked)**.
    - N₅ = 8.5731 (q = 27).
  - EXACT DATA, phase: q²‖ω^P‖_{U⁴}^{16} = 15.0999 (q = 243) and 15.1006 (q = 2187), flat. The rigorous ρ₃ ≤ 0.297 and ρ₄ ≤ 0.833 at q = 2187.
  - Infeasible and not computed: N₄ at q = 2187, N₅ at q ≥ 243 (≈ 10⁸–10⁹ transforms); exact random nulls at q = 243.
  - DATA, primes:
    - Uniform null: N₄ z ∈ [−2.5, +1.0]; p = 23, 31 below all 20 random sets. N₅ is max-load dominated (random up to 10^{10}).
    - Cap-matched null: N₄ z = +3.3, +1.0, +7.4, +32 and N₅ z = +0.8, +3.6, +24, +55 at p = 11, 13, 17, 19. Much of the excess is in pencil-collapsed cubes and it is at the 1/|G| scale. p = 31: N₄ z = −0.7 (one Singer-invariant witness). p = 23: null not constructible (greedy saturates).
    - Uninformative about a prime-only T1: ρ₄ ≳ 0.7 for every set at |G| ≤ 961.
  - Novelty: Theorem A not found in the repo / literature read. The analogous uniformity for trace functions over F_p is FKM arXiv:1211.3282 / 1405.2293; the d = 3 count is the second-order zero differential spectrum of m^a (Boukerrou et al. ToSC 2020; arXiv:2309.04219, 2310.18568, 2409.11693; vanishing flats).
  - ROUTE TO PROOF: no.
- **Why it stopped:**
  - R1 is settled negatively for the route: the 3^r YES dual load is an algebraic phase with Kummer-independent shifts, Gowers-uniform at every fixed order. No field-agnostic U^d-inverse step can start a NO proof.
  - A prime-only T1 is neither refuted nor supported; the prime data at |G| ≤ 961 cannot test it. Any prime-specific version is the missing step "bounded loads ⇒ intermediate-scale structure" again.
- **Untried variants:**
  - Sharpen Thm A to ‖ω^P‖_{U^d}^{2^d} = c_d/q² + O(q^{−5/2}) (identify c₄ ≈ 15.10 as a count of components of the event variety via Lang–Weil).
  - Algebraic (not Fourier) detectors of "row hyperplanes moving along a bounded-degree curve in the dual" as a YES-side certificate, and whether bounded loads at primes force or forbid them.
  - A cap-and-blocking-matched null (e.g. random (1..C)-sets from a sampler) to separate the blocking effect from the cap effect in §5.2.
