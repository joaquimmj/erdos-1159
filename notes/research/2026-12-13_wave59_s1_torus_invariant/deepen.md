# W59-S1-torus, deepening: complete monodromy step, explicit constants, robust form, small widths

Status: research memo, reviewed (review_deepen.md; required edits 1–4 applied in place); restricted-class results (split-torus-invariant sets, e → ∞ or t → ∞, p prime), not a route to proof. Bounded e, t is AGY (arXiv:2510.15332, DCC 94 (2026) 217).

Date: 13 December 2026. Directory: `notes/research/2026-12-13_wave59_s1_torus_invariant/` (this file extends
`memo.md` of the same directory and answers `review.md`). TRIED_LOG id: **W59-S1-torus-deep**.
Scope: point sets of PG(2,p), p prime, invariant (or almost invariant) under a subgroup H of the split torus
T = {diag(x, y, 1)}. **Restricted-class results only. Nothing here bounds c(PG(2,p)) for general sets.**
Compute: about 20 min on one core at nice 19. Scripts: `scripts/deepen_*.py`, `scripts/run_deepen_model.sh`
(run from `scripts/`); outputs `out/deepen_*.txt`.
Labels: **solid** = complete proof here, every outside input quoted with a reference; **solid (numerical
certificate)** = proof complete except one finite LP verified in floating point on a grid; **heuristic**; **data**.

Literature read for this note: Asgarli–Ghioca–Yip, *Blocking sets from a union of plane curves*, arXiv:2510.15332
(v2, 30 Sep 2026; Des. Codes Cryptogr. 94 (2026), Paper 217), "AGY" below, re-read in full on 2026-12-13
(v2 HTML, fetched again today). Repo: memo.md and review.md here; W28-p5-torusK (Theorem K*, K*2, K*3, Cor. K*e, §4
Prop. S, `moment_lp.py`); W59-S2-conjecture (Lemma R, Lemma R2, Theorem CH); W15 Lemma P.

Notation as in memo.md: n = p − 1; D_e = (F_p^*)^e; H_{s,t} = {diag(a^s, a^t, 1)} (1 ≤ s < t, gcd(s,t) = 1);
H = H_{s,t}^{(e)} its subgroup of index e; V = the three vertices; generic line = y = αx + β with αβ ≠ 0;
M_j(S) = mean of (|ℓ ∩ S|)_j over the (p−1)² generic lines; ℯ = 2.718… (Euler), e = the index.
Curves (corrected after review_deepen.md, edit 2): the H_{s,t}-orbits on torus points are the n curves
C_κ = {y^s = κ x^t}, κ ∈ F_p^*, parametrised from a general base point as in memo (B0); deepen2.md §3.2 fixes the
canonical base point (κ^u, κ^v) with sv − tu = 1, a ↦ (κ^u a^s, κ^v a^t). The first version wrote C_c = {(a^s, c a^t)}
(base point (1, c)), which misses the orbits with κ not an s-th power when gcd(s, p−1) > 1. All proofs below carry
over verbatim with P_κ(a) = κ^v a^t − γ^{v′} κ^u a^s − γ^{u′} and σ^s = κγ (c^s replaced by κ throughout).
For an H-invariant set S_0 of torus points, B_c ⊂ Z_e = F_p^*/D_e is the set of classes [a] with (κ^u a^s, κ^v a^t) ∈ S_0,
β_c = |B_c|/e ∈ [0, 1] (the **profile**), μ = Σ_c β_c = |S_0|/(p−1).

## 0. Results

| # | statement | label | regime | relation to AGY / repo |
|---|---|---|---|---|
| M | **Monodromy lemma** (W28 K*3 made complete): over F̄_p(γ) the trinomial of curve c has group S_t, branched only over 0, ∞, w*/c^s, with a transposition over w*/c^s, an (s)(t−s)-cycle over 0 and a t-cycle over ∞; k distinct curves give S_t^k; the Galois closure has ramification index exactly s(t−s) over 0 | **solid** (§2) | p > t | W28 K*3 was sketch level (W28 review); this closes it. Classical input: S. D. Cohen (1980) for trinomials, re-proved here |
| W | the curve X of j marked intersection points: geometrically irreducible for j_c ≤ t, 2g − 2 + N ≤ (j+2)t^j ≤ (j+4)t^j, character sums ≤ (j+4)t^j √p; non-degenerate for j ≤ 2t − 1; at j = 2t the only degenerate characters are "two full curves, exponents a, −a", on which the character is constant | **solid** (§3) | p > t, p ≥ (2j+3)² | repairs the valuation normalisation in memo (B5) |
| B | |M_j − μ^j| ≤ 5(j+4) t^j e^{j−1} μ^j p^{−1/2} for 1 ≤ j ≤ t | **solid** (explicit A_j = 5(j+4)) | p > t, p ≥ (2j+3)² | memo Thm B, now with no dependence on a sketch |
| B+ | for j ≤ 2t − 1: M_j = j![z^j] Π_c e_t(β_c z) + same error; for j = 2t: plus an additive-energy term Δ with −C(2t,t)Σ_{c<c'}β_c^tβ_{c'}^t ≤ Δ ≤ C(2t,t)Σ_{c<c'}(min(β_c^tβ_{c'}^{t−1}, β_c^{t−1}β_{c'}^t) − β_c^tβ_{c'}^t) | **solid** (§3.4) | as B | new; memo Remark (i)–(ii) made exact |
| D | C ≥ min{(t−1)/ℯ², (1/25) log p / log(t e log p), (p−1)/(et)} for every H-invariant (1..C)-set, p ≥ p0 (absolute) | **solid** (§4) | t → ∞, log(te) = o(log p) | memo Thm D with the missing growth bound written out |
| R* | **robust lemma**: a (1..C)-set S with \|S Δ A'\| ≤ δ(C)p for some H-invariant A' (j0(C) ≤ t, t^{j0}e^{j0−1} ≤ p^{1/2−ε}) does not exist for p ≥ p1(C, ε); explicit tolerance ℯ^{−C}/(8C(C+1)) in the growth form | **solid** (§5) | near-invariance | merges S2-conjecture Lemma R + R2 with Thm B and Thm D |
| E | **fractional profiles, half the width**: if j0(C) ≤ 2t and Σβ_c²/μ ≤ θ(C), no H-invariant (1..C)-set (t^{j0}e^{j0−1} ≤ p^{1/2−ε}, p large) | **solid** (§6.1) | t = 2: C ≤ 7; t = 3: C ≤ 11; t ≥ 4: C ≤ 14 | new: widths 2, 3 at unbounded index |
| F | **widths 2 and 3, all profiles**: t = 2 (any e ≤ c p^{1/6−ε}): no invariant (1..4)-set; t = 3 (e ≤ c p^{1/6−ε}): no (1..6)-set; t = 3 (e ≤ c p^{1/8−ε}): no (1..7)-set, the only LP survivor (μ = 3, three whole cubics) being AGY's class | **solid (numerical certificate)**: outer LP on a μ-grid | e ≫ log p allowed | not found in the repo / literature read; t = 3, C = 7 residual = AGY's class (proof of Thm 3.1, or Lemma M2 + W) |
| 3M | p^{1/6} ≤ e ≤ p^{1/4−ε} t^{−3/2}, t ≥ 3: an invariant (1..4)-set has generic-load law → (2/3)δ₁ + (1/3)δ₄ (the q = 27 law); (1..5)-sets have μ ∈ [2, 2.651] + o(1) | **solid** (structure only, no exclusion) | \|H\| ≤ p^{5/6} | the regime |H| ≤ p^{5/6} stays open |
| Q | q = 27: {y = ±x⁵} ∪ V (H_{1,5}) and {y² = ±c x⁵} ∪ V (H_{2,5}) are (1..4)-sets, 55 points, generic law {1: 468, 4: 208}; at q = 243 they leave 9680 lines empty | **data (exact counts)** | — | confirms review; failure mode recorded in §7 |

Numbers: Lemma W checked on 24 character sums at p = 397, 733 (max |T − main|/(D√p) = 0.26 against the bound
j + 4 ≥ 7; the degenerate j = 2t configurations give |T|/√p = 19.7, 26.9, 19.9, 23.9 ≈ √p, as predicted).
LP (outer, μ-step 0.01): t = 2 excludes C ≤ 4 (C = 5 feasible for μ ∈ [2.28, 3.15]); t = 3 excludes C ≤ 6 with
j ≤ 4, C = 7 except μ = 3 exactly with Σβ²/μ = 1 (three whole cubics).

## 1. AGY re-checked (arXiv:2510.15332 v2) and the scope of this note

Read again on 2026-12-13 (v2 HTML; abstract page lists v1 17 Oct 2025, v2 30 Sep 2026). Statements, paraphrased with
their hypotheses:

- **Thm 1.2.** q odd prime power: there is an absolute c₀ > 0 such that no blocking set of PG(2,q) is a union
  of fewer than c₀ log q geometrically irreducible conics.
- **Thm 1.3.** d ≥ 3 fixed; ℓ(q) = least number of curves with degrees in {2..d} whose union is blocking. Then
  ℓ(q) → ∞ as q → ∞ over prime powers of characteristic p > d. Asymptotic, no constant. p > d is sharp
  (Bruen–Fisher cubics at 3^r; Boros: two degree-p curves plus a point).
- **Thm 3.1.** C a plane curve of total degree d̃ over F_q whose geometrically irreducible components all have
  degree ≥ 2 and are reflexive: C(F_q) is not blocking for q large in terms of d̃. The statement has no parity
  hypothesis, but §3 opens with "Throughout the section, we assume that q is odd" (needed for Entin's theorem in
  the reflexive form). The proof (Entin's Chebotarev Thm 3.2, eq. (3.1)–(3.2)) gives a fraction ≥ Π_i 1/d_i of
  skew lines, with error O_{d̃}(q^{−1/2}) — ineffective and vacuous once the number of components grows.
- **Thm 1.4**: about c_d log q curves of degree d do block (c_d = 4 − o(1) randomly, O(d) explicitly).
- The v2 text contains none of the words torus, Singer, subgroup, invariant, cyclic, moment (checked by search).

**What AGY already treat.** If e and t are bounded, an H_{s,t}^{(e)}-invariant set lies in V ∪ (at most Ce + 3
curves y^s = c x^t of degree t), reflexive for p > t: AGY Thm 3.1 applies (W28 Cor. K*e is the effective form). All
statements below are claimed only where **e → ∞** (unboundedly many curves, ≍ Ce; Thm 1.4 shows such unions can
block, so the bounded cap must be used) or **t → ∞** (degree growing with p). In Theorem F the single residual
configuration (three whole cubics) is AGY's class and is disposed of by the proof of AGY Thm 3.1 (Entin), or by
Lemma M2 + Lemma W (density 1/27); see §6.1.

## 2. The monodromy lemma (W28 K*3, complete proof)

Fix 1 ≤ s < t, gcd(s, t) = 1, p > t prime, L = F̄_p(γ). Choose integers u', v' with u'(t−s) − v't = 1 and put
ℓ_0(γ) = (α, β) = (γ^{v'}, γ^{u'}). Then β^{t−s}α^{−t} = γ. Every generic line over F_p is λ·ℓ_0(γ) for a unique
(λ, γ) ∈ (F_p^*)², where λ·(α, β) = (λ^{t−s}α, λ^tβ) is the action of diag(λ^s, λ^t, 1) (free on generic lines,
W28 K*2). The line ℓ_0(γ) meets C_c at the parameters a that are roots of

  P_c(a) = c a^t − γ^{v'} a^s − γ^{u'} ∈ L[a],

and λ·ℓ_0(γ) meets C_c at λ·(those roots). Let N_c be the splitting field of P_c over L.

**Lemma M1 (one curve).** Let κ_c := c^s (the orbit invariant y^s/x^t of C_c; distinct curves have distinct κ_c).
Gal(N_c/L) = S_t acting on the roots of P_c. N_c/L is unramified outside {0, ∞, γ_c*}, where γ_c* := w*/κ_c and
w* := (−1)^{t−s} s^s (t−s)^{t−s} / t^t ≠ 0. The inertia groups are generated by: a transposition over γ_c*; an
element of cycle type (s)(t−s) over 0; a t-cycle over ∞.

*Proof.*
1. *Normal form.* Fix λ ∈ L̄ with λ^s = γ^{u'−v'} and put σ := cλ^t/γ^{u'}. Substituting a = λY in P_c and dividing
   by γ^{u'} gives σY^t − Y^s − 1; with Z = 1/Y the roots of P_c are a_i = λ/Z_i, where Z_1..Z_t are the roots of
   f(Z) := Z^t + Z^{t−s} = σ. Moreover σ^s = c^s λ^{ts} γ^{−su'} = κ_c γ^{t(u'−v') − su'} = κ_c γ^{u'(t−s)−v't} = κ_c γ.
   Hence L ⊂ F̄_p(σ) (γ = σ^s/κ_c), [F̄_p(σ) : L] = s, and F̄_p(σ)/L is ramified only over γ ∈ {0, ∞}. Also
   λ^s = γ^{u'−v'} ∈ F̄_p(σ), so K := F̄_p(σ, λ) is a Kummer extension of F̄_p(σ) ramified only over σ ∈ {0, ∞}, and
   σ ∈ L(λ), so K = L(λ).
2. *Indecomposability of f* (W28, verified line by line). f'(Z) = Z^{t−s−1}(tZ^s + (t−s)). Since p > t, p ∤ s, t,
   t − s, so tZ^s + (t − s) has s simple nonzero roots Z'_1..Z'_s, each a simple critical point of f, with critical
   value f(Z'_i) = Z'_i^{t−s}(1 + Z'_i^s) = (s/t)Z'_i^{t−s}. These s values are pairwise distinct (Z'_i = ζ^iZ'_1, ζ a
   primitive s-th root of unity, gcd(t−s, s) = 1) and nonzero (Z'_i^s = −(t−s)/t ≠ −1 as p ∤ s). The only other
   finite critical point is Z = 0 (multiplicity t−s−1), value 0. If f = g∘h with 1 < deg h = b < t, pick c₀ with
   g'(c₀) = 0 (deg g' = deg g − 1 ≥ 1 because p ∤ deg g). Every root of h − c₀ is a critical point of f with value
   g(c₀); distinct critical points have distinct values, so h − c₀ = κ(Z − Z₀)^b, and Z₀ is a zero of
   f' = g'(h)h' of order ≥ 2b − 1 ≥ 3. Only Z = 0 qualifies, so h = κZ^b + c₀ and b divides every exponent of f:
   b | gcd(t, t−s) = 1. Contradiction.
3. *Group of f(Z) − σ over F̄_p(σ).* Separable (p ∤ t), tame (ramification indices ≤ t < p). By Lüroth every
   intermediate field of F̄_p(Z)/F̄_p(σ) is F̄_p(h); since Z = ∞ is the only place over σ = ∞, h can be taken to be a
   polynomial and then σ = g(h) with g a polynomial; so indecomposability gives primitivity. Over σ'_i := f(Z'_i) the
   fibre has one double point and t − 2 simple ones, so (tameness) the inertia generator is a transposition.
   Primitive + transposition ⇒ S_t (Jordan). Let M be the splitting field; Gal(M/F̄_p(σ)) = S_t.
4. *Back to L.* By step 1, N_c(λ) = M(λ) = MK (a_i = λ/Z_i, Z_i = λ/a_i). Restriction embeds Gal(MK/K) into
   Gal(N_c/L), compatibly with the bijection a_i ↔ Z_i. Gal(MK/K) ≅ Gal(M/(M ∩ K)), and M ∩ K is a Galois
   subextension of M/F̄_p(σ) unramified over every σ'_i (K is). Its group is S_t/N with N normal; if N ≠ S_t, the
   image of a transposition (inertia over σ'_i) is non-trivial, because the proper normal subgroups of S_t (1, A_t,
   and V_4 if t = 4) contain no transposition; then M ∩ K would ramify over σ'_i. So M ∩ K = F̄_p(σ), Gal(MK/K) = S_t,
   and Gal(N_c/L) ⊇ S_t, hence = S_t.
5. *Branch points.* N_c ⊂ MK. M/F̄_p(σ) is branched only over 0, ∞, σ'_1..σ'_s; K/F̄_p(σ) and F̄_p(σ)/L only over
   0, ∞. And σ'^s_i = (s/t)^s (Z'^s_i)^{t−s} = (s/t)^s(−(t−s)/t)^{t−s} = w*, so all σ'_i lie over the single point
   γ_c* = w*/κ_c. Over γ_c* the extension K/L is unramified, so the inertia of N_c/L there is the image of the inertia
   of M/F̄_p(σ) at σ'_i: a transposition of the roots.
6. *Over 0 and ∞: Newton polygons.* At γ = 0 the coefficients of a^t, a^s, a^0 in P_c have valuations 0, v', u'.
   The point (s, v') lies strictly below the segment from (0, u') to (t, 0) (height difference
   u'(t−s)/t − v' = 1/t > 0), so the Newton polygon has two edges: s roots of valuation ν_A = (u'−v')/s and t−s
   roots of valuation ν_B = v'/(t−s), ν_A − ν_B = 1/(s(t−s)). Since t(u'−v') ≡ 1 (mod s) and −sv' ≡ 1 (mod t−s),
   both fractions are in lowest terms. The residual polynomials of the two edges are binomials X^s − (unit),
   X^{t−s} − (unit) with distinct roots (p ∤ s(t−s)), so by Puiseux the tame inertia permutes the s A-roots in one
   s-cycle and the t−s B-roots in one (t−s)-cycle. At γ = ∞ (valuation −deg) the point (s, −v') lies above the segment
   from (0, −u') to (t, 0): one edge, all roots of valuation −u'/t with gcd(u', t) = 1 (u'(t−s) ≡ 1 mod t): one
   t-cycle. ∎

**Lemma M2 (k curves).** For distinct c_1..c_k ∈ F_p^* (distinct curves), the compositum N = N_{c_1}⋯N_{c_k} has
Gal(N/L) = S_t^k. The ramification index of N over γ = 0 is exactly s(t−s).

*Proof.* Induction on k. Let A = N_{c_1}⋯N_{c_{k−1}} (group S_t^{k−1}), B = N_{c_k}. Gal(AB/L) is the fibre
product of Gal(A/L) and Gal(B/L) over Gal(E/L), E = A ∩ B (Goursat). If E ≠ L, Gal(E/L) is a non-trivial quotient
of S_t; the kernel is a proper normal subgroup of S_t, which contains no transposition, so the image of the inertia
generator of B over γ_{c_k}* is non-trivial and E/L is ramified over γ_{c_k}*. But A is unramified over γ_{c_k}*
(its branch points are 0, ∞, γ_{c_i}*, i < k, all ≠ γ_{c_k}* since the κ_{c_i} are distinct), hence so is E ⊂ A. Contradiction; E = L and
Gal(N/L) = S_t^k. Over 0 the inertia of N is cyclic (tame: |S_t^k| is prime to p) and projects onto each factor's
inertia, which has order lcm(s, t−s) = s(t−s); so its order is s(t−s). ∎

*Arithmetic = geometric.* All P_c are defined over F_p(γ); the geometric group is already the full S_t^k, so the
arithmetic group (between geometric and S_t^k) is S_t^k as well.

## 3. The curve X_{c⃗}, the character sums, Theorem B with constants

### 3.1 Reduction

For a curve sequence c⃗ = (c_1..c_j) (curve c used j_c times; k distinct curves) and characters χ_l = χ^{m_l} of
F_p^*/D_e (χ a fixed character of exact order e), Fourier expansion 1[[a] ∈ B_c] = Σ_ψ B̂_c(ψ)ψ(a),
B̂_c(ψ) = e^{−1}Σ_{b∈B_c} ψ̄(b), and the parametrisation λ·ℓ_0(γ) give

  M_j(S_0) = n^{−1} Σ_{c⃗} Σ_{m⃗ : Σm_l ≡ 0 (e)} Π_l B̂_{c_l}(χ^{m_l}) · T(c⃗, m⃗),
  T(c⃗, m⃗) := Σ_{γ∈F_p^*} Σ_{a⃗} χ(Π_l a_l^{m_l}),

where a⃗ runs over ordered tuples of pairwise distinct roots in F_p^* (a_l a root of P_{c_l}). The sum over λ
contributes n·1[Σ m_l ≡ 0] because the roots of λ·ℓ_0(γ) are λ times those of ℓ_0(γ). (This replaces the
"a_1 = 1" normalisation of memo (B2); no s-th roots are needed.)

**The curve.** Let G_X ≤ S_t^k be the stabiliser of an ordered tuple of j distinct roots (j_c of them for curve
c). X = X_{c⃗} is the smooth projective curve over F_p with function field N^{G_X}, and π: X → P¹_γ has degree
D = Π_c (t)_{j_c} ≤ t^j. If every j_c ≤ t, S_t^k acts transitively on such tuples, so X is geometrically irreducible
(Lemma M2). If some j_c > t, the tuple set is empty and T = 0.

### 3.2 Lemma W (genus, points, character sums)

Assume p > t, every j_c ≤ t, and p ≥ (2j+3)².
- (W1) 2g_X − 2 ≤ kD ≤ jD. *Proof:* Riemann–Hurwitz, tame (inertia orders divide |S_t^k|, prime to p): branch points
  ⊂ {0, ∞, γ_{c}* (c ∈ c⃗)}, k + 2 of them, each contributing Σ_{P|b}(e_P − 1) ≤ D − 1; so
  2g − 2 ≤ −2D + (k+2)(D−1) < kD.
- (W2) The zeros and poles of every a_l lie over γ ∈ {0, ∞} (for γ ∈ F̄_p^* the coefficients of P_c are finite and
  nonzero, so its roots are in F̄_p^*). So N := #supp div(Π a_l^{m_l}) ≤ 2D and **2g − 2 + N ≤ (j+2)D ≤ (j+4)t^j**.
- (W3) Over γ ∈ F_p^* \ {γ_c*} the fibre of π is étale and Frobenius-equivariantly in bijection with the tuples a⃗,
  so the F_p-points over such γ are exactly the tuples with all a_l ∈ F_p^*. The fibres over 0, ∞ and the k points
  γ_c* contain ≤ (k+2)D points of X; the tuples counted by T over the γ_c* are ≤ kD.
- (W4) *Trivial m⃗:* Weil gives |#X(F_p) − p − 1| ≤ 2g√p ≤ (jD + 2)√p, hence
  |T − p| ≤ (jD + 2)√p + (2j + 2)D + 1 ≤ (j+4)D√p.
- (W5) *Non-trivial m⃗* (not all m_l ≡ 0 mod e), assuming non-degeneracy (Lemma N): the Weil bound for
  multiplicative character sums on curves (Riemann hypothesis for the Kummer cover z^e = F; the L-function has degree
  2g − 2 + N when F is not a constant times an e-th power in F̄_p(X)) gives
  |Σ_{P∈X(F_p)\supp} χ(F(P))| ≤ (2g−2+N)√p, F = Π a_l^{m_l}; with (W3),
  |T| ≤ (j+2)D√p + 2(j+1)D ≤ (j+4)D√p.

### 3.3 Lemma N (non-degeneracy)

**Lemma N.** Let j ≤ 2t, every j_c ≤ t, Σ m_l ≡ 0 (mod e), and suppose F = Π_l a_l^{m_l} = κ G^e with
G ∈ F̄_p(X), κ constant. Then either all m_l ≡ 0, or j = 2t, exactly two curves c ≠ c' are full (j_c = j_{c'} = t),
m_l ≡ a on the roots of c and m_l ≡ −a on the roots of c'. In the latter case F is constant on X.

*Proof.* Pass to N ⊇ F̄_p(X); F = κG^e there too. Let P be a place of N over γ = 0, normalised so that
ord_P(γ) = s(t−s) (Lemma M2). By Lemma M1 step 6, ord_P(a) = (u'−v')(t−s) for the s "A-roots" of each curve at P and
v's for the t−s "B-roots"; the difference is u'(t−s) − v't = 1. So
ord_P(F) = v's Σ_l m_l + Σ_{l : a_l is an A-root at P} m_l ≡ Σ_{l ∈ A(P)} m_l (mod e), and this must be ≡ 0 for every
P. Replacing P by gP (g ∈ S_t^k) replaces the A-sets by their g-images, so the condition holds for **every** k-tuple
(A_c) of s-subsets of the roots of the curves. Put m(x) = m_l if x = a_l is marked, m(x) = 0 if x is an unmarked
root. For one curve, 1 ≤ s ≤ t − 1 lets us exchange one element: A = A_0 ∪ {x}, A' = A_0 ∪ {y} with |A_0| = s − 1
and x, y ∉ A_0 (possible because s + 1 ≤ t), giving m(x) ≡ m(y). So m is constant on the roots of each curve; it is 0
unless the curve is full. With f full curves of common values a_1..a_f: Σ m_l ≡ t Σ a_i ≡ 0 and the A-condition gives
s Σ a_i ≡ 0, so Σ a_i ≡ 0 (gcd(s,t) = 1). For j ≤ 2t − 1, f ≤ 1 and all m ≡ 0. For j = 2t, f ≤ 2 and f = 2 forces
a_2 ≡ −a_1. In that case F = (Π_{roots of c} a)^{a}(Π_{roots of c'} a)^{−a} with exponents lifted to integers, and
the product of the t roots of P_c is (−1)^{t+1}γ^{u'}/c, so the ratio of the two products is c'/c — constant. ∎

*Correction to memo (B5).* The memo stated ord_P(Z) = 1 for the small roots on the ρ-line without fixing the
ramification of the Galois closure. That is not automatic: if the closure had ramification index E over 0, the
congruences would read (E/(t−s))·Σ ≡ 0 and could be empty when e | E/(t−s). Lemma M2 computes E exactly
(s(t−s) over γ), which is what makes the valuation step valid. The memo's conclusion stands.

*Check* (`scripts/deepen_charsum.py`, `out/deepen_charsum.txt`): 12 configurations × p ∈ {397, 733}, (s,t) ∈
{(1,2), (1,3), (2,3), (1,4), (2,5)}, e ∈ {3, 4, 6}. Non-degenerate: |T − main|/(D√p) ≤ 0.26 against the bound
j + 4. Trivial m⃗: |T − p|/(D√p) ≤ 0.07. Degenerate (j = 2t, exponents (a, a, −a, −a) for t = 2 and
(a,a,a,−a,−a,−a) for t = 3): |T|/√p = 19.67, 19.88 at p = 397 (√p = 19.92) and 26.89, 23.93 at p = 733 (√p = 27.07),
i.e. |T| ≈ p·|cos|; the same curves with exponents (a, −a, a, −a) give T = 0. Lemma N is sharp.

### 3.4 Theorem B (explicit) and Proposition B+

**Theorem B.** p > t prime, e | p − 1, S_0 an H_{s,t}^{(e)}-invariant set of torus points, μ = |S_0|/(p−1),
1 ≤ j ≤ t, p ≥ (2j+3)². Then |M_j(S_0) − μ^j| ≤ 5(j+4) t^j e^{j−1} μ^j p^{−1/2}.

*Proof.* Split M_j by m⃗.
- m⃗ ≡ 0: B̂_c(1) = β_c and Σ_{c⃗} Π β_{c_l} = μ^j (all c⃗ have j_c ≤ j ≤ t). By (W4),
  |n^{−1}Σ_{c⃗}Πβ·T − μ^j| ≤ μ^j((j+4)t^j√p + 1)/n.
- m⃗ ≢ 0: Lemma N (j ≤ t ≤ 2t − 1) and (W5) give |T| ≤ (j+4)t^j√p. With ν(ψ) := Σ_c |B̂_c(ψ)| ≤ μ and, by
  Parseval Σ_ψ|B̂_c(ψ)|² = β_c, Cauchy–Schwarz and #{c : β_c > 0} ≤ eμ: Σ_ψ ν(ψ) ≤ Σ_c √(eβ_c) ≤ eμ. Summing over
  c⃗ and m_1..m_{j−1} (m_j is determined): Σ |Π B̂| ≤ (Σ_ψ ν)^{j−1} max ν ≤ e^{j−1}μ^j.
- Total: ≤ μ^j[(j+4)t^j(1 + e^{j−1})√p + 1]/(p−1) ≤ 5(j+4)t^je^{j−1}μ^j p^{−1/2} (using √p/(p−1) ≤ 2/√p). ∎

**Proposition B+.** Same hypotheses but t < j ≤ 2t, p ≥ (2j+3)². Let mod_j := j![z^j] Π_c e_t(β_c z),
e_t(x) = Σ_{i≤t} x^i/i! (the j-th factorial moment of Σ_c Bin(Fix(π_c), β_c), π_c independent uniform in S_t).
Then M_j = mod_j + Δ_j + O(5(j+4)t^je^{j−1}μ^j p^{−1/2}), with Δ_j = 0 for j ≤ 2t − 1 and, for j = 2t,

  Δ_{2t} = C(2t,t) Σ_{c<c'} (E_{cc'} − β_c^tβ_{c'}^t),  E_{cc'} = e^{1−2t}#{(b⃗, b⃗') ∈ B_c^t × B_{c'}^t :
  Σb_i − Σb'_i = κ_{cc'} in Z_e},

κ_{cc'} the class of the constant of Lemma N. In particular 0 ≤ E_{cc'} ≤ min(β_c^tβ_{c'}^{t−1}, β_c^{t−1}β_{c'}^t).

*Proof.* As for Theorem B; trivial m⃗ now give Σ_{c⃗ : j_c ≤ t}Πβ = mod_j (the tuples with some j_c > t have T = 0).
Non-trivial m⃗ are non-degenerate for j ≤ 2t − 1 (Lemma N). For j = 2t the degenerate m⃗ have T = χ^a(κ)·#{tuples}
= χ^a(κ)(p + O(D√p)) by (W4); summing B̂_c(χ^a)^t B̂_{c'}(χ^{−a})^t χ^a(κ_{cc'}) over a (including a = 0) gives E_{cc'},
and each unordered pair occurs in C(2t,t) curve sequences. ∎

*Check* (`scripts/run_deepen_model.sh` → `out/deepen_model_moments.txt`, exact counts over all generic lines;
p = 2521, 1009; (s,t) ∈ {(1,2), (1,3), (2,3)}; e ∈ {1, 4, 12, 36}; whole, fractional and mixed profiles). See §8.

## 4. Theorem D (complete)

**Theorem D.** There is an absolute p0 such that for primes p ≥ p0, coprime 1 ≤ s < t < p, e | p − 1, every
H_{s,t}^{(e)}-invariant (1..C)-set of PG(2,p) satisfies

  C ≥ min{ (t − 1)/ℯ²,  (1/25)·log p / log(t e log p),  (p − 1)/(et) }.

*Proof.* Suppose C is below all three. Side orbits of H have ≥ n/(e·max(s, t, t−s)) ≥ (p−1)/(et) > C points,
so S ∩ sides ⊂ V and all generic loads come from S_0 = S ∩ torus; they lie in [1, C], and μ = M_1 ≤ C.
Let J be the least odd integer with J + 1 ≥ ℯ²C; then J ≤ ℯ²C + 1 ≤ t (first term) and J ≤ 9C.
*Bonferroni.* For an integer X ≥ 0, Σ_{i=0}^{J}(−1)^i C(X, i) = (−1)^J C(X−1, J) ≤ 0 if X ≥ 1 and = 1 if X = 0
(J odd). Averaging over generic lines: 0 = P(load = 0) ≥ Σ_{i=0}^J (−1)^i M_i/i!.
*Main part.* Taylor: |e^{−μ} − Σ_{i≤J}(−μ)^i/i!| ≤ μ^{J+1}/(J+1)! ≤ (ℯμ/(J+1))^{J+1} ≤ ℯ^{−(J+1)} ≤ ℯ^{−ℯ²C}, so
Σ_{i≤J}(−μ)^i/i! ≥ ℯ^{−C} − ℯ^{−ℯ²C} ≥ ℯ^{−C}/2.
*Error.* By Theorem B (i ≤ J ≤ t, p ≥ (2J+3)², true since C < log p): Σ_{i=1}^J |M_i − μ^i|/i! ≤
5(J+4)·ℯ·(teC)^J p^{−1/2} (teC ≥ 1, Σ1/i! ≤ ℯ).
*Contradiction* unless √p ≤ 10ℯ(J+4)ℯ^C(teC)^J, i.e. ½ log p ≤ log(10ℯ(9C+4)) + C + 9C log(teC). With
C ≤ (1/25) log p / log(te log p) and C ≤ log p: 9C log(teC) ≤ (9/25) log p, C ≤ (1/25) log p, and the first term is
O(log log p). So the right side is ≤ 0.4 log p + O(log log p) < ½ log p for p ≥ p0. ∎

**Robust growth form (D_rob).** If S is a (1..C)-set and η_H(S) ≤ ℯ^{−C}/(8C(C+1)) (η_H as in S2-conjecture
§5: η = 1 − (|H||S|)^{−1}Σ_{h∈H}|S ∩ hS|), the same bound holds (same constant 1/25; only the absolute p0 changes). *Proof:* Lemma R
(S2-conjecture memo §5.1, field-free) gives an H-invariant A with loads ≤ C missing ≤ C(C+1)ηN ≤ ℯ^{−C}N/8
lines, N = p² + p + 1; A ∩ sides ⊂ V as above; so P(generic load of A = 0) ≤ ℯ^{−C}/4 for p large, and the
Bonferroni inequality reads ℯ^{−C}/4 ≥ ℯ^{−C}/2 − error; the same computation with ℯ^{−C}/4 in place of ℯ^{−C}/2 (this changes log(10ℯ(J+4)) by log 2). ∎

**Comparison (unchanged from memo).** K*e: e·t = o(log p). D: t → ∞ with log(te) = o(log p). Neither covers
bounded t ≥ 2 with e ≥ p^δ; Cor. C (memo) and Theorems E, F below do, for fixed C.

## 5. The robust lemma (S2-conjecture Lemma R + R2 + Theorem B)

**Lemma H (Hamming ⇒ defect).** If A' is H-invariant then η_H(S) ≤ |S Δ A'|/|S|.
*Proof.* |S \ hS| ≤ |S \ A'| + |A' \ hS| = |S \ A'| + |h(A' \ S)| = |S Δ A'|, so |S ∩ hS| ≥ |S| − |SΔA'| for
every h ∈ H; average. ∎

**Theorem R\*.** Fix C ≥ 4, j0 = j0(C) (memo §4: 4, 6, 8 for C ≤ 7, ≤ 11, ≤ 14) and ε > 0. There are
δ(C) > 0 and p1(C, ε) such that for primes p ≥ p1: no (1..C)-set S of PG(2,p) satisfies |S Δ A'| ≤ δ(C)·p for
some set A' invariant under a conjugate of H_{s,t}^{(e)} with j0 ≤ t and t^{j0}e^{j0−1} ≤ p^{1/2−ε}. One may take
δ(C) = ξ(C)/(C(C+1)), ξ(C) > 0 the compactness constant of Lemma R2.
*Proof.* |S| ≥ p + 1 (a blocking set), so Lemma H gives η_H(S) ≤ δ(C). Lemma R (a)–(c): A = {P : m_S(P) >
C|H|/(C+1)} is H-invariant, has all loads ≤ C and misses ≤ C(C+1)δ(C)N = ξ(C)N lines. Lemma R2 (whose step 3 is
Theorem B above, now with explicit constants) says no such A exists for p ≥ p1. ∎

*Values.* ξ(C) is not explicit (compactness); the S2-conjecture LP grid gives ξ*(4) = 0.375, ξ*(5) = 0.196,
ξ*(7) = 0.033 (illustration only), i.e. δ(4) ≈ 0.019. In the growth form (D_rob) the tolerance is explicit:
η ≤ ℯ^{−C}/(8C(C+1)).

**What R\* is and is not.** It is the "robust S1" that Theorem CH of S2-conjecture needs, now resting only on
proved statements (Lemma M1/M2/N, Theorem B, j0 certificate). It does not supply the conjecture S2-AI (that every
(1..C)-set is close to such an A'), which is where the route to a proof stops (§9).

## 6. The excluded regimes

### 6.1 Widths t = 2, 3 at index e ≫ log p

Here j0(C) ≥ 4 > t, so Theorem B alone gives too few Poisson moments. Proposition B+ gives the moments up to 2t
exactly in terms of the profile (β_c). Write w = Σ_c (β_c/μ)δ_{β_c} (a probability measure on [0,1]) and
m_i = E_w[b^i], so P_k := Σβ_c^k = μ m_{k−1}. Then (λ_k = [x^k] log e_t(x))

  mod_j = μ^j + Σ_{k=t+1}^{j} j!/(j−k)! λ_k P_k μ^{j−k}  (j ≤ 2t+1; products of two P's start at degree 2t+2),

and Δ_{2t} ∈ [−C(2t,t)Σ_{c<c'}β_c^tβ_{c'}^t, C(2t,t)·½Σ_{c≠c'}β_c^tβ_{c'}^{t−1}] ⊂ [−½C(2t,t)μ²m_{2t−2},
½C(2t,t)μ²m_{2t−3}] (Jensen m_{t−1}² ≤ m_{2t−2}; Chebyshev m_{t−1}m_{t−2} ≤ m_{2t−3}). For t = 2:
M_3 = μ³ − μm_2, M_4 ∈ μ⁴ − 4μ²m_2 + 3μm_3 + [−3μ²m_2, 3μ²m_1] (coefficient 3, corrected after review_deepen.md;
the LP script always used the correct series). For t = 3: M_4 = μ⁴ − μm_3,
M_5 = μ⁵ − 5μ²m_3 + 4μm_4, M_6 = mod_6 + [−10μ²m_4, 10μ²m_3].

**Theorem E (fractional profiles).** Fix C ≥ 4, ε > 0, j0 = j0(C), and t with 2t ≥ j0. There are θ(C) > 0 and
p2(C, ε) such that for p ≥ p2 no H_{s,t}^{(e)}-invariant (1..C)-set with Σ_cβ_c² ≤ θ(C)·μ exists when
t^{j0}e^{j0−1} ≤ p^{1/2−ε}. Concretely: **t = 2 covers C ≤ 7, t = 3 covers C ≤ 11, t = 4..7 cover C ≤ 14.**
*Proof.* As in Cor. C, S ∩ sides ⊂ V and loads of S_0 lie in [1, C]. For k ≥ 2, P_k ≤ Σβ² = μθ, and
m_i ≤ m_1 = θ for i ≥ 1, so by B+ |M_j − μ^j| ≤ K_j(C)θ + o(1) for all j ≤ j0 ≤ 2t (K_j explicit polynomials
in C). The set of laws on {1..C} is compact and the j0 certificate is an open condition, so for θ ≤ θ(C) and p
large the moment vector cannot be that of a law on {1..C}. ∎

Theorem E needs only Σβ_c²/μ small, i.e. no positive proportion of S_0 sits on curves that S fills to a positive
fraction. This is the typical situation when e → ∞ (S_0 is a union of ≍ Ce H-orbits).

**Theorem F (all profiles, widths 2 and 3).** For primes p ≥ p3(ε):
- (F2) t = 2 (H = H_{1,2}^{(e)}, conics), e ≤ p^{1/6−ε}: no H-invariant (1..4)-set.
- (F3) t = 3 (s ∈ {1, 2}, cubics), e ≤ p^{1/6−ε}: no H-invariant (1..6)-set; e ≤ p^{1/8−ε}: no (1..7)-set.
**Label: solid (numerical certificate).** The proof is complete except that the infeasibility of the outer LP is
verified in floating point on a μ-grid of step 0.01 (0.002 for t = 2), not certified exactly.
*Proof.* Loads of S_0 lie in [1, C] (sides as before). By B+ (with j ≤ 4 for F2 and the first part of F3, j ≤ 5 for
the second part; errors o(1) in the stated ranges of e), the generic-load law is a law π on {1..C} whose factorial
moments satisfy the relations above for some (μ, m_1, …) in the moment space of measures on [0,1]. Replace that
moment space by its Hausdorff outer approximation (m_0 = 1, all finite differences E[b^i(1−b)^k] ≥ 0, i + k ≤ 2t+2):
infeasibility of the relaxed LP implies infeasibility of the true problem. `scripts/deepen_lp_small_width.py`
(`out/deepen_lp_t2*.txt`, `out/deepen_lp_t3*.txt`):

| t | moments used | C infeasible for all μ (outer) | first feasible C, μ-range (outer / inner grid) |
|---|---|---|---|
| 2 | j ≤ 3 | C ≤ 3 | C = 4 at μ = 2 only (the q = 27 law) |
| 2 | j ≤ 4 (with Δ) | **C ≤ 4** | C = 5: [2.28, 3.15] / [2.29, 3.15] |
| 3 | j ≤ 4 | **C ≤ 6** | — |
| 3 | j ≤ 5 | C ≤ 6; C = 7 only at μ = 3 | C = 8: [3.00, 3.57] |
| 3 | j ≤ 6 (with Δ) | C ≤ 6; C = 7 only at μ = 3 | C = 8: [3.00, 3.53]; C = 12 first feasible for fractional profiles |

At C = 7, t = 3, the outer LP is feasible only at μ = 3 (also infeasible at μ = 2.9999 and 3.0001, with
moments j ≤ 5 and with j ≤ 6; `out/deepen_lp_residual.txt`), and there min m_1 = 1, i.e. w = δ_1: every curve met by S_0 is whole. By compactness a
(1..7)-set at large p has μ = 3 + o(1) and Σ_c β_c(1 − β_c) = o(1), so S_0 is within o(p) points of a union W of
three whole cubic curves y^s = c x^3 (the curves with β_c ≥ ½ have total deficit o(1); the others total mass o(1)).
W ∪ V is AGY's class: by the *proof* of AGY Thm 3.1 (Entin Thm 3.2, eqs. (3.1)–(3.2); three reflexive cubics, p > 3,
total degree 9), or internally by Lemma M2 + Lemma W (generic zero-load density 1/27 + O(p^{−1/2}), deepen2.md §3.3),
at least c·p² lines miss W ∪ V for p large (the bare statement of Thm 3.1 gives only one empty line), while the o(p) extra points lie on o(p²) lines. So some line misses S. ∎
The LP feasible point at μ = 3 is the law (1/3, 0, 1/4, 1/3, 0, 0, 1/12) on {1..7} with m ≡ 1: three whole cubics
have the moments of a {1, 3, 4, 7}-law up to order 6, but not the right zero mass.

*Check of B+ at small primes* (§8): the model is accurate to 1–3 % at p = 2521 for j ≤ 2t − 1.

### 6.2 Small subgroups: |H| ≤ p^{5/6} (index e ≥ p^{1/6})

The error e^{j−1}t^j/√p of Theorem B is useful only for j ≤ 3 when e ≥ p^{1/6}.

**Proposition 3M.** Let t ≥ 3, p^{1/6} ≤ e ≤ p^{1/4−ε}t^{−3/2}, p large. (i) Every H_{s,t}^{(e)}-invariant
(1..4)-set has generic-load law within o(1) of (2/3)δ₁ + (1/3)δ₄ and μ = 2 + o(1). (ii) Every invariant (1..5)-set
has μ ∈ [2, 2.6507] + o(1). *Proof.* Theorem B with j ≤ 3 gives three Poisson moments up to o(1). The exact
certificate (memo `out/poisson_cert_4_12.txt`) says: on {1..4} the moment vector (μ, μ², μ³) is realised only at
μ = 2, by the unique law (2/3, 0, 0, 1/3) (4 equations, 4 unknowns, Vandermonde-type matrix); on {1..5} only for
μ ∈ [2, 2.6506292]. Compactness. ∎ Statement (i) is a structure theorem, not an exclusion: the q = 27 sets realise
exactly this law (§7). Excluding it needs one more moment.

**Why the e-dependence is real, and where it must break.** In Theorem B the loss e^{j−1} is the L¹ norm of the
Fourier coefficients Σ_ψ ν(ψ) ≤ eμ, attained when every curve carries one class (β_c = 1/e). For e ≍ p/C the
group H has bounded order and invariance is no restriction at all, so a bound of the form "Poisson moments up to j0
for every e" would prove c(PG(2,p)) → ∞ outright. Any extension in e must therefore stop at some power p^{1−δ}.
**Heuristic (not proved):** for each class tuple b⃗ the Kummer covers a_l = b_l z_l^e of X have Frobenius traces
that behave like independent random variables (Katz-type equidistribution of the family in b⃗), which would give
error ≍ t^j e^{(j−1)/2}p^{−1/2} and extend Cor. C to e ≤ p^{1/(j0−1)−ε} (|H| ≥ p^{2/3+ε} at C ≤ 7). The tools
for this are monodromy computations for the family of Kummer covers of X; not attempted here.
Status: |H| ≤ p^{3/4} (t ≥ 3) and |H| ≤ p^{5/6} (t ≥ 4, C ≥ 5) remain **open**.

## 7. q = 27 and q = 3^r (review edits 1 and 2)

Exact counts (`scripts/deepen_q27_sets.py`, `out/deepen_q27_sets_small.txt`, `out/deepen_q27_sets_243.txt`), all
lines of PG(2,q), S = (two torus orbits) ∪ V:

| q | H_{1,3}: {y = ±x³} | H_{1,5}: {y = ±x⁵} | H_{2,5}: {y² = ±x⁵} | H_{2,5}: {y² = ±νx⁵}, ν non-square |
|---|---|---|---|---|
| 9 | 16 empty lines | loads [1, 9]: blocking (generic {1: 16, 2: 48}) | 16 empty | 16 empty |
| 27 | **(1..4)**, 55 pts, generic {1: 468, 4: 208} | **(1..4)**, 55 pts, {1: 468, 4: 208} | **(1..4)**, same | **(1..4)**, same |
| 31, 37 | 120, 144 empty | 180, 144 empty | 60, 72 empty | 60, 72 empty |
| 243 | **(1..4)**, {1: 39204, 4: 19360} | 9680 empty, loads 0..6 | 9680 empty, loads 0..4 | 9680 empty, loads 0..4 |

- At q = 27, −1 is a non-square, so the last column (ν non-square) is the same set as the column c = ±1.
- The q = 27 sets for H_{1,5} and H_{2,5} are a small-q coincidence: at n = 26, 27 ≡ 1 (mod 26), so the exponent
  classes {0,1,5}, {0,1,8} contain Frobenius twists of other representations (review: {0,2,9}, {0,7,9};
  {0,3,5}, {0,3,7}). At q = 243 they are not blocking. H_{1,5} is tame in characteristic 3 (3 ∤ 5·4).
- **Failure mode for them.** Theorem B is stated for primes and uses p > t (Lemma M1 step 2 needs p ∤ deg g; step 3
  needs tameness). At q = 27 and t = 5 > 3 even the tame case gives an error term t^j D/√q with D/√q ≥ 5^4/5.2 ≫ 1
  at j = j0(4) = 4: the statement is vacuous. So nothing in this note says anything at q = 27.
- **H_{1,3} at q = 3^r** (the two-graph family, stable in r): t = 3 = char. For c x³ − αx − β over the (α, β)-family
  the geometric monodromy is AGL(1,3) ≅ S_3 (roots differ by the roots of the additive polynomial cx³ − αx), not
  Z/3. For the two curves c = ±1 the geometric quadratic resolvents (√(α/c)) coincide, so the pair has monodromy of
  index 2 in S_3 × S_3: this is exactly where Lemma M2 fails (the transposition-ramification argument is unavailable,
  the covers being wild with coinciding branch data). The Frobenius signs of the two resolvents are opposite because
  −1 is a non-square for r odd, which gives loads in {1, 4} only. At primes the same pair has group S_3 × S_3 and
  leaves lines empty (q = 31, 37 above).
- Relation to Theorem F: the q = 27 law (2/3)δ₁ + (1/3)δ₄ satisfies the three Poisson moments; it is excluded at
  primes only by the fourth (t = 2: through Δ; t ≥ 4: Poisson; t = 3: M_4 = μ⁴ − μm_3).

## 8. Numerics

- **Lemma W/N** (`out/deepen_charsum.txt`): see §3.3.
- **Proposition B+** (`out/deepen_model_moments.txt`, exact counts over all generic lines). p = 2521 and 1009,
  (s,t) ∈ {(1,2), (1,3), (2,3)}, e ∈ {1, 4, 12, 36}, profiles whole:3 (Σβ²/μ = 1), frac:3e (random H-orbits) and
  mixed (two whole curves plus e + 1 random orbits); 72 runs. Ratio M_j/mod_j for j ≤ 2t − 1:
  p = 2521: t = 2: 0.992–1.001; (1,3): 0.967–1.037; (2,3): 0.949–1.059. p = 1009: 0.985–1.003; 0.831–1.085;
  0.967–1.096. The spread shrinks from p = 1009 to 2521, as the error O(t^je^{j−1}p^{−1/2}) predicts (this error
  is ≥ 1 in absolute terms at these p, so the test is qualitative). Examples at p = 2521: t = 3, three whole
  cubics: M_4 = 77.70 vs model 78 (Poisson 80.87), M_5 = 205.8 vs 210 (Poisson 242.5); t = 3, e = 36, 108 random
  orbits (Σβ²/μ = 0.03): M_4..M_6 = 81.02, 243.96, 736.75 vs model 81.00, 243.00, 728.99 (≈ Poisson, as Theorem E
  uses). j = 2t: M_{2t}/mod_{2t} ∈ [0.89, 1.14] at p = 2521; the band contains M_{2t} in 16/36 runs at p = 2521,
  the misses being within the same O(t^{2t}e^{2t−1}/√p) error (18 of the 20 misses at t = 3, where t^{2t} = 729).
  Zero-load fraction: 0.0494 vs ℯ^{−μ} = 0.0498 for fractional profiles; 0.128 (t = 2) and 0.036 (t = 3) for
  three whole curves.
- **q = 9, 27 control** (same script, 8 runs): the model fails, as it must (Theorem B is for primes, and t^j/√q ≫ 1):
  q = 27, t = 3, two whole cubics: M_4, M_5, M_6 = 7.38, 0, 0 against model 14, 20, 20; q = 27, t = 2, random
  orbits: M_4/mod_4 = 0.36; q = 9: ratios down to 0.10 at j = 4. (Part of the gap at j = 1 is the factor
  (q−2)/(q−1) from lines through vertices.)
- **LP**: §6.1 table. Runtime: ~ 8 min.

## 9. The citable lemma

> **Lemma (split-torus-invariant bounded-load blocking sets; restricted class).** Let C ≥ 4 and ε > 0. There is
> p*(C, ε) such that for every prime p ≥ p* and every subgroup H of the diagonal torus of PGL(3, p) the following
> holds. Write the cyclic part of H (index ≤ C in H, Theorem A of memo.md) as the index-e subgroup of
> {diag(a^s, a^t, 1)} with gcd(s,t) = 1 and t minimal. If **one** of
> (a) j0(C) ≤ t and t^{j0}e^{j0−1} ≤ p^{1/2−ε} (C ≤ 14; j0 = 4, 6, 8 for C ≤ 7, 11, 14),
> (b) C ≤ 4, t = 2 and e ≤ p^{1/6−ε}, or C ≤ 7, t = 3 and e ≤ p^{1/8−ε} (numerical LP certificate),
> (c) 2t ≥ j0(C), t^{j0}e^{j0−1} ≤ p^{1/2−ε}, and the profile satisfies Σβ_c² ≤ θ(C)μ,
> (d) C < min{(t−1)/ℯ², (1/25)log p/log(te log p), (p−1)/(et)},
> holds, then no H-invariant point set meets every line of PG(2,p) in between 1 and C points. Moreover in case (a)
> no (1..C)-set lies within Hamming distance δ(C)p of an H-invariant set (δ(C) > 0, Theorem R*).
> The case "e and t bounded" is Asgarli–Ghioca–Yip (arXiv:2510.15332, Thm 3.1/1.3); the content of the lemma is
> e → ∞ or t → ∞. It uses p prime through Lemma M1 (p > t). Its analogue over q = 3^r fails for the two-graph family (H_{1,3}), where
> p > t is violated; the lemma is asymptotic in p prime and says nothing at q = 27 (§7).

Proof: (a) memo Cor. C with Theorem B of §3; (b) Theorem F; (c) Theorem E; (d) Theorem D; robust part Theorem R*.
Reduction from H to its cyclic part: memo Theorem A (A2: index ≤ C; invariance passes to subgroups).

## 10. Labels, novelty, route

- **Solid:** Lemmas M1, M2, W, N; Theorem B (explicit); Proposition B+; Theorem D and D_rob; Lemma H; Theorem R*;
  Theorem E; Proposition 3M; §7 counts.
- **Solid (numerical certificate):** Theorem F (outer LP infeasibility on a μ-grid; exact certification not done).
- **Heuristic:** the e^{(j−1)/2} conjecture of §6.2.
- **Data:** §8 moment tests.
- **Open:** |H| ≤ p^{3/4} for every width; |H| ≤ p^{5/6} at C ≥ 5; widths t = 2, 3 for C ≥ 5 resp. 8 with
  non-fractional profiles; widths ≥ p^{1/8}; Singer subgroups.
- **Novelty:** Lemma N with the exact degeneracy classification at j = 2t, Proposition B+, Theorems E, F, R* and
  the explicit Theorem D are **not found in the repo / literature read**. Lemma M1 is classical in substance
  (S. D. Cohen 1980 for trinomials; recalled, not re-read); M2 is the standard Goursat/branch-point argument (as in
  W1-C01, W4, W25). The moment-LP + Bonferroni scheme is W28 §4 Prop. S; Theorem B is the unconditional split-torus
  analogue of W28 Conjecture J_j. AGY (arXiv:2510.15332) is cited throughout; it treats the bounded case only.
- **ROUTE TO PROOF: no.** Every statement is about sets (nearly) invariant under a large split-torus subgroup; the
  bridge "bounded loads ⇒ near-invariance" (conjecture S2-AI) is unproved, and Theorem B shows that membership in
  the class already forces random-like statistics, so the class excludes itself for the same reason random sets
  fail. The window |H| ≤ p^{3/4} is untouched, and at |H| = O(1) the class is everything.

## Files

- `scripts/deepen_charsum.py` — Lemma W/N character sums; `out/deepen_charsum.txt`.
- `scripts/deepen_model_moments.py`, `scripts/run_deepen_model.sh` — Proposition B+; `out/deepen_model_moments.txt`.
- `scripts/deepen_lp_small_width.py` — Theorem F/E LP; `out/deepen_lp_t2.txt`, `out/deepen_lp_t2_J3.txt`,
  `out/deepen_lp_t3.txt`, `out/deepen_lp_t3_J4.txt`, `out/deepen_lp_t3_J5.txt`.
- `scripts/deepen_lp_residual.py` — the μ = 3 residual at t = 3, C = 7; `out/deepen_lp_residual.txt`.
- `scripts/deepen_q27_sets.py` — exact line loads at q = 9, 27, 31, 37, 243; `out/deepen_q27_sets_small.txt`,
  `out/deepen_q27_sets_243.txt`.

## TRIED_LOG entry draft

```
### W59-S1-torus-deep — Split-torus invariant sets: complete monodromy step, explicit moments, small widths
- **Wave / dir:** wave 59, notes/research/2026-12-13_wave59_s1_torus_invariant (deepen.md)
- **Direction:** NO (structured class, Strategy 1), restricted-class result
- **Method & exact parameters:** rational section l0(gamma) = (gamma^v', gamma^u'); trinomial monodromy S_t with
  Newton-polygon inertia ((s)(t-s)-cycle at 0, t-cycle at infinity, transposition at w*/c^s), compositum S_t^k by
  Goursat + ramification, ramification index s(t-s) over 0; Riemann-Hurwitz 2g-2+N <= (j+2)t^j; character-sum
  non-degeneracy for j <= 2t-1, exact degeneracy (two full curves, exponents a,-a, constant character) at j = 2t;
  Theorem B with A_j = 5(j+4); Bonferroni with c0 = 1/25; Lemma R + R2 + Hamming lemma; non-Poisson LP with
  profile moments m_i = E_w b^i (Hausdorff outer relaxation, HiGHS, mu-grid 0.01) for t = 2, 3.
  Tests: 24 character sums at p = 397, 733; model moments at p = 1009, 2521, e in {1,4,12,36}; q = 9, 27, 243 sets.
- **Outcome:** Solid: K*3 complete; Thm B explicit; Prop B+ (moments to 2t with additive-energy term); Thm D
  (C >= min((t-1)/e^2, log p/(25 log(te log p)), (p-1)/(et))); Thm R* (Hamming-robust Cor C); Thm E (fractional
  profiles: t = 2 covers C <= 7, t = 3 covers C <= 11); Prop 3M (|H| >= p^{3/4}: (1..4)-sets have the q = 27 law
  (2/3)d1 + (1/3)d4). Numerical certificate: Thm F (t = 2: no (1..4)-set, e <= p^{1/6}; t = 3: no (1..6)-set,
  e <= p^{1/6}, no (1..7)-set, e <= p^{1/8}, residual = three whole cubics = AGY's class, closed by the proof of Thm 3.1 or Lemma M2 + W). q = 27: H_{1,5}, H_{2,5}
  two-curve sets are (1..4)-sets (55 pts, {1:468, 4:208}); at q = 243 they leave 9680 lines empty.
  All results cite AGY arXiv:2510.15332 (bounded e and t already treated there).
- **Why it stopped:** finished for the class; |H| <= p^{3/4} needs e-uniform moments (heuristic e^{(j-1)/2} via
  Kummer-family equidistribution, unproved); no bridge from general (1..C)-sets to the class.
- **Untried variants:** exact (rational) certification of the Theorem F LP; add j = 2t+1 for t = 2 (needs the
  degenerate classification at 2t+1); Katz-type monodromy of the Kummer family over class tuples; Singer analogue
  of Lemma N.
```
