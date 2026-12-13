# Wave 44: higher-order Fourier analysis of the dense dual load (classical/bracket phases at p, non-classical F_3-phases at 3^r)

Status: research memo, reviewed (review.md); NO-GO as a route: T1 fails at d = 3 on the q = 3^r YES family (ρ₃ = 0.52, 0.32, 0.18; numerical, 3 points), fixed d ≥ 4 is untested (the family is U^{r+1}-structured), the O(1) N₃ excess is a chart-dependent V_∞-homology count, and T2's step to AGY has a gap (AGY excludes containment in a curve, not Θ(p) points on O(1) curves).

Review corrections applied (review.md R1–R7): "T1 is false as stated" narrowed to "T1 with d = 3 fails on the 3^r family", with ρ_{r+1} ≥ (1 − O(1/q))/√2 added (R1); Prop 4 restated without the character branch and with F₃-degree r (R2); the index-3 row structure credited to W32-vosper-critical Prop K and W30-sumproduct (R3); "±0.2 on 15 sets" → 13 of 15, range [−0.06, +0.16] (R4); "N_d ≈ d" restricted to d = 3, with the reviewer's exact N₄ (R5); the "means exactly this" converse weakened (R6); cross-references to W34-c5_intergraph_perspectivity and W35-linearforms added, "15 witnesses" → 17 (R7).

TRIED_LOG id: **W44-dual-gowers-nonclassical**. Direction: NO (attempted). Status: **refuted as a route**: T1 fails at d = 3 on the 3^r family (fixed d ≥ 4 untested), and T2 has a logical gap. Route to proof: **no**.

## 0. Summary

The architecture had two halves. (T1, field-agnostic) every (1..C)-set at the centre has a dual load f = h − E h with ‖f‖_{U^d} ≥ δ(C)‖f‖_2. (T2, prime-only) an inverse theorem then gives a polynomial or bracket phase ψ correlating with f; Weil/Leibman bounds on the pencils of the points of S make that correlation o(1), and the degenerate pencils put S on a bounded-degree curve, which AGY excludes. The F_3-phases at q = 3^r were supposed to explain why T2 fails there (the YES side).

Findings, with labels:

1. **Shear dictionary (solid, elementary).** Translations of the dual group F_q² ∋ (m, b) are exactly the vertical elations (x, y) ↦ (x, y + kx + c). Among the collineations fixing V_∞ = (0:1:0) and ℓ_∞, the one inducing z ↦ t − z on the dual group is exactly the involutory homology with centre V_∞ and an affine axis (§2).
2. **Reflection identity (solid, elementary; |G| odd):** ‖f‖_{U³}⁸ = E_t ‖F_t‖_{U²}⁴ with F_t(a) = f(a) f(t − a). Hence N₃ ≥ Σ_t c_t⁴, where c_t is the normalised central self-correlation about t/2. Here N₃ = |G|‖f‖_{U³}⁸/(E f²)⁴ is the normalised statistic of the task; its random (degenerate-cube) level is 3. The identity was checked numerically to all printed digits on 12 sets (§3).
3. **The excess is a symmetry count (data plus heuristic; residual within ±0.2 on 13 of the 15 table sets; q9 Baer +15.8 and q9 unital +5.07 are excluded and explained separately).** N₃ ≈ 3 + Σ_t c_t⁴ + 3Σ_{t≠0} τ_t⁴, where τ_t is the normalised period correlation. In particular, ν_c = 1 ⇔ h has an exact dual point symmetry. In all cases observed this came from an involutory homology with centre V_∞, and among collineations fixing V_∞ and ℓ_∞ only those induce it (an exact dual symmetry need not come from a collineation at all). It is chart-dependent, and it appears equally at primes (p = 11, 31, 41, 59) and at q = 27. Random sets made invariant under that one involution give N₃ = 3.995..4.030. Under the two other involutions tested, N₃ = 2.999..3.041 (§4).
4. **The YES family defeats T1 at d = 3 (solid structure plus 3-point trend).** For the two-graph (1..4)-set at q = 3^r (r odd), every row is h(m, b) = 1 + 3·[Tr(m^{(q−7)/4} b) = 0] (b ≠ 0, m ≠ 0); equivalently β_m ∝ m^{3(q−3)/4} (Prop 4, proved, and checked at q = 27, 243). The row structure (index-3 subgroups Im(x³ ∓ mx)) is W32-vosper-critical Prop K (also W30-sumproduct); only the explicit β formula is added here. The relevant cyclotomic class has weight wt₃((q−3)/4) = r − 1, so the row phase has F₃-degree **r**, unbounded in r. Measured N₃ = 4.08, 5.99, 5.54 at q = 27, 243, 2187 (a 3-point trend, the last value sampled). So ‖f‖_{U³}/‖f‖₂ = (N₃/|G|)^{1/8} = **0.52, 0.32, 0.18**. **T1 with d = 3 fails on the 3^r family (numerical, 3 points; ρ₃ = 0.52, 0.32, 0.18). Fixed d ≥ 4 is untested. At d = r + 1, ρ_d ≥ (1 − O(1/q))/√2 by Prop 5, so the family is U^{r+1}-structured.** The F_3-structure of the YES sets is not a bounded-degree phase: U³ sees it only at the 1/|G| scale, where no inverse theorem applies.
5. **The primes behave the same way.** The 17 prime sets tested (p = 11..59; caps 4, 5, 7) are at the random level up to the symmetry count: N₃ − 3 ∈ [−0.06, +0.16] for the non-symmetric sets, ≈ +1 for the symmetric ones. This reproduces the task's numbers.
6. **T2 also has a logical gap (heuristic but concrete).** Weil degeneracy for classical phases is fine. For nilsequences on Z/p × Z/p the degeneracy set is a union of O_M(1) bounded-degree curves. S may meet those in Θ(p) points without being contained in a curve. AGY (and W38-chebotarev-closure) exclude containment only, so "correlation ⇒ S on a curve" does not follow.
7. **U⁴ is not usable at these sizes.** At q = 243, two random sets gave sampled N₄ ≈ 32.2 and 2.0. The q = 27 U⁴ "excess" in the task (10.9 vs 3.9) is within the spread: my sampled runs gave 7.7 / 8.6 for the two-graph against 4.8 ± 0.1 / 6.6 ± 2.9 for random sets. The reviewer's exact N₄ (q = 27: two-graph 8.47, random 7.33, 4.88, 5.16; p = 11: cap4 5.57, six random sets 5.4–20.2) shows that the spread is in the exact statistic itself (heavy-tailed across sets), not only in the estimator.

ROUTE TO PROOF: no. T1 with d = 3 fails on the very YES family it must cover (ρ₃ = 0.52, 0.32, 0.18; numerical, 3 points); fixed d ≥ 4 is untested, and at d = r + 1 the family is U^{r+1}-structured. The only O(1) signal at d = 3 (in 1/|G| units) is a chart-dependent count of homology/elation symmetries, shared by primes and 3^r. T2's degeneracy step does not reach AGY, which by itself kills the route.

Novelty: Gowers norms of the dual load, the shear dictionary, the reflection form of U³ and the symmetry decomposition of N₃ were not found in the repo or in the literature read. W35-pfr-km lists "U³ of h" as not computed, and W35-linearforms computed U^k only for 1_S. Searches on arXiv and OpenAlex for Gowers norms in projective-plane / blocking-set settings returned nothing relevant. The row Fourier sparsity of the two-graph (Prop 4) is the extreme char-3 instance of the pencil uncertainty already in the repo (W30-lit-typeset Lemma U, W38-joint-uncertainty), and its index-3 subgroup structure is W32-vosper-critical Prop K (also W30-sumproduct); only the explicit β formula is added. The V_∞-centred homology detector is related to the perspectivity detector with centre (0:1:0) of W34-c5_intergraph_perspectivity. W35-linearforms reported U³ z ≈ +29 for 1_S at p = 41; whether the p41 K5 homology (ν_c = 1 here) explains that too was not checked.

## 1. Setup and normalisation

S ⊂ PG(2, q). In the affine chart z ≠ 0, let h(m, b) = |S ∩ {y = mx + b}|, plus 1 if the point at infinity of slope m is in S, for (m, b) ∈ G := F_q² (as an additive group F_p^{2r}). Vertical lines and ℓ_∞ are not in G. Put f = h − E h and v = E f². At the centre, k = |S|/q ∈ [2, C] and v ≈ k (Poisson-like). Define

  N_d(f) = |G| · ‖f‖_{U^d}^{2^d} / v^{2^{d−1}},   ρ_d(f) = ‖f‖_{U^d}/‖f‖₂ = (N_d/|G|)^{2^{−d}}.

Code: N₂ and N₃ are exact (N₃ = (1/|G|)Σ_t |G|‖f·f(·+t)‖_{U²}⁴, one FFT per shift). N₃ at q = 243, 2187 is stratified/sampled. N_d for d ≥ 4 samples d − 2 shifts.

- **Degenerate level (heuristic, standard).** Cubes with some h_i = 0 have measure ≈ d/|G|. Each such face contributes ‖f²‖_{U^{d−1}}^{2^{d−1}}/v^{2^{d−1}} ≥ 1 (solid: a Gowers norm dominates the mean). For random-like f the rest averages to ≈ 0, so N₃ ≈ 3. Measured random levels: N₃ = 3.00 ± 0.01 at p = 13..59, q = 27, 243. (Correction from review: "N_d ≈ d" holds only for d = 3 at these sizes. For d ≥ 4 the fourth powers of the autocorrelations of Δ_{h1,h2}f contribute O(1), and the exact N₄ of random sets is heavy-tailed: 7.33, 4.88, 5.16 at q = 27 and 5.4–20.2 at p = 11.)
- **What an inverse theorem needs.** ρ_d ≥ δ with δ independent of q, i.e. N_d ≥ δ^{2^d}|G|. Quantitatively, U³ inverse theorems (Green–Tao math/0503014; Sanders-type bounds) and U^{s+1} theorems (Green–Tao–Ziegler 1009.3998; Manners 1811.00718; Bergelson–Tao–Ziegler 0901.2602; Tao–Ziegler 1101.1469 in low characteristic) give nothing when ρ_d is a negative power of |G|. An excess of O(1) in N_d (the "excess" of the task) means ρ_d ≍ |G|^{−2^{−d}}. That is the sparse scale, not the inverse-theorem scale. This scale mismatch between the excess form and the inverse form of T1 is the first structural problem; §5 shows that both forms fail at d = 3 (fixed d ≥ 4 untested).

## 2. Shear dictionary (solid)

**Prop 1.** (a) For (k, c) ∈ F_q², the plane map σ_{k,c}(x, y) = (x, y + kx + c) maps the line y = mx + b to y = (m + k)x + (b + c). It fixes V_∞ and every vertical line, so h_{σ^{−1}S}(m, b) = h_S(m + k, b + c). The translation group of G is the elation group E with centre V_∞ and axis through V_∞ (axis ℓ_∞ when k = 0, the vertical line x = −c/k otherwise).
(b) A collineation φ(x, y) = (αx + β, γy + δx + ε) (fixing V_∞ and ℓ_∞) induces the affine map (m, b) ↦ ((γm + δ)/α, γb + ε − β(γm + δ)/α) on G. Its linear part is [[γ/α, 0], [−βγ/α, γ]]. This is −I iff α = 1, γ = −1, β = 0, i.e. φ(x, y) = (x, −y + δx + ε): the involutory homology with centre V_∞ and axis 2y = δx + ε. It is +I iff φ ∈ E.

*Proof.* Substitute and compare coefficients. ∎

So the Gowers norms of f are averages over cubes of lines {σ^ω ℓ}. ‖f‖_{U^d}^{2^d} is a signed count of 2^d-tuples of points of S, (x_ω, (m + ω·k)x_ω + b + ω·c) ∈ S, and the only non-cancelling contributions come from x-patterns where the linear map (m, b, k, c) ↦ ((m + ω·k)x_ω + b + ω·c)_ω drops rank. These are statistics of S at density 1/p, read through a dense function, which is why their natural size is 1/|G|.

## 3. Reflection identity (solid)

**Prop 2.** Let G be a finite abelian group of odd order and f: G → ℝ. Then

  ‖f‖_{U³}⁸ = E_{t∈G} ‖F_t‖_{U²}⁴,  F_t(a) := f(a) f(t − a).

*Proof.* Every cube {x + ω·h : ω ∈ {0,1}³} is centrally symmetric about its centre: vertex ω and vertex 1 − ω sum to t := 2x + h₁ + h₂ + h₃. So Π_ω f(x + ω·h) = Π_{ω₁=0} f(x + ω·h) f(t − x − ω·h) = Π_{ω'∈{0,1}²} F_t(x + ω'₂h₂ + ω'₃h₃). Since 2 is invertible, (x, h₁, h₂, h₃) ↦ (t, x, h₂, h₃) is a bijection of G⁴. Averaging gives the claim. ∎

**Cor 2.1.** N₃ ≥ Σ_t c_t⁴ and N₃ ≥ Σ_t τ_t⁴, where c_t = Σ_z f(z)f(t − z)/Σf² and τ_t = Σ_z f(z)f(z + t)/Σf² (τ₀ = 1). In particular N₃ ≥ ν_c (the number of exact central symmetries) and N₃ ≥ 1 + ν_t (the number of nonzero exact periods). *Proof:* ‖F‖_{U²}⁴ ≥ (E F)⁴ in Prop 2 and in the standard form ‖f‖_{U³}⁸ = E_h ‖f f_h‖_{U²}⁴. ∎

Numerical check (`scripts/symfit.py`, `data/symfit_out.txt`): N₃ computed both ways agrees to three decimals on all 12 sets with |G| ≤ 1500 (q = 9, 27, p = 11..37).

## 4. The excess is a symmetry count (data plus heuristic)

**Heuristic H.** N₃ ≈ P₃ := 3 + Σ_t c_t⁴ + 3Σ_{t≠0} τ_t⁴. The three faces h_i = 0 give the 3. A centre t (cubes with centre t, measure 1/|G|) gives c_t⁴. A period t (faces h_i = t) gives 3τ_t⁴. Any other affine symmetry z ↦ Az + t with A ≠ ±I needs h_i in eigenspaces, so its pairing families have measure O(|G|^{−3/2}) or less, which is negligible.

Data (`data/symfit_out.txt`, `data/run_all_out.txt`):

| set | ν_c | ν_t | N₃ | P₃ | N₃ − P₃ | random N₃ |
|---|---|---|---|---|---|---|
| p11 cap 4 (results/q11_cap4.txt) | 1 | 0 | 4.255 | 4.303 | −0.05 | 2.998 ± 0.061 |
| p13 cap 5 (results/q13_cap5.txt) | 0 | 0 | 2.946 | 3.143 | −0.20 | 2.944 ± 0.010 |
| p17 s33 | 0 | 0 | 2.992 | 3.046 | −0.05 | 2.990 ± 0.030 |
| p19 s33 | 0 | 0 | 3.151 | 3.188 | −0.04 | 3.015 ± 0.011 |
| p23 s69 | 0 | 0 | 2.983 | 3.049 | −0.07 | 2.993 ± 0.006 |
| p31 s75 | 0 | 0 | 3.000 | 3.028 | −0.03 | 3.006 ± 0.007 |
| p31 s77 | 1 | 0 | 4.091 | 4.030 | +0.06 | 3.007 ± 0.005 |
| p37 s84 | 0 | 0 | 3.018 | 3.028 | −0.01 | 3.008 ± 0.003 |
| p37 s93 | 0 | 0 | 3.083 | 3.013 | +0.07 | 3.006 ± 0.003 |
| p43 s101 | 0 | 0 | 3.012 | 3.014 | −0.00 | 3.005 ± 0.003 |
| p41 K5 (G48) | 1 | 0 | 4.137 | 4.048 | +0.09 | 3.006 ± 0.003 |
| p59 K7 | 1 | 0 | 4.013 | 4.017 | −0.00 | 3.003 ± 0.001 |
| q27 two-graph + V_∞ | 1 | 0 | 4.080 | 4.003 | +0.08 | 3.021 ± 0.008 |
| q9 Hermitian unital | 1 | 0 | 9.093 | 4.019 | +5.07 | 2.930 ± 0.053 |
| q9 Baer PG(2,3) | 9 | 8 | 51.891 | 36.07 | +15.8 | 2.996 ± 0.072 |

(The remaining W16 witnesses at p = 17, 19, 23, 29 and p37 s77 in `run_all_out.txt` also have N₃ ∈ [2.987, 3.003] with ν_c = 0.)

Controlled experiment (`run_all.py symrand`): random sets of size 2.5p at p = 31, 43, closed under one involution, two sets each:

- (x, y) ↦ (x, −y) and (x, y) ↦ (x, −y + x + 1) (homologies with centre V_∞): N₃ = 3.995..4.030, ν_c = 1.
- (x, y) ↦ (−x, y) (centre the horizontal point) and (x, y) ↦ (−x, −y) (centre the origin, axis ℓ_∞): N₃ = 2.999..3.041, ν_c = 0.

This confirms Prop 1(b) exactly: only homologies with centre V_∞ register. The q = 9 sets are small (|G| = 81) and have large stabilisers. Baer is periodic under the 9 F_3-shears (Prop 1(a): Baer subplane AG(2,3) ⊂ AG(2,9)), so f lives on G/F_3² and N₃ = 9·N₃(G/F_3²) = 9·5.77. The unital's residual +5 comes from its large stabiliser. Both are YES sets with C = 4 = √q + 1, which is not a bounded-C family.

**Conclusion of §4 (data: 15 + 5 named sets, 16 involution-closed random sets):** at primes and at q = 27, the U³ excess over the degenerate level is, up to ±0.2 on 13 of the 15 table sets (q9 Baer +15.8 and q9 unital +5.07 excluded, explained above), the count of symmetries of S in the affine group of the dual. Those symmetries are involutory homologies with centre V_∞ and elations with centre V_∞. The count is chart-dependent: move V_∞ off the homology centre and the +1 disappears. So the statistic is a symmetry detector, blind to the characteristic.

## 5. The YES family at q = 3^r defeats T1 (solid structure, 3-point trend)

Let q = 3^r with r odd and S = {(x, x³)} ∪ {(x, −x³)} ∪ {V_∞}, with |S| = 2q (the two cubics meet only at (0, 0)). This is a (1..4)-set (checked at q = 27, 243, 2187: affine loads 1..4; vertical lines carry 1 + 1 or 2 + 1; ℓ_∞ carries 1). Its centre parameter is k = 2.

**Prop 4 (solid; corrected form per review R2).** For m ≠ 0 and b ≠ 0: h(m, b) = 1 + 3·[Tr(m^{(q−7)/4} b) = 0]; equivalently β_m ∝ m^{3(q−3)/4}. Row m = 0 is constant 2 for b ≠ 0. (The original statement used β_m = s^{e_r}, e_r = (q − 7)/4, with s ∈ {m, −m} the square; since e_r is odd, s^{e_r} = χ(m)m^{e_r}, and χ(m) ∈ F₃^* only rescales the trace, so the character branch is unnecessary.) Credit: the level-set structure {load ≥ 3} = index-3 subgroups Im(x³ ∓ mx) is W32-vosper-critical Prop K (also W30-sumproduct); only the explicit β formula is added here.

*Proof.* The load of y = mx + b is #{x³ − mx = b} + #{x³ + mx = −b}. The map L_a(x) = x³ − ax is F_3-linear with kernel {0, ±√a} if a is a nonzero square, and kernel 0 otherwise. Exactly one of m, −m is a square, so one term is identically 1 and the other is 3·[b ∈ Im L_s] (up to sign of b, which does not affect the hyperplane). Im L_s = {b : Tr(βb) = 0} for the β ≠ 0 with Tr(β(x³ − sx)) = 0 for all x. Since Tr(βx³) = Tr(β^{1/3}x), this means β^{1/3} = sβ, i.e. β^{−2} = s³, i.e. β = s^{−3/2} = s^{−3(q+1)/4} (√s = s^{(q+1)/4} because q ≡ 3 mod 4). Finally −3(q+1)/4 ≡ (q − 7)/4 mod (q − 1), because (q − 7)/4 + 3(q + 1)/4 = q − 1. ∎ Checked with 0 mismatches at q = 27, 243 (`scripts/check_rows.py`, `data/check_rows_out.txt`).

**Lemma (solid).** wt₃((3^r − 7)/4) = r for odd r ≥ 3. *Proof.* (3^r − 7)/4 = 5 + 2·Σ_{j=1}^{(r−3)/2} 3^{2j+1}: the right side is 5 + (27/4)(3^{r−3} − 1) = (3^r − 7)/4. The base-3 digits are 2 (at 3⁰), 1 (at 3¹), 2 at odd positions 3..r−2, and 0 elsewhere, for a digit sum of 3 + 2·(r − 3)/2 = r. ∎ (r = 3, 5, 7, 9 give e = 5, 59, 545, 4919 = 12₃, 2012₃, 202012₃, 20202012₃.) This lemma is arithmetically correct but beside the point (review R2): since Tr(m^{3^k a} b) = Tr(m^a b^{3^{−k}}) and b ↦ b^{3^{−k}} is F₃-linear, the relevant weight is the minimum over the cyclotomic class of 3(q−3)/4, which is wt₃((q−3)/4) = **r − 1** (classes {2, 6, 18} at q = 27, weight 2; {20, 56, 60, 168, 180} at q = 243, weight 4).

So, as a function on F_3^{2r}, (m, b) ↦ Tr(β_m b) is an F_3-polynomial of degree **r** (not "up to r + 1"); the conclusion "degree unbounded in r" stands. At q = 27 the two-graph is, up to a linear change of variables and the m = 0 row / b = 0 column, the cubic-phase control g₂, and g₅₉ = g₂₀ at q = 243; this explains why g₂, g₅ and the two-graph all have N₃ ≈ 4.1–4.2. The YES structure is a family of exact hyperplane functions on the rows: ≈ 98% of each row's energy for m ≠ 0 sits on one character pair (exact except the b = 0 entry; mean top-2 energy share 0.949 at q = 27 including the constant m = 0 row, and 0.994 at q = 243 against 0.24, 0.04 for random sets of the same size; `data/n3_strata_out.txt`). But the hyperplane rotates with m along a curve of F_3-degree r. That is the opposite of "a bounded-complexity non-classical phase".

**Prop 5 (classical controls, solid).** Let g_e(m, b) = [Tr(m^e b) = 0] on F_{3^r}². If wt₃(e) ≤ d − 2, then N_d(g_e) ≥ (1 − O(1/q))|G|·2^{−2^{d−1}}. *Proof.* f = g_e − 1/3 = (ω^Q + ω^{−Q})/3 with Q = Tr(m^e b) of F_3-degree ≤ wt₃(e) + 1 ≤ d − 1. Then |⟨f, ω^Q⟩| ≤ ‖f‖_{U^d} (the easy direction for phases of degree < d), and ⟨f, ω^Q⟩ = 1/3 + E ω^Q/3 ≥ 1/3 − 1/(3q). With v = 2/9 + O(1/q) this gives N_d ≥ (1 − O(1/q))|G|3^{−2^d}/(2/9)^{2^{d−1}} = (1 − O(1/q))|G|2^{−2^{d−1}}. ∎

Measured (`run_all.py controls, controls243`):

| function | q | wt₃(e) | N₃ | N₄ (sampled) |
|---|---|---|---|---|
| g₁ (quadratic phase) | 27 / 243 | 1 | 105.0 / 7503 (bound 45.6 / 3691) | 41 / 2330 |
| g₂ (cubic phase) | 27 / 243 | 2 | 4.20 / 3.84 ± 0.11 | 11.6 / 479 (bound ≥ 2.8 / 231) |
| g₅ | 27 | 3 | 4.20 | 12.9 |
| g₅₉ (= two-graph exponent) | 243 | 5 | 5.67 ± 0.28 | 43 |
| g₁₃ (= quadratic character, F_3-valued) | 27 | 3 | 237 | 403 |

(g₁₃: β_m = χ(m) ∈ F_3, so g depends only on (χ(m), Tr b). That is low complexity despite wt = 3, so wt₃ is an upper bound for complexity, not a lower bound.)

**The decisive measurement (`n3_strata.py`, `n3_r7.py`).** N₃ of the two-graph, split into the t = 0 face, vertical shifts t = (0, c), and the rest:

| q | |G| | N₃ | t = 0 | vertical | rest | random N₃ | ρ₃ = (N₃/|G|)^{1/8} |
|---|---|---|---|---|---|---|---|
| 27 | 729 | 4.080 (exact) | 1.001 | 0.401 | 2.678 | 3.016 | **0.52** |
| 243 | 59 049 | 5.992 ± 0.001 | 1.000 | 0.874 | 4.118 | 3.005 | **0.32** |
| 2187 | 4 782 969 | 5.538 (sampled, 260 shifts; sample values constant to printed precision) | 1.000 | 0.760 | 3.778 | — | **0.18** |

The excess beyond the one homology, N₃ − 4 = 0.08, 1.99, 1.54, is field-sensitive (it sits in the vertical and rest strata; random sets give 0.07 and 0.008 in the vertical stratum). On these 3 points (the last sampled) it looks bounded in r; this is a trend, not a proof. Even if N₃ grew slowly, ρ₃ = (N₃/|G|)^{1/8} with N₃ ≤ 6 decays. **T1 with d = 3 fails on this (1..4)-family as r → ∞** (solid for the structure, numerical for the bounded excess; a proof would need a count of solutions of the signed facet relations Σ_{ω∈U}σ_ω β(m + ω·k) = 0 over F_q⁴ for the curve β = s^{(q−7)/4}, where Lang–Weil is useless because the degree is ≈ q/4). U⁴ would need the same, and sampling at these sizes cannot decide it (§7). **Fixed d ≥ 4 is untested, not refuted** (review R1): for 4 ≤ d ≤ r, decay is plausible (a high-rank degree-r phase) but neither computed nor proved. At d = r + 1, Prop 5 with the corrected degree r of Prop 4 gives ρ_{r+1} ≥ (1 − O(1/q))·2^{−1/2}, so the family is U^{r+1}-structured, at an order that grows with q. The controls g₂, g₅, g₅₉ show no U³-structure beyond the symmetry level.

**Consequence for the architecture.** The "why primality" story assumed that the YES sets at 3^r are U^d-structured (F_3-phases) while prime sets are not. In fact neither is at d = 3 (fixed d ≥ 4 untested; the 3^r family is U^{r+1}-structured). The only U³-visible signal on either side is the symmetry count of §4. The characteristic-3 information (rows exactly one-trace functions, i.e. Fourier-sparse pencils at V_∞) is the char-3 extreme of W30 Lemma U / W38-joint-uncertainty. It is a sparse-scale phenomenon, and fixed-d Gowers norms of the dense dual see it only at relative size |G|^{−1/8}.

## 6. T2 at primes: where it breaks even with T1 granted (heuristic, concrete)

Radon inversion: ⟨h, ψ⟩ = Σ_{P∈S} Ψ(P), where Ψ(P) = Σ_{ℓ∋P, ℓ non-vertical} ψ(ℓ) is the sum of ψ along the dual line {b = y − mx} of P = (x, y).

- *Classical phases, any field (solid):* ψ = e(Tr P(m, b)/p) with deg P = D < char. Then Ψ(P) is a 1-variable sum Σ_m e(Tr P(m, y − mx)/p), so |Ψ(P)| ≤ (D − 1)√q (Weil) unless all non-constant coefficients of P(m, y − mx) vanish. That is an algebraic condition E_ψ on (x, y) of bounded degree. For D = 2 it is ≤ 2 points or one vertical line. So |⟨f, ψ⟩|/|G| ≤ k(D − 1)/√q + C·|S ∩ E_ψ|/q. This half is field-agnostic: it also holds at q = 3^r for D ≤ 2. The YES phases escape only because their F_q-degree is ≈ q/4, not because of non-classicality.
- *Nilsequences on Z/p × Z/p (the actual U³ inverse output for bounded rank and p → ∞):* the 1-D restriction along a pencil is a polynomial nilsequence in m. Quantitative Leibman gives small sums unless a horizontal character satisfies ‖η∘g‖_{C^∞} ≤ M'. With p-rational frequencies this condition says that O(M') values of a bounded-degree polynomial in (x, y) lie in [−M', M'] mod p, i.e. E_ψ is a union of O_M(1) bounded-degree curves.
- *The gap.* To contradict a correlation ≥ δ one needs |S ∩ E_ψ| = o(p). A (1..C)-set can contain Θ(p) points of a conic or cubic (a conic meets every line in ≤ 2 points), so "S has δ'p points on O_M(1) curves" is not excluded. AGY (Thm 3.1, W25/W28/W38) and W38-chebotarev-closure exclude S contained in (or covered by) such curves, not S meeting them in a positive proportion. The step "degeneracy ⇒ S on a curve ⇒ AGY" is therefore the missing step "bounded loads ⇒ intermediate-scale structure" in another form (Barrier F-energy / Barrier LF). Conic points also contribute 1 + χ(disc ℓ) to h, which is U^d-uniform by Weil, so curve parts of S do not even generate the correlation they would have to explain.

## 7. Notes on U⁴ and on the task's numbers

- The sampled N₄ estimator (one exact U² per sample) is heavy-tailed: two random sets at q = 243 gave 32.2 and 2.0, and the random-set spread at p = 13 was 7.98 ± 3.85. The task's q = 27 two-graph U⁴ = 10.9 vs 3.9 ± 0.5 is within this spread. My runs gave 7.7 vs 4.8 ± 0.1 (4000 pairs) and 8.6 vs 6.6 ± 2.9 (10 000 pairs). No U⁴ conclusion is drawn.
- The task's U³ figure of 3.98 at q = 27 used a different choice of point at infinity (minimal-cap search over slopes). I put the point at V_∞, which leaves h on G untouched, and get 4.080. The prime numbers of the task are reproduced (e.g. 2.946, 3.000, 4.091, 4.137, 4.013).
- N₂ has no universal baseline: by projection–slice (W35-pfr-km Prop 1.2) it is a function of the additive energies of the vertical fibres only (two-graph 1.49–1.59, random 1.8–2.7).

## 8. Witness trap and the q = 9/27 check

- Any field-agnostic half of a NO proof must be true on every existing prime witness. Here T1 (excess form, d = 3) is false on 13 of 17 prime sets (excess ≤ 0.16). T1 (inverse form) cannot be tested at p ≤ 59 (it needs N₃ ≥ δ⁸p², and ρ₃ ≥ 0.4 there anyway), but at d = 3 it fails on the YES family at 3^r (numerical, 3 points), which a field-agnostic statement must also cover. So at d = 3 the trap closes from both sides: small primes refute the excess form, and the 3^r family refutes the inverse form. The inverse form is refuted at d = 3 only; fixed d ≥ 4 is untested.
- q = 9/27 sanity check: a NO argument must fail at 3^r. This one does fail there, but for the wrong reason. T1 is false at 3^r (r → ∞) too, so the intended mechanism ("F_3-phases are constant on F_q-lines, so T2 fails") never comes into play. The Baer and unital values at q = 9 (51.9, 9.1) are symmetry/periodicity at |G| = 81 and C = √q + 1, not a bounded-C phenomenon.

## 9. Scripts and data (all relative to this directory; 1 core, nice 19, ≈ 15 CPU-min total)

- `scripts/gf.py`: GF(p^r) with primitive-polynomial search, loads, the two-graph, Baer, unital.
- `scripts/dualgowers.py`: dual load on F_p^{2r}, exact N₂/N₃, sampled N_d, symmetry counts ν_c, ν_t, random comparison.
- `scripts/run_all.py` (sections controls, q9, symrand, primes, controls243, twograph) → `data/run_all_out.txt`.
- `scripts/symfit.py`: reflection-identity check and the predictor P₃ → `data/symfit_out.txt`.
- `scripts/check_rows.py`: Prop 4 at q = 27, 243 → `data/check_rows_out.txt`.
- `scripts/n3_strata.py`: stratified N₃ and row energy shares → `data/n3_strata_out.txt`.
- `scripts/n3_r7.py 7 60 200`: q = 2187 → `data/n3_r7_out.txt` (≈ 5 min).

Witness inputs are read from `results/q11_cap4.txt`, `results/q13_cap5.txt`, `notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/`, and `notes/research/2026-12-11_sweep_p41_151/witnesses/`.

---

## TRIED_LOG entry draft

### W44-dual-gowers-nonclassical — Higher-order Fourier on the dense dual load: classical/bracket inverse theorems at p versus non-classical F_3-phases at 3^r
- **Wave / dir:** wave 44, `2026-12-13_wave44_dual_gowers_nonclassical/` (memo.md; scripts/gf.py, dualgowers.py, run_all.py, symfit.py, check_rows.py, n3_strata.py, n3_r7.py; data/)
- **Direction:** NO (attempted); carries out the W35-pfr-km untried variant "U³ of h".
- **Method & exact parameters:**
  - Dual load h(m, b) on G = F_q² ≅ F_p^{2r}, f = h − E h; normalised N_d = |G|‖f‖_{U^d}^{2^d}/v^{2^{d−1}} (random level ≈ d), ρ_d = (N_d/|G|)^{2^{−d}}.
  - Exact N₃ at p = 11..59 (17 prime sets), q = 9, 27; stratified/sampled N₃ at q = 243, 2187; sampled N₄; random comparisons (3–4 sets).
  - Symmetry counts ν_c, ν_t and correlations c_t, τ_t via FFT; random sets closed under one involution (p = 31, 43, four involutions).
  - Row-hyperplane controls g_e = [Tr(m^e b) = 0] at q = 27, 243.
  - About 15 CPU-min, 1 core, nice 19.
- **Outcome:**
  - SOLID: Prop 1, the shear dictionary: dual translations = elations with centre V_∞; the dual point reflection z ↦ t − z ⟺ an involutory homology with centre V_∞ and affine axis.
  - SOLID: Prop 2, the reflection identity ‖f‖_{U³}⁸ = E_t‖f(·)f(t − ·)‖_{U²}⁴ (|G| odd), so N₃ ≥ Σc_t⁴ and N₃ ≥ Στ_t⁴; checked to 3 decimals on 12 sets.
  - DATA + heuristic: N₃ ≈ 3 + Σc_t⁴ + 3Στ_t⁴ to within ±0.2 on 13 of 15 table sets (q9 Baer +15.8 and unital +5.07 explained separately). The task's "excess ≈ 1" is, in every observed case, one involutory homology with centre V_∞ (chart-dependent; ν_c = 1 ⇔ an exact dual point symmetry). Random involution-closed sets: 3.995..4.030 for centre V_∞, 2.999..3.041 otherwise. Non-symmetric cap-5 witnesses p = 13..43: N₃ − 3 ∈ [−0.06, +0.16].
  - SOLID: Prop 4, the two-graph (1..4)-set at q = 3^r (r odd) has rows h = 1 + 3[Tr(m^{(q−7)/4} b) = 0] (β_m ∝ m^{3(q−3)/4}; no character branch); cyclotomic weight wt₃((q−3)/4) = r − 1, so the F_3-degree is r, unbounded. The index-3 row structure is W32-vosper-critical Prop K (also W30-sumproduct); only the explicit β formula is added.
  - SOLID: Prop 5, the classical control N_d(g_e) ≥ |G|2^{−2^{d−1}} if wt₃(e) ≤ d − 2 (measured: N₃ = 105, 7503 for the quadratic g₁).
  - DATA (decisive): two-graph N₃ = 4.08, 5.99, 5.54 at q = 27, 243, 2187, so ρ₃ = 0.52, 0.32, 0.18 (3-point trend). T1 with d = 3 fails on the 3^r YES family; fixed d ≥ 4 is untested; at d = r + 1, ρ_d ≥ (1 − O(1/q))/√2 (Prop 5), so the family is U^{r+1}-structured. The field-sensitive excess (0.08, 1.99, 1.54 beyond the homology) is bounded and lives at the 1/|G| scale.
  - Heuristic: T2's Weil step is fine for classical phases (and field-agnostic for F_q-degree < char). For nilsequences, the degeneracy sets are O_M(1) bounded-degree curves, and S may meet them in Θ(p) points; AGY excludes only containment.
  - U⁴ is unusable at these sizes: sampled random sets at q = 243 gave 32.2 and 2.0, and the reviewer's exact N₄ is itself heavy-tailed across sets (q = 27: two-graph 8.47, random 7.33, 4.88, 5.16; p = 11: cap4 5.57, random 5.4–20.2).
  - Novelty: Gowers norms of the dual load not found in the repo / literature read; the row sparsity is the char-3 extreme of W30 Lemma U / W38-joint-uncertainty, and the row structure is W32-vosper-critical Prop K (known). Related: W34-c5_intergraph_perspectivity (perspectivity detector with centre (0:1:0)); W35-linearforms U³ z ≈ +29 for 1_S at p = 41 (whether the K5 homology explains it is unchecked).
  - ROUTE TO PROOF: no.
- **Why it stopped:** no route. (i) The field-agnostic inverse step T1 fails at d = 3 on the 3^r YES family (ρ₃ → 0 on 3 points; fixed d ≥ 4 untested); its excess form is a chart-dependent symmetry count, shared by primes and 3^r, and false on non-symmetric prime witnesses. (ii) T2's "degenerate pencils ⇒ S on a curve" is the missing "bounded loads ⇒ intermediate-scale structure" step (Barrier F-energy / LF) in another form. The char-3 structure is a sparse-scale (1/|G|) phenomenon, invisible to fixed-d Gowers norms of the dense dual.
- **Untried variants:**
  - Prove N₃ = O(1) for the two-graph family: count solutions of the signed facet relations for β = s^{(q−7)/4} over F_q⁴ (Lang–Weil useless at degree ≈ q/4; needs the F_3-linear structure of x³ − sx).
  - Relative / sparse inverse theorems with the incidence majorant (W35-pfr-km variant) applied to f, at the 1/|G| scale where the excess actually lives.
  - A chart-averaged statistic (average N₃ over all p² + p + 1 choices of V_∞) as a symmetry-free invariant; expected ≈ 3 + (number of involutory homologies in Stab(S))/(p² + p + 1).
