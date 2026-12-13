# Wave 42: cofactor alignment as fibres of a rational function (W42-cofactor-fibres)

Status: research memo, reviewed (review.md); NO-GO as a route: A2* needs fibre degree g ≥ 0.68 f̄ (the W40
dual-curve statement), Klein's alignment is the classical Rédei-quotient component g = 0 (useless to A2*), prime data
at g ≥ 1 sit at the null level, and the overdetermination holds only in a uniform-E model that over-counts entropy.
Review edits 1–10 applied (edit 1: `s2_search.py` fixed; the char-3 B values below are recomputed from the stored
records).

This is a reduction/barrier refinement, not a route to proof. It closes gap R2 of W40 Prop E (k-th-power cofactors)
and explains the Klein anomaly of W40 variant 1.

Input:
- `2026-12-12_wave40_defect_ilp/` (memo §1–§5 and review R2, R4): Theorem A2*, its Corollary, Props U, E and C3,
  variant 1.
- W37-recombine (Theorem A2).
- W32 (Cor T*).
- BARRIERS_INDEX.md (read in full).
- TRIED_LOG.md, searched for: cofactor, Prop E, Klein, alignment, Rédei, Newton, Lemma T, A2.
- Wave 39 and wave 40 memos, skimmed for the ids used below.
- W43-structured-alignment (`2026-12-13_wave43_structured_alignment/`, added after review edit 9): symmetry-forced
  alignment, including Klein (line-stabiliser orbits ≤ 7 at p = 43, null-level alignment); it lists "cofactors
  u ≥ 2" as untried.
- Label note (review edit 9): "Theorem K/R/F", "Lemma G" and "Prop B" collide with labels of other entries
  (W25-Kr-theoremK, W12-kahn, W30-sumproduct, W30-incidence). In the log they are cited as W42-K (the Rédei-quotient
  lemma), W42-R, W42-F, W42-B, W42-G, W42-O.
- The only earlier treatment of the cofactor case is the one-paragraph review addendum to W40 Prop E. The TRIED_LOG
  "untried variants" of W40-defect-ilp lists this lens.

Labels: **SOLID** (proved here or exact computation), **DATA** (finite computation), **HEURISTIC**.

Scripts are in `scripts/` and outputs in `data/`. Total compute was about 9 CPU-minutes on one core at nice 19.

Notation (W40). p is prime and S is a (1..C)-set with k = C−1 ≥ 2. ℓ is a line with w = |S∩ℓ| ≥ 1. A = S∖ℓ, with
|A| = p+e. Coordinates: ℓ = {z = 0}, V = (0,1,0), R_m = (1,m,0). n_m(c) = |A ∩ {y = mx+c}|.

For a clean direction m (R_m ∉ S, all n_m(c) ∈ [1,C]):
- ε = (n−1) mod k;
- E_m = ∏(X−c)^ε, of degree d_m;
- F_m = {c : n_m(c) = C}, of size f_m;
- Ψ_m = ∏_{c∈F_m}(X−c);
- ρ_m = Σ_c(μ−1)₊;
- σ_m = #{c : n_m(c) ≥ 2}, the secants through R_m other than ℓ.

Since n−1 = ε + k[n=C] on [1,C], we have N_m(X) := ∏_c(X−c)^{n_m(c)−1} = E_m Ψ_m^k and e = d_m + k f_m.

**Cofactor alignment at level D on M'** (W40 variant 1, any cofactor degrees) means the following. There is
Φ ∈ F_p[X,Y] that is monic in X of X-degree D, with the coefficient of X^{D−i} of degree ≤ i in Y. And for each
m ∈ M' there is a monic U_m with Φ(X,m) = E_m U_m^k. Here u_m := deg U_m.

## 0. Summary

| # | Statement | Label |
|---|---|---|
| R | **Theorem R (fibre criterion).** (a) In any characteristic: Φ(X,m) = E_m·(polynomial)^k ⟺ the rational function W_Φ = Λ/((X^q−X)Φ) = Φ₀/Φ of bidegree (q+e, q+D), restricted to Y = m, is a k-th power in F_q(X). Its k-th root is then Ψ_m/U_m. Here Λ(X,Y) = ∏_{(a,b)∈A}(X+aY−b) is the Rédei polynomial of A. (b) For p ∤ k and D ≤ p−2, with d_m + k·u_m = D on M': aligned ⟺ the signed divisor F_m − U_m has power sums τ_j(m) that are polynomials of degree ≤ j on M' for j ≤ D, and then automatically for every j ≤ p−2. (c) Any pair A, B (monic, weighted degrees a, b) with A(X,m)/B(X,m) = Ψ_m/U_m gives alignment at level D = e − k(a−b) (if D ≤ p−2). Such pairs exist in abundance (A = L·B), so "fibres of a rational map of bidegree (a,b)" is not restrictive by itself. Remark (interpretive, not a theorem): the only invariant A2* sees is the **fibre degree g := f_m − u_m = (e−D)/k**, which is constant on M' | SOLID ((a)–(c)); remark |
| F | **Theorem F (divisor type).** If U_m \| Ψ_m on M', then alignment ⟺ there is a dual curve L of degree g with L(X,m) = Ψ_m/U_m. In words, g of the C-secants of every pencil lie on one dual curve of degree g (g = 1: concurrent; g = 2: tangents of a conic). g = f_m is W40 Prop E; g = 0 is Theorem K | SOLID; DATA 464 / 464 interpolation checks |
| K | **Theorem K (W42-K, the Rédei-quotient lemma; classical; Klein).** For every set and every line, over every F_q, Φ₀ := Λ div (X^q − X) satisfies Φ₀(X,m) = N_m(X) = E_mΨ_m^k on every clean m (weighted degree e). This is the classical divisibility of the Rédei polynomial by X^q − X (Blokhuis survey math/0304463; Ball–Lavrauw); no novelty is claimed. So all clean directions are aligned at D = e with U_m = Ψ_m (g = 0). This is admissible (D, h ≤ p−2) iff e ≤ p−2. The Klein set has e = 9, 7, 6 ≤ p−2 = 9 on its w = 1, 3, 4 lines. The arithmetic 2v₃ + 3v₄ = e forces f_m ≤ 1 on 9/9 (w = 3) and 8/11 (w = 1) directions, and the remaining 3 are exact-cube directions with f_m = 3. This reproduces W40's "9/9 at d0 = 7, 8/8 at d0 = 9, 4/4" exactly; with u ≤ 2 the w = 4 lines give 8/8. PSL(2,7) only makes every line of a class look the same: the stabiliser has order 168, line orbits 84/28/21, off-point orbits 84/28, and the 3 cube directions on a w = 1 line are its points of the 28-orbit. At g ≥ 1 Klein is at the null level | SOLID + DATA |
| B | **Prop B (A2* depends only on g).** For cofactor-aligned M' at fibre degree g, where A2* applies (ā > h, i.e. σ̄ + (k−1)g > 0, and \|M'\| > h), the A2* bound is **B(g) = (e−(k−1)g)(q+(k−1)g)/(σ̄+(k−1)g)**, using the identity e − ρ_m − (k−1)f_m = σ_m. Cor N: g ≤ 0 (Newton-trivial and its shifts) gives B ≥ p, so it **never** contradicts; if σ̄ + (k−1)g ≤ 0, A2* gives no bound at all | SOLID |
| G | **Lemma G (cofactors must be small).** C = 4, e ∈ {p+1, p+2} (w = 1 lines at s = 2p+2, 2p+3, the window centre; more generally e = p + O(1)). A2* contradicts only if g > p(√(1+8x)−1)/4 with x = f̄/p, i.e. g/f̄ > (√(1+8x)−1)/(4x), which is ≥ 0.686 for x ≤ 1/3 and ≥ 0.682 for x ≤ 1/3 + 2/(3p), p ≥ 101. Hence g ≥ 0.682 f̄, ū ≤ 0.318 f̄ ≤ 0.106p (+O(1)), and g² > p·v̄₃/4 | SOLID (constant corrected in review) |
| T | **Triangularity + level-wise count.** For p ∤ k: c_i(EU^k) = c_i(E) + k s_i + Q_i(s_{<i}) for i ≤ u. A cofactor of degree u frees exactly levels 1..u of its direction. Expected codimension of alignment: κ = Σ_{i=1}^{D}(n_i − i − 1)₊ with n_i = #{m : u_m < i}. Generic max ≈ ū + 3..5, independent of D. W40's generic counts ((d0+3)/2; d0(d0+3)/(2(d0−1))) ignored that levels i ≥ \|M'\|−1 impose nothing | T SOLID; count HEURISTIC; DATA: predicted max ≤ null-model max ≤ predicted + 2 |
| E′ | **Sharpened Prop E.** Cofactor-free alignment is cut out by min(d0, f) power-sum levels (ψ_j polynomial for j ≤ min(d0, f)). So its codimension is ≤ d0·\|M'\|, which is linear in p for bounded d0. W40's reading "≈ 5p²/27 incidences vs p²/18 parameters, overdetermined 3.3×" (Ψ side) counts conditions that are implied. With cofactors the fibre-side (rational-map) incidence count is not a codimension at all. It is *under*determined for large bidegree: a conditions per direction against ≈ a² parameters | SOLID (implication) / HEURISTIC (counts) |
| O | **First-moment bound at the centre (p ∤ k(k−1)), in the uniform-E model only.** P(M' aligned) ≤ p^{D(D+3)/2 − Σd_m} ∏C(D,u_m). Its exponent is negative in 96–98% of the A2*-relevant (profile, g) cases at p = 101, 1009, 10007. The level-wise count (κ, plus the divisor-type count κ_F) gives margin > 0 in all cases, except D = 0 (Cor T*, exact-cube directions, κ = 0); the margin is Θ(p²) in the bulk but only ≈ D·\|M'\| near the cube corner x ≈ (2/3, 0, 0, 1/3). The uniform-E model over-counts the entropy of split E_m (≈ pH/ln p p-ary digits per direction against d_m), so the Θ(p²) margins and the 96–98% transfer neither to the split (intercept-redraw) null model nor to S (review edit 3) | O SOLID in the model only; margins HEURISTIC (model) + DATA |
| D | **Data.** Own exact search with cofactors of every degree u ≤ 1 on all lines of 13 prime sets (p = 7..19), with u ≤ 2 on all lines of the five p = 7 sets, on 30 Klein lines and on 20 arc28 lines (p = 13), and 5 char-3 sets (q = 9, 27). At g = 0 the maximum equals the number of eligible directions in 257 / 257 cases (Theorem K). At g ≥ 1 the maximum never exceeds the null-model maximum by more than 1 (5143 records; +1 in 123), and it is never above B(g). In char 3 (q = 9: 6–9 vs null 3–6; q = 27: up to 27 of 27 eligible directions vs null ≤ 4) alignment far above the null is the rule at g ≥ 1, and B(g) (corrected, q not 3) is exceeded formally in 170 / 844 records, all at g ≥ 2 | DATA |

**Outcome.**
1. Gap R2 is closed. With cofactors, the C-secant data of an aligned pencil set are the k-th roots of the fibres of
   one fixed rational function W_Φ. The only invariant is the fibre degree g = f − u.
2. A2* depends on the alignment only through g (Prop B). It needs g ≥ 0.68 f̄ at the centre (Lemma G), i.e. nearly
   cofactor-free pencils.
3. "Fibres of a rational map of bidegree (a, b)" is not by itself a restrictive (overdetermined) condition; the
   fibre-side incidence count is the wrong count. The correct count is on the Φ side (Theorem R(b), triangularity).
   It is overdetermined at the centre in the uniform-E model only, with Θ(p²) margin in the bulk and only a linear
   margin near the cube corner, where Cor T* (D = 0) needs no alignment at all. That model over-counts the entropy
   of split E_m, so the margins transfer neither to the split null model nor to S.
4. Klein's full alignment is the Newton-trivial component (g = 0), i.e. the classical Rédei quotient. It exists for
   every set and every line (Theorem K).
   It is admissible only below the window centre (e ≤ p−2), and it is A2*-null (Cor N). PSL(2,7) contributes
   uniformity, not alignment.

So the prime data contain no alignment that A2* could use, and no mechanism forcing one is known.

---

## 1. Theorem R — the fibre criterion

Let Λ(X,Y) = ∏_{(a,b)∈A}(X + aY − b). For every m with R_m ∉ S, Λ(X,m) = ∏_c(X−c)^{n_m(c)}. For clean m this is
(X^q − X)·N_m(X) = (X^q − X)·E_m·Ψ_m^k. Λ is the Rédei polynomial of A in the dual chart.

**Theorem R (SOLID).**

(a) Any q and characteristic. Let Φ be monic in X and m clean. Then Φ(X,m) = E_m U^k for a polynomial U ⟺
W_Φ(X,m) := Λ(X,m)/((X^q−X)Φ(X,m)) = N_m/Φ(X,m) is a k-th power in F_q(X). In that case W_Φ(X,m) = (Ψ_m/U)^k.

(b) Let q = p prime, p ∤ k and D ≤ p−2, and suppose d_m + k·u_m = D for every m ∈ M' (review edit 8). Let r run
over the roots of U_m in F̄_p (with multiplicity) and put
τ_j(m) = Σ_{c∈F_m} c^j − Σ_r r^j. Then M' is aligned with cofactors (U_m) ⟺ for 1 ≤ j ≤ D, τ_j agrees on M' with a
polynomial of degree ≤ j. If so, this also holds for every j ≤ p−2.

(c) Suppose A, B ∈ F_p[X,Y] are monic in X of X-degrees a ≥ b, with the coefficient of X^{a−i} (resp. X^{b−i}) of
degree ≤ i, A(X,m)/B(X,m) = Ψ_m/U_m on M', and 0 ≤ D := e − k(a−b) ≤ p−2. Then M' is aligned at level D.

*Proof.*

(a) "⇒" is immediate. For "⇐", let N_m/Φ(X,m) = R^k. Then Φ(X,m)/E_m = (Ψ_m/R)^k =: V^k with V ∈ F_q(X). Suppose
V had a pole of order t ≥ 1 at α. Then Φ(X,m) = E_m V^k would have a pole of order ≥ kt − (k−1) ≥ 1 at α, because
the multiplicities of E_m are ≤ k−1. So V is a polynomial; normalise it to be monic by a k-th root of unity.
Comparing degrees: e − D = k(f_m − u_m).

(b) For 1 ≤ j ≤ p−2 we have Σ_c c^j = 0. So π_j(m) := Σ_A (b−am)^j = Σ_c (n_m(c)−1)c^j, a polynomial of degree ≤ j in
m, and π_j = ψ_j + kφ_j (W40). If Φ exists, its root power sums are p_j^Φ = ψ_j + kΣ_r r^j = π_j − kτ_j. By Newton's
identities (integral, isobaric) they are polynomials of degree ≤ j for all j. So τ_j = (π_j − p_j^Φ)/k for every
j ≤ p−2. Conversely, if τ_j is polynomial for j ≤ D, then so is the power sum π_j − kτ_j of E_mU_m^k. Newton inversion
(division by i ≤ D < p) gives e_i(Y) of degree ≤ i, and Φ := Σ(−1)^i e_i X^{D−i}.

(c) Here τ_j = p_j^A − p_j^B, which is polynomial of degree ≤ j for all j. Apply (b). ∎

**Remarks.**
- The bidegree in (c) is free. A = L·B with L of weighted degree g and *any* B gives fibres L(X,m), which need only be
  g-subsets of F_m (Theorem F). So "the C-secant data are fibres of a rational map of bidegree (a,b)" has content
  only through g = a − b.
- The converse of (c) would need a Padé approximant over F_p(Y) of the truncated series ∏(1−cT)/∏(1−rT). It holds
  with no useful degree control (Toeplitz determinants), so it is not used.
- The exact object is (a): a single rational function W_Φ = Φ₀/Φ (ratio of two weighted-degree polynomials,
  Φ₀ the Rédei quotient of §3), fixed by S and Φ, whose fibres over M' are k-th powers.
- "The only invariant is g" is an interpretive remark about what A2* sees, not a theorem.

## 2. Theorem F and the components of the alignment locus

**Theorem F (SOLID).** Let p ∤ k, g ≤ p−2 and D ≤ p−2, and suppose U_m | Ψ_m for all m ∈ M'. Then M' is aligned ⟺
there is L, monic in X of degree g, with coefficient of X^{g−i} of degree ≤ i, such that L(X,m) = Ψ_m/U_m on M'.

*Proof.* Under U_m | Ψ_m, τ_j is the power sum of the roots of L_m := Ψ_m/U_m, which has degree g. By Theorem R(b) it
is polynomial for all j ≤ p−2. Newton inversion up to g gives L. The converse is Theorem R(c) with B = 1. ∎

**Components.** In terms of g (fibre degree) and the cofactor type:
- g ≤ 0 (D ≥ e): the Newton-trivial component (Theorem K). It is always present.
- U_m | Ψ_m (divisor type): a dual curve L of degree g through g of the C-secants of each pencil. For g = 1 this is a
  point Q such that QR_m is a C-secant for all m ∈ M'. There are always many such M' (all 4-secants through one
  point), but only at g = 1.
- u = 0: W40 Prop E (g = f_m constant).
- U_m ∤ Ψ_m (rational type): the signed divisor F_m − U_m.

Data (`s4_verify.py`, DATA):
- On 1548 maximal aligned sets (|M'| ≥ 3) found at primes (all lines and g, six sets), Theorem R(b) was tested on
  the found cofactors (τ_j polynomial for j ≤ min(p−2, |M'|−2)): 2858 tests, 0 failures. This is a consistency check of
  the Rédei identities and the algebra.
- Theorem F (coefficients of L_m interpolate with degree ≤ i): 464 tests, 0 failures. Example (q13_cap5, g = 1,
  |M'| = 5): L_m = X − c(m) with roots c = 6, 7, 8, 11, 12 at m = 4, 5, 6, 9, 10, i.e. c(m) = m + 2. That is a point Q
  whose lines in those 5 directions are all 5-secants.
- Divisor type vs rational type among the maxima: 595 vs 953.

## 3. Theorem K (W42-K) — the Newton-trivial component (Rédei quotient), and the Klein set

**Theorem K (SOLID; classical).** For every (1..C)-set, every line ℓ and every F_q there is Φ₀ ∈ F_q[X,Y], monic in X
of degree e, with the coefficient of X^{e−i} of degree ≤ i, such that Φ₀(X,m) = N_m(X) = E_mΨ_m^k for every clean m.

*Proof (one line, review edit 2).* Λ(X,Y) is monic in X; let Φ₀ be the quotient of Λ by X^q − X in F_q[Y][X]. It
has total degree e, and on every direction with all n_m(c) ≥ 1, Λ(X,m) = (X^q − X)N_m, so Φ₀(X,m) = N_m. ∎ This is
the classical divisibility of the Rédei polynomial by X^q − X (Blokhuis survey math/0304463; Ball–Lavrauw). It holds
over every F_q, not only for prime p, and is not claimed as new. (The original Newton-identity proof for q = p
prime: the power sums of N_m are π_j for j ≤ p−2 and π_{p−1} + 1, polynomials of degree ≤ j, and Newton gives
e_i(Y) of degree ≤ i for i ≤ p−1; for i ≥ p any function on F_p has degree ≤ p−1.)

**Consequences.**
- Every set of clean directions is aligned at D = e with U_m = Ψ_m (g = 0). It is also aligned at D = e + kt, using
  Φ₀·(X−α−βY)^{kt}.
- Admissibility for A2* (D ≤ p−2, h = e ≤ p−2) holds iff **e ≤ p−2**, i.e. s ≤ 2p − 2 + w. At C = 4 every line has
  w ≤ 4, so at s = 2p+2 it holds only on 4-lines (w = 4), and at s ≥ 2p+3 on no line (review edit 4).
- Verified (`s1_newton_trivial.py`, DATA): Φ₀(X,m) = E_mΨ_m^k on every clean direction of every line with e ≤ p−1 of
  the 13 prime sets (p = 7..19); such lines exist in 9 of them, 535 lines in total; 0 failures. The review also
  checked it on 130 random uncapped sets at p = 7, 11, 13, on q = 9 and q = 27 witness lines and on 49 random sets
  over F_9 and F_27 (0 failures).
- In the exact search the g = 0 maximum equals the number of eligible directions in 257 / 257 cases.

**Cor N (SOLID).** For g ≤ 0, B(g) ≥ p (Prop B below). So the Newton-trivial component never contradicts A2*, since
|M'| ≤ p+1−w ≤ p. Side condition (review edit 7): A2* applies only when ā > h, i.e. σ̄ + (k−1)g > 0, and |M'| > h; for
g < 0 with σ̄ + (k−1)g ≤ 0, A2* gives no bound at all, so again there is no contradiction.

*Proof.* With G = (k−1)g: (e−G)(p+G) − p(σ̄+G) = p(e−σ̄) − G(2p − e + G). For G = −t ≤ 0 this is
p(e−σ̄) + t(2p − h) with h = e + t ≤ p−2, and e − σ_m = Σ_c (n−2)₊ ≥ 0. So it is ≥ 0. ∎

**The Klein set (q11_cap4, PG(2,11), s = 21, loads 1, 3, 4).** Data from `s1_newton_trivial.py`:

| line class | lines | w | e | pencil profiles (d_m, f_m) | Newton Φ₀ | aligned at g = 0 (u ≤ 1 / u ≤ 2) | B(0) = ep/σ̄ |
|---|---|---|---|---|---|---|---|
| tangent | 84 | 1 | 9 | 8 × (6,1), 3 × (0,3) | 11/11 | 8 / 8 | 24.75 |
| 3-secant | 28 | 3 | 7 | 9 × (4,1) | 9/9 | 9 / 9 | 25.67 |
| 4-secant | 21 | 4 | 6 | 4 × (6,0), 4 × (0,2) | 8/8 | 4 / 8 | 22.0 |

- Every line has e ≤ p−2 = 9, because s = 21 < 2p. On a w = 3 line, 2v₃ + 3v₄ = 7 forces (v₃,v₄) = (2,1) for every
  direction. On a w = 1 line, 2v₃ + 3v₄ = 9 allows (3,1) or (0,3).
- W40's "all 28 w = 3 lines 9/9 at d0 = 7, all 84 w = 1 lines 8/8 at d0 = 9, w = 4 lines 4/4" is exactly the g = 0
  Newton-trivial alignment restricted to u_m = f_m ≤ 1.
- The B(0) values are the A2* values in W40's table (25.7 etc.). All are ≥ 2p (w = 4: 22.0 = 2p), hence ≥ p as
  Cor N requires (review edit 5).
- PSL(2,7) (computed: stabiliser of order 168 in PGL(3,11); line orbits of sizes 84, 28, 21 with w = 1, 3, 4; off-S
  point orbits of sizes 84 and 28) contributes only the following:
  1. a (1,3,4)-set with s = 21 < 2p, hence e ≤ p−2 on every line, so the trivial component is admissible everywhere;
  2. uniformity: one profile per line class, so "every line" holds.
- On a w = 1 line, the three exact-cube directions are its points of the 28-orbit. Through each of these pass three
  4-lines and nine tangents, and 84·3 = 28·9.
- At every g ≥ 1 Klein's maxima are at the null level (s2: g = 1: 4 / null 4 with u ≤ 1, 5 / null 5 with u ≤ 2;
  g = 2, 3: 4/4, 3/3). Klein is not an alignment phenomenon. The only other prime sets with above-null g = 0 maxima
  (q13_cap5: 9 vs null 5; q13 set29 on its 8-secant: 6 vs 5) are the same component.
- Comparison with W43-structured-alignment: that entry found Klein-type symmetry-forced alignment only at the null
  level (line-stabiliser orbits ≤ 7 at p = 43). This is consistent: the g = 0 component explains Klein's full
  alignment without any symmetry, and at g ≥ 1 Klein is at the null level here too.

## 4. Prop B and Lemma G — A2* sees only g, and needs g close to f

**Prop B (SOLID; valid where ā > h, i.e. σ̄ + (k−1)g > 0, and |M'| > h).** For M' cofactor-aligned at fibre degree g
(D = e − kg, u_m = f_m − g), the A2* Corollary bound
|M'| ≤ h(p+e−h)/(e−ρ̄−(k−1)ū), with h = (e+(k−1)D)/k, equals

  **B(g) = (e − (k−1)g)(p + (k−1)g) / (σ̄ + (k−1)g).**

*Proof.* h = e − (k−1)g. Per direction, e − ρ_m − (k−1)u_m = [e − ρ_m − (k−1)f_m] + (k−1)g. The bracket is σ_m, by
Σ_c over loads n ∈ [1,C] of (n−1) − (μ−1)₊ − (k−1)[n=C]: this is 0 for n = 1, and 1 for 2 ≤ n ≤ C, since μ = n−1 for
n < C and μ = 1 for n = C. ∎

Checks (DATA): s1 computes both formulas on Klein, equal to three decimals. Cor T* is the case d = 0, g = f, e = 3f,
σ = f, which gives (p+2f)/3.

**Lemma G (SOLID; constant corrected in review edit 6).** C = 4, e ∈ {p+1, p+2} (more generally e = p + O(1)), and
M' aligned at fibre degree g with |M'| > B(g). Put x = f̄/p ≤ e/(3p). Then:
(i) g/p > (√(1+8x) − 1)/4, i.e. g/f̄ > (√(1+8x) − 1)/(4x), which is ≥ 0.686 for x ≤ 1/3 and ≥ 0.682 for
x ≤ 1/3 + 2/(3p), p ≥ 101 (0.6845 at x = 1/3 + 1/(3p), 0.6829 at x = 1/3 + 2/(3p), p = 101). So g ≥ 0.682 f̄ and
ū = f̄ − g ≤ 0.318 f̄ ≤ 0.106p (+O(1));
(ii) 4g² − 2g > p·v̄₃.

*Proof.*
- |M'| ≤ p, so B(g) < p, which is ⟺ p(e−σ̄) < 2g(2p − e + 2g).
- Now e − σ_m = v₃ + 2v₄ ≥ 2f_m and 2p − e ≤ p−1. So 2pf̄ ≤ p(v̄₃ + 2f̄) < 2g(p−1+2g).
- With g ≤ min f_m ≤ f̄ this gives f̄ < g + 2g²/p, hence (i); (√(1+8x)−1)/(4x) is decreasing and equals 0.6862 at
  x = 1/3.
- (ii): p v̄₃ < 2g(p−1+2g) − 2pf̄ ≤ 4g² − 2g. ∎

So the cofactors that could ever help A2* at the centre are small: u_m ≤ f_m − 0.682 f̄. The C-secant data must be
"nearly the zero set of a dual curve". The rational-type freedom (§1, remark) is unusable. In the s3 grid,
g_min/f ranges over 0.69–1.0 (e.g. x₄ = 0.29, x₃ = 0: g_min = 0.206p).

## 5. Parameter counts: what is and is not overdetermined

**Lemma T (triangularity, SOLID).** Let p ∤ k, E be monic of degree d and U = X^u + s₁X^{u−1} + … + s_u. Then for
1 ≤ i ≤ u the coefficient of X^{d+ku−i} in EU^k is c_i(E) + k s_i + Q_i(s₁..s_{i−1}; E).

*Proof.* The coefficient of X^{ku−i} in U^k = U·U·…·U sums over choices of one term per factor with total degree
drop i. A choice involving s_i must take s_i (drop i) from one factor and X^u from the k−1 others: k such choices,
giving k s_i. Every other choice involves only s₁..s_{i−1}. Multiplying by E adds c_i(E) plus terms in the lower
s_j. ∎

So, given E_m, the values of levels 1..u_m determine U_m uniquely, and those levels impose no condition coming from
direction m. Levels i > u_m are then determined. In characteristic r | k (q = 3^h, C = 4), U^k is a polynomial in
X^{r^a}, so the cofactor frees only levels that are multiples of r^a. This is why char 3 behaves differently (§6).

**Level-wise count (HEURISTIC; uniform model: E_m independent uniform with the given degrees).** An aligned M' needs,
at each level i ≤ D, the n_i = #{m ∈ M' : u_m < i} constrained values to lie on a degree-≤ i polynomial. The
expected codimension is

  κ(M') = Σ_{i=1}^{D} (n_i − i − 1)₊ ,

and an aligned M' of size M is expected iff κ ≲ log_p C(N, M).
- For uniform u and D ≥ M−2 this is (M−u−1)(M−u−2)/2, so the generic maximum is u + (3..5), independent of D.
- For M > D+1 it is Σ_m(D − u_m) − D(D+3)/2 + (excess terms). This is the W40 "parameters vs conditions" count, which
  is valid only in that range.
- W40's generic counts (d0+3)/2 (cofactor-free) and d0(d0+3)/(2(d0−1)) (u = 1) are therefore wrong for d0 ≥ M:
  the levels i ≥ M−1 impose nothing. The data (cofactor-free ≤ 4 up to d0 = 10) match the lottery value 3–4, not
  (d0+3)/2 ≈ 6.5.
- DATA (s2): the predicted maximum (largest M with Σ C(·)p^{−κ} ≥ 1) is at most the null-model maximum and at most 2
  below it in every set (table §6).

**Sharpened Prop E (SOLID).** Cofactor-free (p ∤ k(k−1), d0, f ≤ p−2): M' is aligned ⟺ ψ_j is polynomial of degree ≤ j
on M' for j ≤ min(d0, f) ⟺ the same for φ_j.

*Proof.* π_j = ψ_j + kφ_j is always polynomial. If min = d0, Newton gives Φ (Prop E (i)). If min = f, Newton gives Ψ
(Prop E (ii)), and Prop E gives Φ. ∎

Hence the number of independent conditions is ≤ Σ_{i ≤ min(d0,f)} (|M'| − i − 1)₊ ≤ min(d0, f)·|M'|. At the centre with
d0 small this is ≈ (5p/9)·d0, which is linear in p. W40's "≈ 5p²/27 prescribed dual points against dimension ≈ p²/18,
overdetermined 3.3×" counts the Ψ-side conditions, and those at levels > d0 are implied by the Φ side. Example
(`s3`, p = 1009, d0 = 2, |M'| = 561): Ψ-side count 131544 vs true ≤ 1117. The *conclusion* "non-generic" stands; the
*measure* was off by a factor ≈ f/d0.

**With cofactors: the fibre-side count is not a codimension (HEURISTIC, SOLID reason).** Count "fibres of a rational
map A/B of bidegree (a, a−g)": A must vanish on the f·M secant points, and B(X,m) must be divisible by the residual
G_m = A(X,m)/Ψ_m. That is f + (a−f) = a linear conditions per direction, against a(a+3)/2 + b(b+3)/2 parameters. For
a ≳ 2M it is *under*determined. Every solution is still aligned, by Theorem R(c). The resolution is that these
solutions are overwhelmingly the components of §2 with small g (A = L·B, and L(X,m) of degree g only needs to choose
g points of F_m: probability ≈ (f/p)^g/g! per direction, not p^{−g}). A2* needs g ≥ 0.682 f̄ (Lemma G). So the
relevant count is the Φ-side κ, or, for divisor type, the L-side count

  κ_F = M·g − g(g+3)/2 − M·log_p C(f, g)   (uniform-F model, HEURISTIC).

**Prop O (first moment, SOLID in the uniform-E model only).** In the uniform-E model, for fixed M', D and (u_m), with
d_m = D − ku_m:

  P(M' aligned) ≤ p^{D(D+3)/2 − Σ_m d_m} · ∏_m C(D, u_m).

*Proof.*
- P(∃Φ) ≤ E[#Φ] = p^{−Σd_m}·#{(Φ, (E_m,U_m)) : E_mU_m^k = Φ(X,m)}.
- Each Φ has ≤ C(D,u_m) pairs per m, since U_m^k | Φ(X,m) picks a degree-u_m sub-multiset of the roots.
- There are p^{D(D+3)/2} choices of Φ. ∎

This bound ignores the (k−1)u_m gain of the level-wise count, but needs no transversality. Caveat (review edit 3):
the uniform-E model treats E_m as a uniform monic polynomial of degree d_m (d_m independent p-ary values). A real
E_m splits over F_p with multiplicities ≤ k−1, as does the s2 null model; it carries only ≈ pH(x)/ln p p-ary digits
(about 190 at p = 1009 with x₂ = x₃ = 0.3, against d ≈ 900). So the model over-counts entropy by a factor
≈ d·ln p/(pH), and nothing here transfers to the split null model (where at best Θ(p²/log p) is possible and nothing
is proved) or to S.

**Centre scan (`s3_centre_counts.py`; C = 4, e = p+1, w = 1).** The setup:
- profiles x = (x₁..x₄) with x₁ = x₃ + 2x₄, on a grid of step 0.01 (0.02 at p = 10007);
- every admissible g with B(g) < p and M = ⌊B(g)⌋ + 1;
- u = f − g on all directions, N = p.

| p | cases | level-wise margin min(κ, κ_F) − log_p C(N,M) | where | Prop O exponent < 0 (union over M' included) | B(g) ≥ p (no contradiction possible) |
|---|---|---|---|---|---|
| 101 | 842 | ≥ 160 (≈ 1.6p) | x ≈ (0.66, 0.01, 0, 0.33), g = f, D = 3 | 823 / 842 | 7998 |
| 1009 | 8660 | ≥ 6116 (≈ 6p) | same corner, D = 11 | 8386 / 8660 | 88094 |
| 10007 | 23602 | ≥ 1.9·10⁶ (≈ 0.019p²; grid misses the corner) | x = (0.04, 0.94, 0, 0.02) | 22824 / 23602 | 228363 |

- No D = 0 case occurs in the grid. D = 0 is Cor T*: exact-cube directions, κ = 0, and the rarity there is
  combinatorial (≤ 1 such direction observed from p = 13 on, W31/W32), not algebraic.
- Near the cube corner the margin is ≈ D·M, linear in p. Elsewhere it is Θ(p²).
- The Prop O bound (in the model) fails only near the corner with large u (e.g. p = 1009, g = 230, u = 103).

**Answer to the lens question (prove or refute overdetermination, p ∤ k(k−1)).**
- *Refuted* as a statement about the fibre side. With cofactors, the incidence count for a bidegree-(a,b) fibre map
  is underdetermined for large a. Cofactor-free, the Ψ-side count overstates the codimension (the true number of
  levels is min(d0, f)).
- On the Φ side: a first-moment bound in the uniform-E model only. In that model the Prop O bound covers 96–98% of
  the A2*-relevant region and the level-wise heuristic covers all of it except Cor T*; the margin is Θ(p²) in the
  bulk and only linear near the cube corner.
- The uniform-E model over-counts the entropy of split E_m (≈ pH/ln p p-ary digits per direction against d_m), so
  the Θ(p²) margins and the 96–98% transfer neither to the split (intercept-redraw) null model nor to S. The models
  only say that alignment is not forced by dimension; they cannot show it is absent.

## 6. Data: exact search with cofactors (`s2_search.py`)

Method:
- Exact DFS over (direction, candidate), where the candidates are E_m·U^k for **all** monic U of degree u_m over F_q.
  The first i+1 chosen directions fix level i (Lagrange), and later directions are looked up by prefix.
- All lines of each set; every g with D, h ≤ p−2 and D ≤ 14. The D ≤ 14 cap drops a few high levels at p = 17, 19.
- Null model: each E_m is redrawn with the same multiplicity profile at random intercepts, with the same u_m
  (2 draws).
- "pred" is the level-wise prediction.
- Every search completed (no time-outs).

| set (p) | u ≤ | g = 0: max = #eligible (Thm K) | g ≥ 1 (lines with ≥ 4 eligible): max / null max / pred | records with max ≤ null max |
|---|---|---|---|---|
| q7_cap4 and 4 W32 sets (7) | 2 | 24 / 24 | 3–4 / 3–4 / 3 | 103 / 106 |
| Klein (11) | 1 | 133 / 133 (max 9) | 4 / 4 / 4 | 154 / 154 |
| Klein (11), 30 lines | 2 | yes (max 9) | 5 / 5 / 5 | all |
| q13 arc28 (13) | 1 | yes | 5 / 5 / 4 | 365 / 383 |
| q13 arc28 (13), 20 lines | 2 | yes | 6 / 6 / 5 | — |
| q13 set29 (13) | 1 | yes (max 6, the 8-secant line) | 5 / 6 / 4 | 437 / 469 |
| q13_cap5 (13, k = 4) | 1 | yes (max 9) | 5 / 5 / 4 | 57 / 64 |
| near-miss p17 s36 (17) | 1 | yes | 5 / 5 / 4 | 309 / 327 |
| q17_cap5 (17, k = 4) | 1 | — (inadmissible) | 4 / 4 / 4 | 122 / 129 |
| q19_cap5 (19, k = 4) | 1 | — | 4 / 4 / 4 | 170 / 181 |
| near-miss p19 s41 (19) | 1 | — | 5 / 4 / 4 | 187 / 194 |

- Over all g ≥ 1 records (5143), the maximum exceeds the null maximum by 1 in 123 and never by 2. It never exceeds
  B(g); all B(g) at p ≤ 19 exceed p anyway.
- The 123 above-null-by-1 cases split into 59 of divisor type and 64 of rational type, at g = 1..4.

**Characteristic-3 controls (q = 9, 27; k = 3 = char).** Here Lemma T fails and Prop C3 (W40) applies.

Correction (review edit 1): `s2_search.py` computed B(g) with p = 3 (the characteristic) instead of q. The script is
fixed (line 203: q + (k−1)g). The stored `data/s2_search_char3.jsonl` and `data/s2_log.txt` still hold the old B
values; the corrected values are B·(q+2g)/(3+2g), recomputed from the stored records (they match the review).

| set | g: max / null max | smallest formal B(g) per g (corrected) |
|---|---|---|
| q9_set0 (s = 18) | g = 0: 7/4, g = 1: 9/5, g = 2: 8/5 | 16.9, 7.6, 4.3 |
| q9_set6 (22) | g = 1: 6/4, g = 2: 7/4, g = 3: 9/4 | 11.0, 7.2, 6.0 |
| q9_set10 (19) | g = 0: 6/3, g = 1: 9/4, g = 2: 9/6, g = 3: 6/6 | 13.5, 7.3, 4.3, 5.0 |
| q9_set20 (20) | g = 0: 6/3, g = 1: 8/4, g = 2: 9/4, g = 3: 4/4 | 12.6, 7.9, 5.6, 5.0 |
| q27_54set (54), 8 lines | g = 5: 21/4, g = 6: 24/4, g = 7 (D = 5, w = 1): 27 (of 27 eligible) vs null 4, g = 8: 3/2 | 25.3, 20.5, 16.5, 14.3 |

- The formal A2* bound is exceeded in **170 of 844** char-3 records, all at g ≥ 2 (none at g = 0): (q9_set10, g = 2)
  66, (q9_set6, g = 3) 55, (q9_set20, g = 2) 36, (q27, g = 7) 6, (q9_set0, g = 2) 3, (q27, g = 6) 3,
  (q9_set10, g = 3) 1. This includes rational-type maxima, e.g. q = 27, g = 7, 27 > 16.5 with U_m ∤ Ψ_m (20.5 at
  g = 6 matches W40's "24 > 20.5").
- The q = 9 g = 0 above-null maxima (7/4, 6/3, 6/3) are Theorem K, which holds over F_9; they are not a
  characteristic-3 phenomenon, and by Cor N they never exceed B(0) (review).
- So the search sees structure where it exists, and the prime data have none at g ≥ 1.

## 7. What a NO proof along this line would still need

After R, F, K, B and G, the A2 family at the C = 4 centre needs one line ℓ (w = 1) and M' with |M'| > B(g), where
g ≥ 0.682 f̄. The (nearly cofactor-free) C-secant data of the M'-pencils must be k-th roots of fibres of
Λ/((X^p−X)Φ) with deg Φ = e − 3g. Equivalently:
- divisor type: g of the 4-secants of each pencil lie on one dual curve of degree g ≥ 0.682 f̄ ≈ 0.2p;
- rational type: signed divisors F_m − U_m with polynomial power sums up to level D, with ū ≤ 0.318 f̄.

Nothing in the incidence structure forces this. Only n−1 is a free weight (W40 Prop F). The Newton-trivial
component, which is the only prime-field alignment observed above null, is A2*-null. The characteristic-k congruence
that makes alignment automatic is absent for p ∤ k. A proof would need a reason why a centre-size (1..4)-set at a
prime must have ≈ p/2 pencils on one line whose 4-secants, up to a cofactor of degree ≤ 0.31 f, lie on a dual curve
of degree ≈ 0.2p. That is again an S*-type structure statement (W33-synthesis): it is equivalent in strength to the
conclusion and has no known mechanism.

Novelty: Theorem K is classical (the Rédei quotient Λ/(X^q − X)) and is not claimed. Theorem R(a) makes W40 review
R2's "fibres of a rational function" precise. Theorems R, F, Prop B, Lemma G, Lemma T, the sharpened Prop E, Prop O
and the Klein explanation are not found in the repo / literature read. The ingredients are classical: Rédei polynomials,
Newton's identities over F_p (Blokhuis, Ball, Szőnyi–Weiner), the W40 A2* corollary, and the W37 Theorem A2. A brief
arXiv query (Rédei + power sums / blocking) found nothing on cofactor-aligned power-sum counts.

ROUTE TO PROOF: no — with k-th-power cofactors the C-secant data are k-th roots of fibres of one rational function, and A2* sees only the fibre degree g. A2* needs g ≥ 0.68 f̄ (nearly cofactor-free; the W40 dual-curve statement), and is null on the Newton-trivial component (g = 0, the classical Rédei quotient), which explains Klein entirely (PSL(2,7) only gives e ≤ p−2 on every line plus uniformity). The Φ-side count is overdetermined at the centre only in a uniform-E model that over-counts entropy. Prime data at g ≥ 1 sit at the null level (+1 at most), and no forcing mechanism is known.

## 8. Barrier-row draft

| Cofactor alignment (k-th-power cofactors in A2/A2*) as fibres of a rational map (W40 gap R2) | refinement of the W40 Lemma-T barrier. Aligned ⟺ the k-th roots of the fibres of W_Φ = Λ/((X^p−X)Φ) are Ψ_m/U_m (W42-R). The bidegree is irrelevant; A2* sees only the fibre degree g = f−u = (e−D)/k: B(g) = (e−(k−1)g)(q+(k−1)g)/(σ̄+(k−1)g) where ā > h (W42-B). It needs g ≥ 0.68 f̄ at the C = 4 centre (W42-G) and is null for g ≤ 0. The g = 0 component is the classical Rédei quotient Λ div (X^q−X) (W42-K), present on every line over every F_q; it is admissible iff e ≤ p−2 and explains Klein's full alignment completely. The fibre-side incidence count is not a codimension. The Φ-side count is overdetermined at the centre only in a uniform-E model that over-counts entropy (no transfer to the split null model or to S). Exact search with all cofactors of degree ≤ 1 (≤ 2 on some lines at p ≤ 13), 13 prime sets: g ≥ 1 maxima at null +≤ 1; char 3 far above null, corrected B exceeded in 170/844 records, all at g ≥ 2 | 2026-12-13_wave42_cofactor_fibres |

## 9. TRIED_LOG entry draft

### W42-cofactor-fibres — Cofactor alignment as fibres of a rational function (gap R2 of W40 Prop E); parameter count; Klein's alignment

- **Wave / dir:** wave 42, 2026-12-13_wave42_cofactor_fibres (memo.md; scripts s1_newton_trivial.py, s2_search.py,
  s3_centre_counts.py, s4_verify.py, ff.py; data/)
- **Method & exact parameters:**
  - Proofs: W42-R (k-th-power fibres of Λ/((X^q−X)Φ); power-sum form; sufficiency of any bidegree), W42-F
    (divisor type ⇒ dual curve of degree g), W42-K (Rédei quotient Φ₀ = Λ div (X^q−X) on every line; classical),
    W42-B (A2* in terms of g), W42-G (g ≥ 0.682 f̄ at e ∈ {p+1, p+2}), Lemma T (triangularity), sharpened Prop E
    (min(d0, f) levels), W42-O (first moment, uniform-E model only).
  - Data:
    - Klein stabiliser (order 168, orbits).
    - Φ₀ check on all lines with e ≤ p−1 of the 13 prime sets (535 lines, in 9 sets).
    - Own exact alignment search with all cofactors of degree ≤ 1 (≤ 2 at p = 7; Klein 30 lines and arc28 20 lines
      at u ≤ 2), all lines of 13 prime sets (p = 7..19, C = 4, 5), every admissible g with D ≤ 14, null model
      (2 redraws) and level-wise prediction.
    - Char-3 controls: q = 9 (4 sets, all lines), q = 27 (8 lines).
    - Centre scan at p = 101, 1009, 10007.
  - About 9 CPU-minutes.
- **Outcome:**
  - SOLID: W42-R, W42-F; W42-K (classical Rédei quotient); W42-B: B(g) = (e−(k−1)g)(q+(k−1)g)/(σ̄+(k−1)g) where
    ā > h and |M'| > h; Cor N (g ≤ 0 ⇒ B ≥ p); W42-G (ū ≤ 0.318 f̄ ≤ 0.106p, g² > p v̄₃/4); sharpened Prop E;
    W42-O in the uniform-E model only (it over-counts entropy; no transfer to the split null model or to S).
  - W40's Ψ-side count (5p²/27 vs p²/18) overstates the codimension (true ≤ d0·|M'|). The fibre-side count with
    cofactors is underdetermined and is not a codimension.
  - Klein's full alignment (9/9, 8/8, 4/4; 8/8 on w = 4 lines with u ≤ 2) is exactly the Newton-trivial g = 0
    component, with B(0) = 22.0–25.67 ≥ 2p. At g ≥ 1 Klein is at the null level.
  - DATA: g = 0 max = #eligible in 257/257; g ≥ 1 max ≤ null max + 1 in 5143/5143 (equal or below in 5020); level-wise
    prediction ≤ null max ≤ prediction + 2. Char 3: 27/27 at q = 27; corrected B exceeded formally in 170/844,
    all at g ≥ 2 (a p-for-q bug in s2_search.py gave 582/844; fixed).
  - Centre margins > 0 except Cor T*: ≈ 1.6p (p = 101) and ≈ 6p (p = 1009) at the cube corner, Θ(p²) elsewhere.
  - ROUTE TO PROOF: no.
- **Why it stopped:** with cofactors the alignment hypothesis is "k-th roots of the fibres of one rational function",
  and A2* only sees the fibre degree g. Useful g is close to f (nearly cofactor-free), which is the W40 dual-curve
  statement again, plus a small cofactor. The only structured prime alignment (Klein) is the Newton-trivial
  component, which A2* cannot use. The Φ-side count is overdetermined, and no forcing mechanism is known at p ∤ k.
- **Untried variants:**
  - Divisor type with g ≈ 0.2p on structured centre-size families (unions of cubic images at p ≥ 101): do their
    4-secants contain large dual-curve subfamilies?
  - A rigorous first moment with the (k−1)u gain (counting L ∩ ∏K_u).
  - The cube corner (profiles near (2/3, 0, 0, 1/3)), where the margin is only linear: a combined Cor T* + small-D
    count.
  - Several lines at once.
  - The p-adic lift of the Newton-trivial Φ₀ at e = p−1, p (where Newton breaks).
