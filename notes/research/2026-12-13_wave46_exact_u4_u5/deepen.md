# Wave 46, deepening of W46-exact-u4-u5: Theorem A as a barrier theorem, a ramification criterion for fixed-order uniformity, and sharper constants

Status: research memo, reviewed (review_deepen.md; the parent memo.md is reviewed in review.md); mathematically sound YES-side barrier theorem (Theorem B), no route to proof. Overstatements corrected: (R) is only a sufficient condition, not "the dividing line"; "uniform bounded-cap families exist exactly in p ≤ C − 1" is NOT proved ("all known such families"); "K'_3 = 7 sharp" is numerical/heuristic; the q = 81 S_A value depends on ν. Required edits D1–D4 applied.

TRIED_LOG id: **W46-exact-u4-u5** (deepening). Direction: NO (consolidating a barrier). Inputs: memo.md and review.md in this directory. All review edits E1–E7 are applied here, in §1 (and, after the deepening, also in memo.md itself).

Summary status: **barrier, not a route.**
- The criterion (Theorem B) is solid, with proofs in §3.
- The sharper two-graph constants are solid. Some are analytic; others are computer-assisted exact moments (§4).
- The family table is solid where marked: proofs for the bounded-cap families, proofs plus exact numbers for Baer and the unital (§5).

ROUTE TO PROOF: **no** (reason at the end of §0).

## 0. Summary

Setting as in memo.md. S ⊂ PG(2, q); h(m, b) is the dual load on G = F_q² (non-vertical lines y = mx + b); f = h − E h; v = E f²; ρ_d = ‖f‖_{U^d}/‖f‖₂.

1. **Consolidated Theorem A (solid; scope corrected per E1).** On the q = 3^r (r odd) two-graph (1..4)-sets, ρ_d → 0 for every fixed d. This refutes the **field-agnostic** fixed-d T1 of W44. It says nothing about a prime-only T1. New precision: all known counterexample families have characteristic p ≤ C − 1 (§5.4; an observation about known families, not a theorem), so T1 restricted to characteristic p ≥ C is not refuted either.

2. **Theorem B (criterion; solid).**
   - Setting: a phase g(m, b) = 1_A(m)·ψ(Tr(M(m) b)) whose frequency map M is algebraic, meaning Φ(m, M(m)) = 0 on A for some Φ of degree δ in u.
   - Hypothesis (R), an *isolated singular point*: some a ∈ F̄_q has no branch of M regular at a, and every a + s, s ∈ F_q^*, is a regular point.
   - Conclusion: for every d ≥ 2,

     ‖g‖_{U^d}^{2^d} ≤ K'_d/q², with K'_d = (B_t + w)² + D_{d−2}(h_{d−2} + B_t + w) + C(h_{d−2}, 2), B_t = δ^t·t·h, t = 2^{d−2},

     where h is the pole height of the branches, w counts singular points in A, and h_j, D_j are hyperplane counts.
   - The exponent q^{−2} is sharp: ‖g‖^{2^d} ≥ C(d,2)/q² − O(q^{−3}) when A is dense.
   - Hence N_d(phase) = |G|·‖g‖^{2^d} is bounded above and below.
   - The hypothesis that Theorem A really used is (R), not "bounded algebraic degree". The false remark is replaced (E2). Pairwise Kummer independence of the shifts of M² = χ·m^{−3} is the special case e = 2 of (R) (§3.6). (R), or pairwise Kummer independence of the shifts, is a sufficient condition, not a characterisation (§3.6).

3. **Sharper constants for the two-graph (solid).**
   - Analytic: K'_3 = 273 and K'_4 = 263 182 at order q^{−2}. memo.md had K_4 ≈ 10⁸ at order q^{−1}. In q^{−1} terms the new d = 4 constant is K'_4/q = 13.4 at q = 3⁹.
   - The analytic bound gives ρ_4(f) ≤ 0.929 at q = 3⁹ and ≤ 0.697 at q = 3¹¹ (memo.md's bound was vacuous below q ≈ 10⁸).
   - Computer-assisted exact level-set moments, rigorous, give:

     | q | q²·‖g‖_{U³}⁸ ≤ | q²·‖g‖_{U⁴}¹⁶ ≤ | ρ₃(f) ≤ | ρ₄(f) ≤ |
     |---|---|---|---|---|
     | 3⁹ | 5.650 | 21.02 | 0.153 | 0.529 |
     | 3¹¹ | 5.691 | 21.00 | 0.087 | 0.394 |

   - The same method reproduces memo.md's exact values from above (15.10 ≤ 20.67 at q = 243).

4. **Family table (§5).**
   - The criterion applies to every bounded-cap YES family in the repo: the two-graph, S_A(Q) for every Q = p^e ≥ 3 (W33 construction A), and the char-2 trace triple (W33 construction B). Each is U^d-uniform for every fixed d.
   - It also applies to the one-graph KSzT/Roulleau family G_p, which is not blocking.
   - Two YES families are **not** fixed-order uniform: the Baer subplane (ρ₃ → 1, ρ₄ → ∞) and the Hermitian unital (‖f‖_{U³} ≥ 1 always; ρ₅ ≥ (1 − 1/Q)^{1/2}; ρ₆ → ∞). Both have cap √q + 1 → ∞, so neither is a fixed-C family. Their non-uniformity is a subgroup / F_p-quadratic structure of the dual load plus high-moment effects of the growing cap.
   - **No bounded-cap family in the repo is non-uniform, so no fixed-d separating statistic was found.**

ROUTE TO PROOF: no. Every known bounded-cap YES family has a dual load that is a bounded sum of (R)-phases, hence Gowers-uniform at every fixed order (Theorem B). A NO proof through a fixed-order Gowers lower bound would need a statement that fails in characteristic p ≤ C − 1 (S_A, the two-graph, the triple). It is therefore at best a "char ≥ C" or prime-only T1, and that is the missing step "bounded loads ⇒ intermediate-scale structure" again. Theorem B can only explain why the YES side is uniform. It gives no lever on the prime side.

## 1. Consolidation: review edits E1–E7 applied

- **E1 (scope).** Theorem A refutes the *field-agnostic* fixed-d T1: "for some fixed d and δ(C) > 0, every (1..C)-set at the centre of **every** PG(2, q) has ρ_d ≥ δ(C)". It is false in every order d on the (1..4)-family at q = 3^r (r odd).
  - memo.md's phrases "no fixed-order Gowers statistic of the dense dual load separates YES from NO" and "T1 dead in every order" are withdrawn.
  - A prime-only T1 (ρ_d ≥ δ on (1..C)-sets in PG(2, p)) is neither refuted nor supported. Theorem A does not address it, and the prime data at |G| ≤ 961 cannot test it (E3).
  - Added in this deepening (§5.4): a "char ≥ C" T1 (all q = p^r with p ≥ C) is not refuted by any known family either.
- **E2 (the false remark).** memo.md Remark (c), Remark (d) and §6 bullet 2 claimed that bounded algebraic degree of M implies uniformity at every fixed order. This is **false**.
  - Counterexample: M(m) = m³, or any additive M (e.g. M(m) = m) of bounded F_p-degree. Then ω^{Tr(M(m) b)} is a classical quadratic phase and ‖·‖_{U³} = 1.
  - What the proof actually uses is that M² = χ(m)·m^{−3} is *ramified at a single finite point* (m = 0). Equivalently, the shifts m ↦ (m + s)^{−3} are pairwise independent modulo squares in F̄_q(m) (Kummer independence of the shifts).
  - The general replacement is Theorem B with hypothesis (R) (§3).
  - memo.md §6's sentence "fixed-order Gowers norms are blind to bounded algebraic degree" is corrected to: blind to bounded algebraic degree **with an isolated finite singular point**. They are not blind to polynomial or Artin–Schreier (étale) frequency maps.
- **E3 (prime data).**
  - At |G| ≤ 961 every set tested, witnesses and nulls alike, has ρ₄ ≳ 0.7 (p31 witness: 0.711). The data are uninformative about a prime-only T1; "fade by p = 31" and "nowhere near N_d ≥ δ^{2^d}|G|" are withdrawn.
  - The p = 31 witness is Singer-invariant, so it is a single structured point.
  - p11, p17 and p19 have k = |S|/p < 2, outside W44's centre.
  - The cap-matched null is non-blocking and affine-only. No prime-witness computation was done in this deepening.
- **E4 (literature).**
  - For d = 3, the cube-event count Pr[Δ_{k₂,k₃}M = 0] of a power map is its second-order zero differential spectrum: Boukerrou et al., IACR ToSC 2020(1); Garg–Hasan–Riera–Stănică arXiv:2309.04219; Man–Li–Xiang–Zeng arXiv:2310.18568; Zhou–Du–Qiao–Yuan arXiv:2409.11693. Higher orders, in char 2: vanishing flats, Li–Meidl–Polujan–Pott–Riera–Stănică arXiv:2006.01941 (the review's attribution "Li–Xiong–Zeng" is corrected to this).
  - The abstracts of the three spectrum papers list x^{p^k+1}, x^{2^m+3}, x^{2^m+5}, x⁴ over F_{3^n}, and APN maps. The exponent here is not among them: in the μ-variable of §4 it is (q − 3)/4, i.e. M'(μ)⁴μ² = 1. Whether it is treated in the full texts was not checked.
  - Theorem A/B as Gowers-norm statements were not found in the repo / literature read. Fouvry–Kowalski–Michel (arXiv:1211.3282, 1405.2293; trace functions over prime fields) is an analogy, not a source.
- **E5.** M = m^{3(q−3)/4} = χ(m)·m^{(q−7)/4}, so Lemma 1 is W44 Prop 4 with β renormalised. The new ingredient is reading M²m³ = χ as an algebraic relation with an isolated ramification point, not the β formula.
- **E6.** memo.md's proof of Theorem A (iii) uses the Bézout inequality for isolated points: Fulton, *Intersection Theory*, Example 8.4.6; Heintz, Theoret. Comput. Sci. 24 (1983). X_σ is the full zero set of its n equations, because m = −s_ε is excluded by σ_ε ≠ 0 (u_ε²(m + s_ε)³ = σ_ε ≠ 0). The new proof (§3) replaces Bézout by a pole count of a norm and needs no intersection theory.
- **E7.** memo.md §4's q = 9 check of the d = 4/d = 5 coincidence uses a = 8. That is a test phase outside Lemma 1 (r even, 3(q − 3)/4 ∉ Z).

## 2. The cube event with amplitudes

Let A ⊆ F_q, let M: A → F_q, let ψ be a nontrivial additive character of F_p, Tr = Tr_{F_q/F_p}, and g(m, b) = 1_A(m)·ψ(Tr(M(m) b)) on G = F_q².

**Lemma 2' (solid; Lemma 2 of memo.md with amplitude).** Write m_ω = m + ω·k (ω ∈ {0,1}^d, k ∈ F_q^d). Then

  ‖g‖_{U^d}^{2^d} = Pr_{m,k}[ all m_ω ∈ A and E ],  E = ∩_{i=1}^d E_i,  E_i = {Δ_{k_{−i}}M(m) = 0 = Δ_{k_{−i}}M(m + k_i)}.

*Proof.* Average over b and the b-components of the cube first. The factor Π 1_A(m_ω) does not depend on them. The rest is memo.md's Lemma 2. ∎

The same holds if 1_A is replaced by an amplitude a(m) with |a| ≤ 1, with "≤" in place of "=". A sum over several selections M_1, M_2, … is handled by the triangle inequality.

## 3. Theorem B: a ramification criterion for fixed-order uniformity

### 3.1 Definitions

- An **algebraic model** of M is a polynomial Φ(m, u) ∈ F̄_q[m, u] of degree δ ≥ 1 in u, separable in u, with Φ(m, M(m)) = 0 for all m ∈ A.
- A point a ∈ F̄_q is **regular** if the u-leading coefficient of Φ(a, ·) is nonzero and Φ(a, u) has δ distinct roots. Sing = F̄_q ∖ Reg is finite.
- At a regular a, Hensel's lemma gives δ roots of Φ(a + x, u) in F̄_q[[x]] (the *branches*).
- The **pole height** is h(Φ) = Σ_{P ∈ P¹(F̄_q)} max_β max(0, −v_P(β)). Here β runs over the roots of Φ(m, ·) in an algebraic closure of the completion at P, with v_P(m − P) = 1 (or v_∞(1/m) = 1). The sum is shift-invariant: replacing m by m + s permutes the finite places.
- **Hypothesis (R) (isolated singular point).** There is a ∈ F̄_q such that
  - (R1) Φ(a + x, u) has no root u ∈ F̄_q[[x]] (no branch is regular at a), and
  - (R2) a + s is regular for every s ∈ F_q^*.
- **Hyperplanes.** For j ≥ 1 let Λ_j be the hyperplanes H_λ = {k ∈ F_q^j : λ·k = 0} with λ ∈ {−1, 0, 1}^j ∖ {0}. Their number is h_j = (3^j − 1)/2 for p odd and h_j = 2^j − 1 for p = 2.
- **Switching count.** D_j = j for p odd and D_j = h_j for p = 2 (§3.3).
- **Singular points in A.** w_t = t·|Sing ∩ A ∩ F_q|.

### 3.2 Two lemmas on vanishing sums of branches

**Lemma 3.1 (ramification independence, solid).** Assume (R). Let s_1, …, s_t ∈ F_q be distinct, c_1, …, c_t ∈ F_p^* (or F_q^*), and v ∈ F_q. Let K = F̄_q(m) and K̄ its algebraic closure. For every choice of roots β_j ∈ K̄ of Φ(m + s_j, u):

  ℓ := Σ_j c_j β_j − v ≠ 0.

*Proof.*
- Put P = a − s_1 and embed K̄ into an algebraic closure Ω of F̄_q((x)), x = m − P.
- For j ≥ 2, the point P + s_j = a + (s_j − s_1) is regular by (R2), since s_j − s_1 ∈ F_q^*. So all roots of Φ(m + s_j, ·) lie in F̄_q[[x]].
- For j = 1, P + s_1 = a, and by (R1) no root lies in F̄_q[[x]].
- If ℓ = 0, then β_1 = c_1^{−1}(v − Σ_{j≥2} c_jβ_j) ∈ F̄_q[[x]], a contradiction. ∎

**Lemma 3.2 (zero count, solid).** In the setting of Lemma 3.1, let Z = {m₀ ∈ F_q : m₀ + s_j ∈ A ∩ Reg for all j, and Σ_j c_j M(m₀ + s_j) = v}. Then

  |Z| ≤ B_t := δ^t · t · h(Φ).

*Proof.*
- Let N := Π ℓ, the product over all δ^t choices of roots (β_1, …, β_t). N is symmetric in the roots of each Φ(m + s_j, ·), so N ∈ K, and N ≠ 0 by Lemma 3.1.
- At m₀ ∈ Z every m₀ + s_j is regular, so the roots specialise and N(m₀) is the product of the numerical values. The factor with β_j(m₀) = M(m₀ + s_j) vanishes, so N(m₀) = 0.
- A nonzero rational function has at most as many zeros on A¹ as poles on P¹ (with multiplicity).
- At each place P, v_P(N) ≥ −Σ_factors Σ_j max(0, −v_P(β_j)) ≥ −δ^t·Σ_j π_P(s_j), where π_P(s) = max over roots of the pole order of Φ(m + s, ·) at P.
- Summing over P and using shift invariance gives at most δ^t·t·h(Φ) poles. ∎

The bound is used with t ≤ 2^{d−2}. B_t is increasing in t.

### 3.3 Which degenerate cubes cancel

Fix k'' = (k_3, …, k_d) ∈ F_q^{d−2}. Put s_η = η·k'' (η ∈ {0,1}^{d−2}) and F_{k''}(m) = Δ_{k''}M(m) = Σ_η (−1)^{|η|} M(m + s_η). Collecting equal shifts gives F = Σ_s c_s M(m + s) with c_s ∈ F_p.

**Lemma 3.3 (solid).**
- (i) If k'' lies on no hyperplane of Λ_{d−2}, the shifts are distinct and every c_s = ±1.
- (ii) Let p be odd and let k'' lie on exactly one hyperplane H_λ, with |supp λ| ≥ 2. Then some c_s = ±1.
- (iii) In the remaining one-hyperplane cases (|supp λ| = 1, i.e. k_j = 0; or p = 2) F may vanish identically.

*Proof.*
- s_η = s_η' iff (η − η')·k'' = 0. If k'' lies only on H_λ, then η − η' = ±λ as integer vectors when p is odd (the representative in {−1,0,1} is unique), so classes have size ≤ 2.
- Take i ≠ j in supp λ. Choose η_i so that η_i + λ_i ∉ {0,1}: η_i = 1 if λ_i = 1, η_i = 0 if λ_i = −1. Choose η_j so that η_j − λ_j ∉ {0,1}: η_j = 0 if λ_j = 1, η_j = 1 if λ_j = −1.
- Then η ± λ ∉ {0,1}^{d−2}, so η is a singleton class with coefficient ±1.
- For p = 2, η ↦ η ⊕ λ pairs every vertex and 1 + 1 = 0, so (iii) can occur. ∎

### 3.4 Theorem B

**Theorem B (solid).** Let g = 1_A(m)ψ(Tr(M(m) b)), where M has an algebraic model Φ satisfying (R). Put t = 2^{d−2}, B = B_t and w = w_t.
- For d = 2: ‖g‖_{U²}⁴ ≤ (B_1 + w_1)²/q².
- For every d ≥ 3:

  ‖g‖_{U^d}^{2^d} ≤ K'_d/q²,  K'_d = (B + w)² + D_{d−2}(h_{d−2} + B + w) + C(h_{d−2}, 2).

- Conversely, if |A| ≥ (1 − ε)q, then ‖g‖_{U^d}^{2^d} ≥ C(d,2)(1 − 2^d ε)/q² − O_d(q^{−3}). So the order q^{−2} (i.e. ‖g‖_{U^d} ≍ |G|^{−2^{−d}}, "N_d bounded") is sharp.

*Proof of the upper bound.* By Lemma 2', ‖g‖^{2^d} ≤ Pr[E ∧ vertices in A]. Split over k''. Let N_v(k'') = #{m : all m + s_η ∈ A, F_{k''}(m) = v}.

- (a, b) k'' on no hyperplane, or (p odd) on exactly one hyperplane with |supp λ| ≥ 2.
  - E_1 says F(m + k_2) = F(m), and E_2 says F(m + k_1) = F(m).
  - So Pr[E_1 ∧ E_2 | k''] ≤ Pr_{m,k_1,k_2}[F(m) = F(m + k_1) = F(m + k_2)] = Σ_v N_v³/q³ ≤ (max_v N_v)²/q².
  - After dropping zero coefficients, F has t'' ≤ t distinct shifts with nonzero coefficients (Lemma 3.3). By Lemma 3.2, N_v ≤ B + w, where w covers the m with some m + s_η ∈ Sing ∩ A.
  - Contribution: ≤ (B + w)²/q².
- (c) k'' on exactly one hyperplane H_λ of the switching type in Lemma 3.3(iii). There are at most D_{d−2} such hyperplanes, each of measure ≤ 1/q.
  - Pick i ∈ supp λ (an index ≥ 3) and use E_i: Δ_{k_{−i}}M(m) = 0 with k_{−i} = (k_1, k_2, k''_{−i}).
  - k''_{−i} lies on no hyperplane. Otherwise k'' would lie on H_{(μ,0)} ≠ H_λ.
  - Over k_2, the vector (k_2, k''_{−i}) lies on some hyperplane with probability ≤ h_{d−2}/q. Otherwise G = Δ_{k_2, k''_{−i}}M has t distinct shifts, and Pr_{m,k_1}[G(m + k_1) = G(m)] = Σ_v N_v(G)²/q² ≤ (B + w)/q.
  - Contribution: ≤ D_{d−2}(h_{d−2} + B + w)/q².
- (d) k'' on ≥ 2 hyperplanes: measure ≤ C(h_{d−2}, 2)/q², since two distinct hyperplanes through 0 meet in codimension 2.
- d = 2: Pr[M(m) = M(m + k_1) = M(m + k_2)] = Σ_v N_v(M)³/q³ ≤ (B_1 + w_1)²/q².

*Proof of the lower bound.* If k_i = k_j = 0 for some pair i ≠ j, every face difference contains a zero direction and vanishes, so E holds. Pr[k_i = k_j = 0] = q^{−2}. The cube then has 2^{d−2} distinct m-vertices, all in A with probability ≥ 1 − 2^{d−2}ε. Inclusion–exclusion over the pairs costs O(q^{−3}). ∎

**Corollary B1 (solid).** Suppose a family of dual loads satisfies f = Σ_{i=1}^J c_i g_i + E, where:
- the g_i are (R)-phases whose (δ_i, h_i, w_i) and J, |c_i| are bounded;
- E is a bounded combination of constants of size O(1/q) and indicators of subgroups of index q (each with ‖·‖_{U^d} = q^{−(d+1)/2^d});
- v ≥ v_0 > 0.

Then for every fixed d,

  ρ_d(f) ≤ v_0^{−1/2}·[Σ_i |c_i|(K'_d(Φ_i)/q²)^{2^{−d}} + ‖E‖_{U^d}] → 0.

### 3.5 Sanity checks of the constants (exact FFT; `data/deepen_phasecheck_out.txt`)

| phase | q | q²‖g‖_{U²}⁴ | Thm B | q²‖g‖_{U³}⁸ | Thm B |
|---|---|---|---|---|---|
| trace triple, M = c·m^{−2} (p = 2, δ = h = 1) | 16, 32, 64 | 0.938, 0.969, 0.984 | 1 | 5.80, 6.39, 6.69 | **7** |
| S_A, Q = 5, M⁴m⁵ = ν_j on A_j (both j) | 25, 125 | 0.240, 0.248 | 1 | 0.154, 0.205 | 73 |

For the triple, the d = 3 value appears to approach 7 − O(1/q) (the data fit about 7 − 20/q: deficits 1.20, 0.61, 0.31): the bound K'_3 = 7 = 2² + (1 + 2) looks asymptotically sharp. This is **numerical/heuristic, not proved**. Heuristically, Δ_k(1/μ) = v has 0 or 2 solutions about equally often, so Σ N_v³ ≈ 4q, and the k_3 = 0 term contributes 3. For the S_A phases the amplitude 1_{A_j} has density 1/(Q − 1), which explains the small values.

### 3.6 Remarks: what (R) covers and what it excludes

- **Kummer case.** Φ = u^e − σR with e ≥ 2, p ∤ e, R ∈ F̄_q(m), and R has a zero or pole a of order ≢ 0 (mod e) with a + F_q^* free of zeros and poles of R. Then (R) holds. memo.md's Theorem A is e = 2 (or e = 4 with σ absorbed), R = m^{−3}, a = 0.
  - The weaker pairwise condition "R(m + s)/R(m) ∉ F̄_q(m)^{*e} for s ≠ 0" also suffices for Lemma 3.1, by Artin independence of the distinct Kummer characters of the u_j. This is the "Kummer independence of the shifts of M² = χ·m^{−3}" asked for in E2.
- **Rational case** (δ = 1): M ∈ F̄_q(m) with a finite pole a such that a + F_q^* contains no pole. Example: the trace triple, M = c/μ.
- **Excluded, and genuinely non-uniform.**
  - Polynomial M, which is étale over A¹. Bounded degree gives bounded F_p-degree, hence a classical phase of bounded degree with ‖·‖_{U^{deg+2}} = 1. Examples: M = m, m³.
  - Artin–Schreier-type M (M^p − M = m, also étale). This is additive, hence non-uniform.
  - Constant M (Baer, unital; §5).

  So for bounded-degree algebraic M, (R) ("a finite singular point that is isolated modulo F_q-translation"), or more generally pairwise Kummer independence of the shifts, is a **sufficient** condition for uniformity at every fixed order; polynomial and Artin–Schreier M show that some ramification is necessary. (R) is not the dividing line: for p odd, M² = 1/(m(m − 1)) has its two singular points 0 and 1 in one F_q-orbit, so (R2) fails at both, yet R(m + s)/R(m) is a non-square for every s ≠ 0, so Lemma 3.1 and the proof of Theorem B still go through and the phase is uniform.
- **Not covered: general linearised graphs.** For a graph of a general linearised polynomial L(x) = Σ_{i ≤ D} ℓ_i x^{p^i} with ≥ 2 terms, the row frequencies satisfy Σ_i (ℓ_iβ)^{p^{−i}} = mβ. In the variable μ = m^{p^D} this is μ = P(1/β), with P a polynomial whose only finite critical value is P(0).
  - Some branches are regular there, so (R1) fails as stated. Uniformity for such graphs is **not proved here**: Lemma 3.1 would need a finer argument.
  - All the YES families in the repo have monomial graphs, so this gap does not affect the table.

## 4. The two-graph: sharper constants

### 4.1 Analytic (solid)

Put μ = m³. This is an additive automorphism of F_q, and Gowers norms are invariant under it. With M'(μ) = M(μ^{1/3}), the relation M(m)²m³ = χ(m) becomes M'(μ)⁴μ² = 1 on μ ≠ 0. So Φ = u⁴μ² − 1, δ = 4, h = 1/2 (a pole of order 1/2 at μ = 0 and a zero at ∞), with the single singular point 0.

Let g = 1[m ≠ 0]·ω^P. Then 0 ∉ A, so w = 0, and B_t = 4^t·t/2.

- B_1 = 2, B_2 = 16, B_4 = 512.
- K'_2 = 4, K'_3 = 16² + (1 + 16) = **273**, K'_4 = 512² + 2(4 + 512) + C(4,2) = **263 182**.

memo.md's decomposition reads f = g + ḡ + 1/q − 1[b = 0], since ω^P = g + 1[m = 0]. Hence

  ‖f‖_{U^d} ≤ 2(K'_d/q²)^{2^{−d}} + q^{−(d+1)/2^d} + 1/q,  v = [(q − 1)(6q − 7) + 4q − 3]/q² − (2 − 1/q)².

| q | ρ₃(f) ≤ | ρ₄(f) ≤ |
|---|---|---|
| 3⁵ | 0.774 | vacuous |
| 3⁷ | 0.433 | 1.245 (vacuous) |
| 3⁹ | 0.246 | **0.929** |
| 3¹¹ | 0.141 | 0.697 |
| 3¹³ | 0.081 | 0.526 |

These come from `data/deepen_constants_out.txt`. memo.md's bound K_4/q with K_4 = 10⁸ is vacuous for q < 10⁸ (3¹⁷).

The improvement has two sources:
- the two-face collision (E_1 ∧ E_2 instead of E_1 alone), which gains a factor q in the order;
- the pole count of a norm (Lemma 3.2) instead of Bézout on X_σ, which takes 5^n·2^n down to δ^t·t·h with t = n/2.

### 4.2 Computer-assisted exact moments (solid, exact integer counts)

**Proposition 4.3.** For g as in §4.1:
- d = 3: ‖g‖_{U³}⁸ ≤ T3' + T2'/q, with T3' = q^{−1}Σ_{k_3≠0} Σ_v N_v³/q³ and T2' = q^{−1}Σ_{k_3} Σ_v N_v²/q² for F = Δ_{k_3}M.
- d = 4: ‖g‖_{U⁴}¹⁶ ≤ T3 + 2T2/q, with T3 = q^{−2}Σ_{k_3k_4≠0} Σ_v N_v³/q³ and T2 = q^{−2}Σ_{k_3,k_4} Σ_v N_v²/q² for F = Δ_{k_3,k_4}M.

*Proof.*
- On k_3k_4 ≠ 0, Pr[E | k''] ≤ Pr[E_1 ∧ E_2 | k''] = Σ_v N_v³/q³, as in Theorem B (a).
- On k_3 = 0, Pr[E | k_3 = 0] ≤ Pr[E_3] = Pr_{m,k_1,k_2,k_4}[Δ_{k_1,k_2,k_4}M(m) = 0]. This is the collision probability of Δ_{k_2,k_4}M, i.e. T2 after relabelling. The case k_4 = 0 is the same.
- d = 3 is the same with one fewer direction. ∎

The sums are computed exactly by `scripts/deepen_moments.c`, using Zech logarithms, the scaling symmetry (k_3 → 1, which multiplies values by λ^a) and Frobenius on k_4. Variant A is the full phase ω^P (M(0) = 0); variant B is g.

| q | d = 3: q²·bound A / B | memo.md exact (A) | d = 4: q²·bound A / B | memo.md exact (A) | max generic N_v (d = 4) |
|---|---|---|---|---|---|
| 27 | 2.926 / 2.711 | 2.926 | 730.0 / 462.2 | 729 (d = r + 1) | — (degenerate) |
| 243 | 6.762 / 6.738 | 5.451 | 20.67 / 20.21 | 15.0999 | 8 |
| 2187 | 5.469 / 5.466 | 4.765 | 21.17 / 21.12 | 15.1006 | 12 |
| 19683 | 5.650 / 5.650 | — | 21.03 / 21.02 | — | 27 |
| 177147 | 5.691 / 5.691 | — | 21.00 / 21.00 | — | 18 |

Reading:
- Every bound sits above memo.md's exact values, as it must. This cross-checks both codes.
- At q = 3¹¹ the d = 4 bound is T3·q² + 2T2·q = 11.00 + 2·5.00. The level-set moments behave like Σ N³ ≈ 11q (generic F) and Σ N² ≈ 5q.
- The analytic B_4 = 512 overestimates the observed max N_v ≤ 27 by a factor of 20.
- Resulting rigorous values:

  | q | ‖g‖_{U⁴} ≤ | ρ₄(f) ≤ | ρ₃(f) ≤ |
  |---|---|---|---|
  | 3⁹ | 0.352 | **0.529** | 0.153 |
  | 3¹¹ | 0.267 | **0.394** | 0.087 |
  | 2187 | — | 0.719 | — |

  At q = 2187 the 0.719 improves memo.md's rigorous 0.833, because the m = 0 row is moved out of the phase.
- Sharpness of the exponent: Theorem B gives q²‖g‖^{16} ≥ 6 − O(1/q), and the truth is 15.10.

What was not achieved: an exact asymptotic c_4 = 15.10 via Lang–Weil on the cube variety. That needs its top-dimensional F_q-rational components, which were not identified. It is listed as an untried variant.

## 5. The known YES families: uniform at fixed order, yes or no

### 5.1 Row structure

For a graph y = φ(x) with φ additive, the load of y = mx + b is #{x : φ(x) − mx = b}. This is |ker|·1[b ∈ Im], and |ker|·1[b ∈ Im] = Σ_{β ∈ Im^⊥} ψ(Tr(βb)).

- **S_A(Q, ν)** (W33 construction A): {(x, x^Q)} ∪ {(x, νx^Q)} ∪ {(0:1:0)}, Q = p^e, e | r, e < r, Q ≥ 3, ν ∉ (F_q^*)^{Q−1}.
  - The map x ↦ ν_j x^Q − mx is F_Q-linear. It has a kernel of size Q iff m ∈ A_j := ν_j(F_q^*)^{Q−1}, and then Im^⊥ ∖ 0 = {β : β^{Q−1}m^Q = ν_j}.
  - With μ = m^Q: Φ_j = u^{Q−1}μ − ν_j, δ = Q − 1, h = 1/(Q − 1), singular point 0 ∉ A_j, w = 0. (R) holds: the branches are μ^{−1/(Q−1)}·const, and Q − 1 is prime to p.
  - Exact decomposition: f = Σ_{j=1,2} Σ_{λ ∈ F_Q^*} 1_{A_j}(m)ψ(Tr(λM_j(m) b)) − (1[b = 0] − 1/q). Each λM_j satisfies the same Φ_j.
  - Hence ‖f‖_{U^d} ≤ 2(Q − 1)(K'_d/q²)^{2^{−d}} + q^{−(d+1)/2^d} + 1/q, and v → 2.
  - The two-graph is the case Q = 3, ν = −1 (r odd).
- **Trace triple** (W33 construction B, q = 2^r): graphs c_i x², c_1 + c_2 + c_3 = 0, plus (0:1:0).
  - x ↦ c x² + mx has kernel {0, m/c}, and Im^⊥ = {0, c/m²}.
  - f = Σ_{i=1}^3 1[m ≠ 0](−1)^{Tr(c_i b/m²)} − 2(1[b = 0] − 1/q). With μ = m²: M = c_i/μ (rational, δ = h = 1, w = 0); v → 3.
  - K'_3 = 7 (sharpness numerical only, §3.5) and K'_4 = 40 (p = 2: h_2 = D_2 = 3).
- **G_p = {(x, x^p)}** (KSzT / Roulleau, one graph): the same rows as one S_A graph with Q = p, so (R) holds. But G_p has 0-secants and is not a (1..C)-set, so T1 does not apply.
- **Φ = {(x : x^p : x^{p²})}** (KSzT family (b) of W44-sg-core): the load of [u:v:w] is (p^{dim ker} − 1)/(p − 1) for ker(ux + vx^p + wx^{p²}). Equivalently it is the weight function of the trace-dual linear set of rank 2r. Its rows are push-forwards of x ↦ x^{p−p²} − m·x^{1−p²}, not character-sparse, so Theorem B does not apply. It has 0-secants and |Φ| ≈ q/(p − 1), off-centre. Not applicable; not computed.
- **Baer subplane PG(2, Q) ⊂ PG(2, Q²)**: h = 1 + Q·1_H, where H = F_Q² ⊂ G is a subgroup of index q.
- **Hermitian unital** {y^Q + y = x^{Q+1}} ∪ {(0:1:0)}, q = Q².
  - Substituting x = z + m^Q turns the line equation into N(z) = N(m) + Tr_{q/Q}(b).
  - So h = (Q + 1) − Q·1[φ = 0] with φ = N(m) + Tr_{q/Q}(b) ∈ F_Q, and f = 1 − Q·1[φ = 0] = −Σ_{λ ∈ F_Q^*} ψ_Q(λφ), v = Q − 1.
  - Verified exactly against the point-set loads at Q = 3, 5, 7 (max error 0).

### 5.2 Baer and unital: proofs of non-uniformity

**Prop 5.1 (Baer; solid).** f is H-invariant and equals Q(δ_0 − 1/q) on G/H, a group of order q.
- On an elementary abelian group of order n, ‖δ_0 − 1/n‖_{U^d}^{2^d} = n^{−(d+1)}(1 + O_d(1/n)).
- Proof: expand over T ⊆ {0,1}^d. The term for T is (−1/n)^{2^d−|T|}·n^{−rank T}, where rank T is the affine rank of T plus 1. A D-dimensional affine F_p-space contains at most 2^D cube points, so (2^d − |T|) + rank T ≥ d + 2 for T ≠ {0,1}^d, d ≥ 3.
- Hence ‖f‖^{2^d} = q^{2^{d−1}−d−1}(1 + O(1/q)), and ρ_3 → 1, ρ_d → ∞ for d ≥ 4.
- Data: ρ₃ = 0.946, 0.980, 0.990 (Q = 3, 5, 7); ρ₄ = 1.42, 1.79 (Q = 3, 5); ρ₅ = 1.87 (Q = 3). The N₃ = 51.891 at Q = 3 matches W44.

**Prop 5.2 (unital; solid).**
- (a) ψ_Q(λφ) = e(Tr_{Q/p}(λN(m) + λTr(b))/p) is an F_p-quadratic phase on G, and ⟨f, ψ_Q(λφ)⟩ = −1 for each λ ∈ F_Q^* (φ is equidistributed). Hence **‖f‖_{U³} ≥ 1 for every Q**: the dual load is not U³-uniform in absolute terms.
- (b) Exact formula.
  - Averaging over b and the cube's b-components, the 2^d values φ(x + ω·h) are z + ω·a + Σ_{i<j}ω_iω_jβ_ij. Here z and a are uniform in F_Q^{1+d}, and β_ij = Tr_{q/Q}(k_i^Q k_j) is the Gram matrix of d uniform vectors in the anisotropic plane (F_{Q²}, Tr(x^Q y)).
  - So ‖f‖_{U^d}^{2^d} = E_β E_{z,a} Π_ω F(z + ω·a + Σω_iω_jβ_ij), F = Q·1_0 − 1.
  - Checked against FFT at (Q, d) = (3, 3), (3, 4), (3, 5), (5, 3), (5, 4), (7, 3) to all printed digits.
- (c) For d ≥ 3, ‖f‖_{U^d}^{2^d} ≥ |G|^{−(d−2)}(E f^{2^{d−2}})⁴. Take h_1 = … = h_{d−2} = 0 and the ξ = 0 Fourier term. With E f⁸ ≥ (Q − 1)⁸/Q:
  - ρ₅ ≥ (1 − 1/Q)^{1/2};
  - ρ₆^{64} ≥ (Q − 1)^{32}/Q^{20} → ∞.

Data (`data/deepen_unital_formula_out.txt`):

| Q | 3 | 5 | 7 | 11 | 13 |
|---|---|---|---|---|---|
| ‖f‖_{U³}⁸ | 2.667 | 8.192 | 14.34 | 26.72 | 32.86 |
| ρ₃ | 0.799 | 0.650 | 0.570 | 0.477 | 0.447 |
| ρ₄ | 0.885 | 0.834 | — | — | — |
| ρ₅ | 0.978 | — | — | — | — |

ρ₃⁸ ≈ 2.5·Q^{−3} (fit, heuristic). ρ₃ and ρ₄ decay relative to ‖f‖₂ = √(Q − 1), but ‖f‖_{U³} itself grows (1.13 → 1.55).

Note that the unital's N₃ in this chart (13.5 at q = 9) differs from W44's 9.093. W44 used a different chart; N₃ is chart-dependent (W44 §4).

### 5.3 Table

| family | q | cap C | at centre? | dual-load structure | (R) | uniform at every fixed d? | numbers (exact) |
|---|---|---|---|---|---|---|---|
| two-graph S_A(3, −1) | 3^r, r odd | 4 | yes (k = 2) | M'⁴μ² = 1 | yes | **yes** (Thm A/B; K'_4 = 263 182) | ρ₃ = 0.52, 0.32, 0.18; ρ₄ = 0.76*, 0.56 (q = 27*, 243) |
| S_A(Q, ν), Q = p^e ≥ 3 | p^r, e \| r, e < r | Q + 1 | yes | β^{Q−1}μ = ν_j | yes | **yes** (Cor. B1) | Q = 5: ρ₃ = 0.521, 0.353 (q = 25, 125), ρ₄ = 0.851 (q = 25); Q = 3, q = 81: ρ₃ = 0.393 for ν = g, a root of x⁴ + x³ + 2 over F₃ (the primitive element of `deepen_families.py`; first non-square in its integer coding). ρ₃ is ν-dependent: 0.3918–0.3930 for 5 other ν (review_deepen.md) |
| trace triple | 2^r | 6 | yes (k = 3) | M = c_i/μ | yes | **yes** (K'_3 = 7; sharpness numerical only) | ρ₃ = 0.638, 0.544, 0.454, 0.381 (q = 16..128); ρ₄ = 0.884 (q = 16) |
| G_p (KSzT/Roulleau) | p^r | p, not blocking | no | one S_A graph | yes | yes (not a (1..C)-set) | — |
| Φ (x : x^p : x^{p²}) | p^r, r ≥ 3 | p + 1, not blocking | no (\|Φ\| ≈ q/(p−1)) | linear-set weights | n/a | not determined | — |
| Baer PG(2, √q) | square | √q + 1 → ∞ | no (k ≈ 1) | f = √q(1_H − 1/q) | fails (M constant) | **no**: ρ₃ → 1, ρ_d → ∞ (d ≥ 4) | ρ₃ = 0.946, 0.980, 0.990 |
| Hermitian unital | square | √q + 1 → ∞ | k ≈ √q | f = F∘φ, φ F_p-quadratic | fails | **no** in absolute norm (‖f‖_{U³} ≥ 1); ρ₃, ρ₄ → 0 (data), ρ₅ ≥ 0.82, ρ₆ → ∞ | ρ₃ = 0.80 … 0.45 (Q = 3..13) |
| prime witnesses (W16 etc.) | p | 5..9 | yes | unknown | — | not testable at computed sizes (E3) | memo.md §5 |

\* At q = 27 the order d = 4 = r + 1 is the structured order (W44 Prop 5).

**Answer to the judge's question (2).** Every bounded-cap YES family in the repo is fixed-order Gowers-uniform. The two non-uniform families (Baer, unital) have unbounded cap, and their non-uniformity is either low-degree structure tied to the subfield F_{√q} (index-q subgroup, F_p-quadratic map), which needs the cap √q + 1, or a high-moment effect of the growing cap at d ≥ 5. Neither gives a fixed-C separating statistic. **No fixed-d separating statistic was found.**

### 5.4 The characteristic split (solid for the listed families; observation otherwise)

Bounded-cap families with ρ_d → 0 for every fixed d exist in every characteristic p ≤ C − 1:
- p = 3: C ≥ 4 (two-graph; S_A(3, ν) for every r ≥ 2);
- p odd: C ≥ p + 1 (S_A(p, ν), r ≥ 2);
- p = 2: C ≥ 5 (S_A(4, ν), r even ≥ 4) and C ≥ 6 (triple).

All **known** such families have p ≤ C − 1. For additive families the p + 1 step is in W33: additive two-graph sets (W33 review R4) and blocking F_p-linear sets (W33 Lemma D) force a line with ≥ p + 1 points, so they cannot exist for p ≥ C. (A line with ≥ p points alone would only give p ≤ C.) It is **not proved** that uniform bounded-cap families exist only in p ≤ C − 1: Theorem B also covers non-additive rational/Kummer phases, and nothing excludes a (1..C)-set in characteristic p ≥ C whose dual load is a bounded sum of (R)-phases. So the **strongest T1 that Theorems A/B and the known families leave open is "T1 for all q of characteristic p ≥ C"**. This is weaker than field-agnostic and stronger than prime-only. No known construction tests it; that absence is the open problem itself.

## 6. Consequences for the NO architecture

- Theorem B is a **YES-side barrier theorem**. A NO argument of the form "bounded loads ⇒ ρ_d(f) ≥ δ(C) ⇒ (inverse theorem) structure ⇒ contradiction" must fail on (R)-phase dual loads. All known bounded-cap YES families are of that kind.
- Its first step must therefore use char p ≥ C (or primality). This is the missing step "bounded loads ⇒ intermediate-scale structure" (Barrier F-energy / LF) again, now with the precise statement of which algebraic structure it must exclude: dual rows of hyperplane type whose frequency map has an isolated finite ramification point.
- The YES structure (Kummer ramification of the row frequencies) is visible to algebraic detectors but not to fixed-order Fourier analysis. An algebraic detector of the form "rows are character-sparse with frequencies on a curve with an isolated branch point" at primes would be the pencil-uncertainty route (W30 Lemma U, W38-joint-uncertainty, W32-vosper-critical Prop K). There, W33's "additive structure forces a line with ≥ p + 1 points" (R4, Lemma D) already makes it invisible for C ≤ p.

## 7. Scripts and data (relative to this directory)

- `scripts/deepen_moments.c`: exact level-set moments of Δ_{k''}M for the two-graph at q = 3^r; rigorous bounds of Prop 4.3. Run `deepen_moments r` for r = 3, 5, 7, 9, 11 → `data/deepen_moments_out.txt`. About 4 CPU-min in total; r = 11 is 16 106 Frobenius classes × q.
- `scripts/deepen_constants.py [data/deepen_moments_out.txt]`: analytic K'_d for all families and ρ bounds → `data/deepen_constants_out.txt`.
- `scripts/deepen_families.py`: own GF(p^k), point sets, all-line load check, exact FFT U³/U⁴/U⁵ of the dual load for unital, Baer, S_A, trace triple and the two-graph control → `data/deepen_families_out.txt`. About 5 CPU-min.
- `scripts/deepen_unital_formula.py`: Prop 5.2(b) formula for Q ≤ 13 → `data/deepen_unital_formula_out.txt`.
- `scripts/deepen_phasecheck.py`: single-phase U², U³ against Theorem B constants (trace triple, S_A Q = 5) → `data/deepen_phasecheck_out.txt`.
- Compute: 1 core, nice 19, about 13 CPU-min in total. No prime-witness computation.

## 8. Limitations, stated plainly

- Theorem B's constants are double-exponential in d (B_t = δ^t·t·h with t = 2^{d−2}). This is enough for every fixed d but says nothing at d ≈ log q.
- The criterion does not cover graphs of general (multi-term) linearised polynomials (§3.6). The repo's families are all monomial.
- The unital's ρ₃/ρ₄ decay rates and ρ₃⁸ ≈ 2.5Q^{−3} are fits on 5 and 2 points (heuristic). Its ‖f‖_{U³} ≥ 1, the ρ₅ lower bound and the ρ₆ → ∞ claim are proved.
- The exact asymptotic constant c_4 = 15.10 of the two-graph phase is not derived.

Novelty: Theorem B (the (R) criterion with the q^{−2} sharp order), the two-face collision bound, the computer-assisted moment bounds, the unital's quadratic-map formula and the characteristic-split formulation were not found in the repo / literature read. The ingredients (Kummer theory, Hensel, norms, Gowers–Cauchy–Schwarz) are standard.

---

## TRIED_LOG entry draft

### W46-exact-u4-u5 (deepening) — Theorem A consolidated as a barrier; ramification criterion (Theorem B) for fixed-order uniformity of dual loads; sharper constants; family table
- **Wave / dir:** wave 46 deepening, `2026-12-13_wave46_exact_u4_u5/` (deepen.md, review_deepen.md; scripts/deepen_moments.c, deepen_constants.py, deepen_families.py, deepen_unital_formula.py, deepen_phasecheck.py; data/deepen_*_out.txt). Review edits E1–E7 applied in deepen.md §1 and in memo.md; D1–D4 applied.
- **Direction:** NO (barrier consolidation).
- **Method & exact parameters:**
  - Lemma 2 with amplitudes.
  - Ramification-independence lemma: an isolated singular point a gives Σ c_jβ_j ≠ v.
  - Zero count by the pole degree of the norm over all δ^t branch tuples.
  - Classification of degenerate cubes: only coordinate hyperplanes for p odd; all hyperplanes for p = 2.
  - Two-face collision E_1 ∧ E_2.
  - Exact level-set moments of Δ_{k''}m^{3(q−3)/4} at q = 3^3..3^11 (Zech logs; scaling and Frobenius reduction).
  - Exact FFT Gowers norms U³ (U⁴, U⁵ where cheap) of the dual load for unital (Q = 3, 5, 7), Baer (Q = 3, 5, 7), S_A (Q = 5: q = 25, 125; Q = 3: q = 81), trace triple (q = 16..128).
  - Quadratic-cube formula for the unital, Q ≤ 13.
  - About 13 CPU-min, 1 core, nice 19.
- **Outcome:**
  - SOLID (sufficient condition only), Theorem B: if M has an algebraic model Φ (degree δ in u, pole height h) with an isolated finite singular point (R), then ‖1_A ψ(Tr(M b))‖_{U^d}^{2^d} ≤ K'_d/q² with K'_d = (B + w)² + D_{d−2}(h_{d−2} + B + w) + C(h_{d−2}, 2) and B = δ^t·t·h, t = 2^{d−2}. The lower bound C(d,2)/q² − O(q^{−3}) makes the order sharp (phase-level N_d bounded). Corollary: ρ_d(f) → 0 for every fixed d for any dual load that is a bounded sum of (R)-phases. (R) is sufficient, not necessary (M² = 1/(m(m − 1)) is uniform outside (R)).
  - SOLID, E2 correction: memo.md's "bounded algebraic degree ⇒ uniform" is false (M = m³, additive M). The condition actually used is (R): Kummer independence of the shifts, M² = χ·m^{−3} ramified only at 0.
  - SOLID, sharper two-graph constants: K'_3 = 273, K'_4 = 263 182 at q^{−2} (memo.md: 10⁸ at q^{−1}). Analytic ρ₄(f) ≤ 0.929 at q = 3⁹, 0.697 at 3¹¹; ρ₃ ≤ 0.246 at 3⁹.
  - SOLID, computer-assisted exact moments: q²‖g‖_{U⁴}¹⁶ ≤ 21.02 (3⁹), 21.00 (3¹¹); q²‖g‖_{U³}⁸ ≤ 5.65, 5.69. Hence ρ₄(f) ≤ 0.529 (3⁹), 0.394 (3¹¹), 0.719 (2187); ρ₃(f) ≤ 0.153, 0.087. All bounds lie above memo.md's exact values (15.10 vs 20.67 at q = 243). Observed max N_v ≤ 27 against the analytic 512.
  - SOLID, family table: the two-graph, S_A(Q) for all Q = p^e ≥ 3, the char-2 trace triple (K'_3 = 7; sharpness numerical/heuristic only: 5.80, 6.39, 6.69 at q = 16, 32, 64) and the one-graph G_p are uniform at every fixed d. Baer (ρ₃ → 1, ρ₄ → ∞; data 0.946, 0.980, 0.990) and the Hermitian unital (‖f‖_{U³} ≥ 1, ρ₅ ≥ (1 − 1/Q)^{1/2}, ρ₆ → ∞; ρ₃ = 0.80 → 0.45 for Q = 3..13) are not, but have cap √q + 1 → ∞. Φ = (x : x^p : x^{p²}) is not applicable (not blocking, rows not character-sparse).
  - OBSERVATION (solid for the listed families only), characteristic split: all known uniform bounded-cap families have characteristic p ≤ C − 1 (for additive families via W33's p + 1 step: R4, Lemma D); that such families exist only there is NOT proved. "T1 for char p ≥ C" (and prime-only T1) is untouched.
  - S_A(3, ν) at q = 81: ρ₃ = 0.393 for the ν used (g, root of x⁴ + x³ + 2); ν-dependent, 0.3918–0.3930 over 5 other ν.
  - Novelty: not found in the repo / literature read. Related: second-order zero differential spectra (Boukerrou et al. ToSC 2020; arXiv:2309.04219, 2310.18568, 2409.11693), vanishing flats (arXiv:2006.01941), FKM trace-function uniformity (arXiv:1211.3282, 1405.2293; analogy only).
  - ROUTE TO PROOF: no.
- **Why it stopped:**
  - Theorem B explains why every known bounded-cap YES dual load is Gowers-uniform at fixed order. It gives no prime-side lever.
  - A fixed-order Gowers NO argument must be "char ≥ C" or prime-only in its first step, which is the missing step "bounded loads ⇒ intermediate-scale structure" again.
  - No bounded-cap non-uniform family was found, so no fixed-d separating statistic exists among known families.
- **Untried variants:**
  - Lang–Weil on the cube variety for the exact constant c_4 = 15.10 (identify its top-dimensional F_q-rational components).
  - Extend Lemma 3.1 to multi-term linearised graphs (branches partly regular at the branch point).
  - An algebraic (not Fourier) detector for "row frequencies on a curve with an isolated branch point", tested in large characteristic p ≥ C.
  - The KSzT Φ family's dual weight function, if a blocking variant at the centre exists.
