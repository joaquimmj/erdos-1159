# Wave 49: a prime-field proportion lemma for (1..C)-sets on a cubic (the AGY containment-vs-proportion gap)

Status: research memo, reviewed (review.md); NO-GO as a route: Theorem 1 (union–averaging) is correct, but its headline repeats the W46 union barrier (BARRIERS row 130); Cor. (e) had the Blokhuis bound in the wrong direction (corrected: unconditional threshold k/(k+C) → 0); the C = 4 moment-LP exclusion is vacuous (excluded cells are unrealisable on a cubic). Review edits 1–11 applied below.

**Lens.** Try to prove: if a (1..C)-set S ⊂ PG(2,p) has ≥ δp points on an absolutely irreducible cubic E, then C ≥ f(δ), or |S ∩ E| ≤ f(C)·p^θ with θ < 1. Tools to use: secant/tangent counts on E, the chord–tangent group law (three collinear points sum to 0), Weil/Hasse, sum-product / expansion in E(F_p), and the blocking condition for lines that miss E ∩ S. Test cases: p = 103 (δ ≈ 0.44, C = 7) and K_r (δ = 1, C = 8).

**Verdict.**
- Every *unrestricted* proportion lemma of this kind is equivalent to NO (Theorem 1, solid, elementary). This headline is a REPEAT of the W46 union barrier (BARRIERS row 130, W46 review verdict 11: union with a conic or cubic costs only +2/+3 in C); the p^θ form is a special case of it. New here are only (i) the averaging step, which makes S ∩ E = A up to ≤ C added points, and (ii) its consequence for property classes X: the near-subgroup branch and the expanding branch are separately NO-equivalent.
- The group law, Weil and sum-product enter the moment LP only through the line profile of A = S ∩ E. That profile is determined exactly by |A| and the collinear-triple count T(A) (Prop. 2, a count identity valid for any set with no 4 collinear points). With those data added, the moment LP stays feasible at C = 5 everywhere tested, and its apparent C = 4 exclusions lie in cells that no subset of a cubic realises (Prop. 3), so (|A|, T) gives the LP nothing.
- One version escapes the trivial reduction: the minimal/essential version (Lemma Ess below), where the points of S ∩ E must lie on 1-lines. A proof of it must use a property that fails in characteristic 3 (p ≠ 3 / non-strange curve): the char-3 two-graph at every q = 3^r is a minimal (1..4)-set that contains a whole cuspidal cubic, every point essential. It is also NO-equivalent under a pruning heuristic that is backed by every stored witness (§4). It is not proved.
- p = 103: A is a union of 5 cosets of E[3] on each of two Hesse members, forced by the witness's symmetry (here E[3] ⋊ ⟨−1⟩ was verified; the full stabiliser is G36 = hesse_sub, see the sibling memo `2026-12-13_wave49_p103_partial_hesse`, which is fuller and has priority on this anatomy).

ROUTE TO PROOF: no. Any lemma "Θ(p) points of a (1..C)-set on one cubic ⇒ contradiction for large p" implies NO_{C−3} by the union–averaging argument, so it cannot be easier than NO (W46 union barrier, refined by averaging). The only formulation not reduced (Lemma Ess, essential points) is reduced heuristically by pruning, and it is false in char 3 at C = 4.

---

## 0. Notation

- p is prime and N = p² + p + 1.
- E is an absolutely irreducible plane cubic over F_p (smooth, nodal or cuspidal). E(F_p) is its set of rational points, and G is the group of its smooth rational points, with a flex as origin.
- Distinct smooth points P, Q, R ∈ G are collinear iff P + Q + R = 0.
- For A ⊂ G, T(A) = number of lines that contain 3 points of A, i.e. the number of unordered distinct triples in A with zero sum.
- S is a (1..C)-set: every line ℓ has 1 ≤ |ℓ ∩ S| ≤ C.
- A = S ∩ E and B = S \ A.
- NO_C: for p ≥ p₀(C) there is no (1..C)-set in PG(2,p).

The statements considered are:
- **L(C, δ):** for p ≥ p₀(C, δ), no (1..C)-set meets any absolutely irreducible cubic in ≥ δp points.
- **L_θ(C):** |S ∩ E| ≤ f(C)·p^θ for every (1..C)-set S and every such E.
- **L_X(C, δ):** the same as L(C, δ), restricted to S ∩ E having a property X. For example, X = "ε-far from unions of ≤ k cosets of proper subgroups of G" (the expanding branch), or its complement (the near-subgroup branch).
- **M(C, δ)** ("Lemma Ess"; renamed to avoid a clash with Lemma M of the sibling p = 103 memo): for p ≥ p₀, no (1..C)-set has ≥ δp *essential* points on E. A point is essential if it lies on a line ℓ with ℓ ∩ S = {point}. Minimal (1..C)-sets are those in which every point is essential.

## 1. Theorem 1: union–averaging. Every unrestricted proportion lemma is NO (solid)

**Theorem 1.** Let T be a (1..C)-set in PG(2,p). Let E be an absolutely irreducible plane cubic over F_p, and let A ⊂ E(F_p) be arbitrary. Then there is g ∈ PGL(3,p) such that S = gT ∪ A is a (1..C+3)-set with

  A ⊆ S ∩ E ⊆ A ∪ Z,  |Z| = |gT ∩ E| ≤ ⌊C·|E(F_p)|/(p+1)⌋ ≤ ⌊C + 2C/√p⌋,

so |Z| ≤ C for p > 4C².

*Proof.*
1. Loads. E has no line component, so by Bezout every line meets E(F_p) in ≤ 3 points. This holds through a node or cusp too: such a line has ≤ 1 further point. Hence |ℓ ∩ S| ≤ |ℓ ∩ gT| + 3 ≤ C + 3. Also |ℓ ∩ S| ≥ |ℓ ∩ gT| ≥ 1.
2. Size of gT ∩ E. PGL(3,p) is transitive on points, so averaging over g gives E_g|gT ∩ E| = |T||E(F_p)|/N.
3. Size of T. Counting incidences gives |T|(p+1) = Σ_ℓ |ℓ ∩ T| ≤ CN, so |T| ≤ CN/(p+1).
4. Size of E(F_p). Hasse gives |E(F_p)| ≤ p + 1 + 2√p for smooth E, and |E(F_p)| ≤ p + 2 for singular E.
5. The minimum over g is at most the average, which gives the bound on |Z|. ∎

**Corollaries (solid).**
- (a) L(C + 3, δ) ⇒ NO_C for every δ ∈ (0, 1]. Take A = E(F_p). Conversely NO_C ⇒ L(C, δ) vacuously. So "L(C, δ) for all C" ⇔ NO, for every δ.
- (b) L_θ(C + 3) with θ < 1 ⇒ NO_C, because |S ∩ E| ≥ p + 1 − 2√p > f·p^θ for large p.
- (c) Let X be any property of subsets of G that is closed under adding ≤ C points and is satisfied by some A with |A| ≥ δp. Then L_X(C + 3, δ) ⇒ NO_C for p > 4C².
  - Example: X = "ε-far from every union of ≤ k cosets of subgroups of index ≥ 2". A uniformly random A of density δ has this property w.h.p., and adding C points changes the distance by ≤ C/p.
  - Example: X = "near-subgroup". Take A to be a coset union.
  - For the near-subgroup branch, E must be chosen with a proper subgroup of bounded index. The cuspidal G = Z/p has none, but smooth curves with rational 2-torsion exist for every p ≥ 5.
  - So both branches of the near-subgroup / expanding dichotomy are separately NO-equivalent. Bourgain-type expansion in E(F_p) cannot help unless it also controls B.
- (d) Any lower bound C ≥ f(δ) that is uniform in p satisfies f(δ) ≤ c(p) + 3 at every p, so f(1) ≤ liminf c(p) + 3. From union–averaging alone, f(1) ≤ 7 at p = 11 (c = 4) and ≤ 8 at p = 13 (c = 5). The W46 CP-SAT data are sharper: whole cuspidal cubics in (1..C)-sets at C = 5 (p = 13), C = 6 (p = 17–29) and C = 7 (p = 31–43), so f(1) ≤ 5 at p = 13, ≤ 6 at p = 17–29 and ≤ 7 at p = 31–43. The moment bound gives 4, and the moment LP with (|A|, T) adds nothing to it (Prop. 3).
- (e) The same argument with k curves of degree ≤ d costs +kd in C. Since |T| ≤ C(p+1)(1 + o(1)), the fraction of gT ∪ curves lying on the curves is at least k/(k + C) − o(1). So any statement "≥ φ₀|S| points of S lie on curves of total degree ≤ D" with φ₀ ≤ k/(k + C) − o(1) (k = D/d) is NO-equivalent, unconditionally. This threshold tends to 0 as C → ∞. (The sharper threshold k/(k + σ₀), σ₀ = |T|/p, holds only conditionally on the unknown size σ₀ of the hypothetical YES family. A lower bound on σ₀ such as Blokhuis's σ₀ ≥ 3/2 bounds that threshold from above, so it gives no support; an earlier version of this memo used it in the wrong direction.)

**Numerical illustration** (`scripts/union_test.py`, `out/union_test.txt`). With T = stored witnesses and E a smooth Hesse member, the averaging g gave |gT ∩ E| = 0 at p = 73 and 103 (average 3.4).
- S = gT ∪ E(F_p) has loads 1..10 = C + 3 at p = 73 and 103, and 1..8 at p = 13 (C = 5).
- With A a *uniformly random* 45-subset of the 117 points (additive energy 0.399, random level) we get a (1..10)-set at p = 103 with δ = 0.44 and a non-structured A. Compare the native witness: C = 7, A periodic.

**Relation to earlier work.** "Every proportion / Θ(p)-incidence lemma is NO-equivalent (+3 for a cubic)" is the W46 result (BARRIERS row 130, W46 review verdict 11; also W44 §6); the p^θ form is a special case of it. Not found in the repo / literature read: only (i) the averaging step (so that S ∩ E = A up to ≤ C points, for arbitrary A) and (ii) its consequence for property classes X, i.e. that the near-subgroup / expanding dichotomy cannot separate.

## 2. What the moment LP can see: the line profile of A (solid, plus LP data)

**Prop. 2 (exact; solid; a count identity for any set with no 4 collinear points).** For A ⊂ G with |A| = a, let N_k be the number of lines with exactly k points of A. Then

  N₃ = T(A),  N₂ = C(a,2) − 3T(A),  N₁ = a(p+1) − 2N₂ − 3N₃,  N₀ = N − N₁ − N₂ − N₃.

In particular, the number of lines B must block is

  M(A) = N − a(p+1) + C(a,2) − T(A).

*Proof.* Use inclusion–exclusion with |ℓ ∩ A| ≤ 3: 1 = k − C(k,2) + C(k,3) for k = 1, 2, 3, so Σ_ℓ[ℓ ∩ A ≠ ∅] = a(p+1) − C(a,2) + T(A). Each pair of A spans one line, which gives N₂ + 3N₃ = C(a,2). ∎

**Fourier form of T(A).** Let r(A) = #{(a, b, c) ∈ A³ : a + b + c = 0} = |G|⁻¹ Σ_χ \hat{1_A}(χ)³. Then T(A) = (r(A) − 3#{a ∈ A : −2a ∈ A} + 2#{a ∈ A : 3a = 0})/6. Prop. 2 is an arc-type count identity, valid for any set with no 4 collinear points; for A on a cubic, T(A) is the only cubic data the moment LP can use (the joint position of A relative to B is not captured by (|A|, T)). Sets with large T (near-subgroups) minimise M(A), so they make blocking cheapest; this is why the dangerous case is the structured one. Checked against direct counts on every witness in §3 (exact agreement).

**Primality in the cuspidal case (data; rearrangement theorem cited from memory).**
- For a cuspidal cubic over F_p, G = (F_p, +) has no proper subgroups.
- Exhaustively for p = 11, 13, 17, max_{|A|=k} r(A) equals the maximum over intervals (Lev-type rearrangement in Z/p): about (3/4)k² for k ≤ 2p/3.
- In F_3^r the maximum is k² (subgroups): r = 81 at k = 9, q = 9 (`out/schur_zp.txt`).
- So on a cuspidal cubic at primes T(A) ≤ (3/4 + o(1))·C(a,2)/3 for proper A of density ≤ 2/3, whereas in char 3 a subspace attains the full C(a,2)/3. This is the only primality effect found on the cuspidal group (F_p, +), and it vanishes at δ = 1. It does not extend to smooth cubics: those have subgroups of small index at primes (p = 103: Z/3 × Z/39), so T can be maximal at density 1/3 or 1/13 there.

**Prop. 3 (moment LP with cubic data; numerical, field-agnostic).**
- Setup (`scripts/curve_lp.py`): variables x_{k,b} = #lines with k points of A and b of B, with 1 ≤ k + b ≤ C. Equalities: Prop. 2, Σ b x = |B|(p+1), Σ b(b−1) x = |B|(|B|−1), and Σ k b x = a|B| (each A–B pair spans one line). We scan |B|.
- Results (`out/curve_lp_{27,103,1009}.txt`):
  - C = 5 is feasible on the whole grid (α = a/(p+1) ∈ [0.1, 1], τ = T/(C(a,2)/3) ∈ [0, 1]) at p = 1009.
  - C = 4 is infeasible at p = 1009 only in the cells (α, τ) = (0.75, 0), (0.9, ≤ 0.25) and (1, ≤ 0.5); at (0.75, 0.25) and (0.9, 0.5) the LP is feasible. At p = 103 only (0.9, ≤ 0.25) and (1, ≤ 0.25) are excluded. (An earlier description of the region matched neither file.)
  - **Every excluded cell is unrealisable.** For fixed P ∈ A the map Q ↦ −P−Q is a bijection of G, so 6T ≥ a(2a − |G| − 6), i.e. τ ≥ (2a − |G| − 6)/(a − 1). With |G| ≤ p + 1 + 2√p, at p = 1009: α = 0.75 ⇒ τ ≥ 0.58; α = 0.9 ⇒ τ ≥ 0.85; α = 1 ⇒ τ ≈ 1. At p = 103: α = 0.9 ⇒ τ ≥ 0.67. So the apparent C = 4 exclusion excludes nothing.
  - The q = 27 two-graph point (a = 28, T = 117, |B| = 26, C = 4) and the p = 103 witness point (a = 45, T = 174, |B| = 270, C = 7) are feasible.
- So adding (|A|, T(A)) to the moments never forces C ≥ 6, and on the grid it excludes no realisable point even at C = 4. This is an instance of the BARRIERS row-15 Tarski–Seidenberg barrier.

**Weil/Hasse.** In this setting Weil only fixes |E(F_p)| = p + O(√p), and through Chebotarev for the degree-3 projections it fixes the 0/1/3-point pencil profile ≈ p/3, p/2, p/6 from a generic point. Neither couples A to B, and the coupling is the whole problem (Theorem 1: A is free).

## 3. Witness anatomy (`scripts/witness_groups.py`, `out/witness_groups.txt`, `out/symmetry_p103.txt`)

| set | E | \|E(F_p)\|, G | \|A\| | structure of A | T(A) vs random | M(A)/p² | essential points of A |
|---|---|---|---|---|---|---|---|
| p = 103, C = 7, \|S\| = 315 (anatomy also in the sibling `2026-12-13_wave49_p103_partial_hesse`, which has priority) | Hesse t = 84 | 117, Z/3 × Z/39 | 45 (0.44p) | 5 full cosets of E[3]; image u·{0, ±1, ±3} in G/E[3] ≅ Z/13 | 174 vs 122 (range 106–136); energy 0.552 vs 0.385 | 0.646 | 45/45, ≥ 5 tangents each |
| same | Hesse t = 72 | 117, same | 45 | same up to a unit (image {0, ±1, ±3}) | 174 | 0.646 | 45/45 |
| p = 73, C = 7 | Hesse t = 13 | 90 | 90 (whole) | whole group | 1308 = max | 0.270 | 81/90 |
| W16 p = 37 s93, C = 5 | Hesse t = 0, 14 | 27, Z/3 × Z/9 | 27 (whole) | whole group | 111 = max | 0.454 | 27/27 |
| K_r p = 151, C = 8 | y z² = c x³ (c = 7, 139, 148, 150) | 151 smooth, Z/151 | 150 (S ∩ E(F_p) = cusp (0:1:0) + all smooth points except the flex (0:0:1), which is not in S) | whole group | 3650 = max | 0.337 | 150/150, exactly 5 tangents each |
| two-graph q = 9, C = 4 | y z² = x³ | 10 | 10 (whole) | whole group F_9 | 12 | – | 10/10 |
| two-graph q = 27, C = 4 | y z² = x³ | 28 | 28 (whole) | whole group F_27 | 117 | 0.32 | 28/28 |

Facts (solid, by direct computation):
- The p = 103 set is fixed by the E[3]-translations (x:y:z) ↦ (y:z:x) and (x : ωy : ω²z), and by the inversion (x:y:z) ↦ (y:x:z).
- These generate a subgroup of the full stabiliser, which is G36 = hesse_sub of order 36 (sibling memo `2026-12-13_wave49_p103_partial_hesse`: 11 orbits, index sets {0,±2,±6} and {0,±3,±4}; that memo has priority on this anatomy).
- So on every Hesse member, A is a union of E[3]-cosets closed under negation. The "near-subgroup" structure is inherited from the symmetry group used to build the set: a union of cosets of a subgroup of order 9 in a group of order 117. It is not a large-subgroup coset; the best coset density for any larger cyclic subgroup is 0.385 = the density.
- Its effect is +43% collinear triples over random, i.e. fewer external lines to block.
- K_r and the char-3 two-graph have A = the whole group. By Theorem 1 their δ = 1 says nothing beyond "cap ≥ c(p)".

## 4. The minimal / essential version M(C, δ) (Lemma Ess): the only unreduced form (heuristic + data)

In S = gT ∪ A, no point of A \ gT is essential, because gT already blocks every line. So Theorem 1 says nothing about M. M is implied by NO; the converse is not proved.

**Char-3 calibration (solid).** The two-graph S = {(x, x³)} ∪ {(x, νx³)} ∪ {(0:1:0)} (ν a non-square) is a (1..4)-set for every q = 3^r (computed at q = 9, 27 and, in review, 81). Two-line proof: on a non-vertical line y = mx + b, x ↦ x³ − mx is F₃-linear, and exactly one of m, m/ν is a square, so one curve gets 1 point and the other 0 or 3; m = 0 gives 2. Every one of its points is essential, so it is minimal, and it contains E(F_q) for E: y z² = x³. So M(4, 1) fails at every q = 3^r, and any proof of M must use a property that fails in characteristic 3 (p ≠ 3, or that the curve is not strange: in char 3 every point of y = x³ is a flex and all tangents are concurrent). "Must use primality" would be too strong: q = 5^r is not ruled out by this example. Credit: this is the Bruen–Fisher-type union of cuspidal cubics in PG(2,3^r) (via AGY's introduction), and W46 already called K_r its prime analogue; only the minimality / all-essential observation is new here.

**Conditional reduction by pruning (heuristic).**
- Start from S = gT ∪ E(F_p) and greedily delete points of gT while every line keeps load ≥ 1.
- A point t ∈ gT is deletable iff each of its k_t tangent lines meets E(F_p). For a generic point that happens with probability ≈ (2/3)^{k_t} (S₃-Chebotarev for the projection from t).
- When t is deleted, its tangent lines that meet E(F_p) in one point make that point essential. Essential points are never deleted later.
- So M ⇔ NO as soon as YES families have Θ(p) points with O(1) tangent lines. Every stored witness has this property (`out/tangent_profile.txt`, p = 11..167): mean k_t is 2.4–13.75 with no monotone trend (13.75 at p = 97, 10.5 at p = 137), the 1-line count is about (0.09–0.5)p² and falls with p, and at p = 107, 151, 157 the fraction with k_t ≤ 6 is 1.0.
- Run (`out/union_test.txt`): pruning gave **75/117 essential points of E at p = 103** (cap 10), 54/72 at p = 73 (cap 10) and 14/18 at p = 13 (cap 8). Full pruning keeps them, so minimal sets with these counts exist.
- For random A of density 0.39 the yield is small (4/45 at p = 103). Whole curves prune best.
- Not proved: the heuristic needs independence of the k_t tangent events under random g, which PGL(3,p) provides only for k_t ≤ 3 (it is 3-transitive on a pencil), and a bounded-tangent property of a hypothetical YES family.

## 5. The other side: robust containment (conditional; AGY/W38 in substance; REPEAT)

**Prop. 5.** Let E₁, …, E_k be curves of degree ≤ d with no line components. Suppose the monodromy of their generic line sections has a joint derangement, so that by Chebotarev ≥ η p² − O_{k,d}(p^{3/2}) lines miss ∪E_i(F_p), with η = η(k, d) > 0 (W38 Prop. E criterion; e.g. η ≥ 3^{−k}·(const) for independent cubics). Then every (1..C)-set has ≥ (η/C − o(1))|S| points off ∪E_i.

*Proof.* The off-curve part R must block those lines, and each point blocks ≤ p + 1 of them. With |S| ≤ C(p+1)(1 + o(1)) this gives |R| ≥ (η − o(1))p ≥ (η/C − o(1))|S|. ∎

This is the same counting as Lemma M of the sibling memo `2026-12-13_wave49_p103_partial_hesse` (remainder ≥ (3^{−k} − o(1))p), i.e. the W33 Closure Lemma / W38 Thm A and AGY-type counting (row 33); it is a REPEAT. It fails without a joint derangement: with ≥ 4 cubics the A₃-parts can be covered, as in W38.

**Phase diagram for "fraction φ of S on k curves of degree d".**
- φ ≥ 1 − η/C: impossible for large p (Prop. 5, conditional).
- φ ≤ k/(k + C) − o(1): NO-equivalent, unconditionally (Thm 1(e)). (φ ≤ k/(k + σ₀) only conditionally on the unknown σ₀ of a hypothetical YES family.)
- The window k/(k + C) < φ < 1 − η/C in between has no reduction and no tool. Both ends move with C: the upper end tends to 1 and the lower end to 0 as C → ∞.
- (Finite-p illustration only, no asymptotic meaning: p = 103 has φ = 81/315 = 0.26 on 2 cubics.)

## 6. Status summary

- **SOLID:**
  - Theorem 1 and Corollaries (a)–(e) (Cor. (e) in the corrected, unconditional form k/(k + C)). Headline = W46 union barrier (repeat).
  - Prop. 2 (exact line profile, valid for any set with no 4 collinear points; checked on 7 sets).
  - Char-3 two-graph minimality with a whole cuspidal cubic, all q = 3^r (Bruen–Fisher construction; minimality new).
  - p = 103 symmetry and E[3]-coset structure; witness anatomy table (anatomy repeats the sibling p = 103 memo).
  - Prop. 5 (given the Chebotarev density hypothesis; repeat of the sibling's Lemma M / W33 / W38).
  - Realisability bound τ ≥ (2a − |G| − 6)/(a − 1) for subsets of a cubic.
- **NUMERICAL:**
  - Prop. 3 (LP: C = 5 always feasible; the C = 4 exclusions lie only in unrealisable cells, so the LP excludes nothing realisable; HiGHS floating point).
  - Schur maxima = intervals at p ≤ 17.
  - Union and pruning runs; tangent profiles.
- **HEURISTIC:** the pruning reduction of M to NO.
- **CITED, NOT RE-VERIFIED:** the Lev-type rearrangement inequality in Z/p (the data agree at p ≤ 17).
- **REFUTED / closed:**
  - "a proportion lemma at fixed δ is easier than NO";
  - "the near-subgroup case is the only obstacle" (both branches are NO-equivalent; the near-subgroup structure at p = 103 is symmetry-imposed);
  - "f(δ) can grow with δ beyond c(p) + 3".
  - The earlier claims "C = 4 corner exclusion" (vacuous) and "Blokhuis gives σ₀ ≥ 3/2" as support for the threshold (wrong direction).

Novelty: the headline (proportion / Θ(p)-incidence lemmas ⇔ NO) is the W46 union barrier (BARRIERS row 130, W46 review verdict 11; W44 §6), and the p^θ form is a special case. Not found in the repo / literature read (arXiv check: AGY 2510.15332 abstract; no proportion results): only the averaging step that makes S ∩ E = A up to ≤ C points, its consequence for property classes X (near-subgroup / expanding), the Lemma Ess distinction with the char-3 minimality observation and pruning data, and the realisability bound for the LP. The p = 103 anatomy and Prop. 5 repeat the sibling `2026-12-13_wave49_p103_partial_hesse`. The char-3 two-graph is the Bruen–Fisher cuspidal-cubic construction.

## 7. Files and compute

`scripts/` (run from `scripts/`, Python 3 with numpy/scipy):
- `pg.py`: PG(2,p) toolkit, cubic group law.
- `witness_groups.py` → `out/witness_groups.txt`.
- `symmetry_p103.py` → `out/symmetry_p103.txt`.
- `curve_lp.py <p>` → `out/curve_lp_<p>.txt` (p = 27, 103, 1009).
- `schur_zp.py` → `out/schur_zp.txt`.
- `char3_twograph.py` → `out/char3_twograph.txt`.
- `union_test.py` → `out/union_test.txt`.
- `tangent_profile.py` → `out/tangent_profile.txt`. Stops at p = 167 because the dense incidence matrix exceeds memory at p ≥ 179.

Witness inputs: the sweep p41..139, wave-24 K_r, W16 and results/ files (read only).

Total compute about 8 CPU-min, 1 core, nice 19.

## 8. TRIED_LOG entry draft

### W49-proportion-AGY — Prime-field proportion lemma on a cubic (δp points of a (1..C)-set on an absolutely irreducible cubic ⇒ C ≥ f(δ) or |S ∩ E| ≤ f(C)p^θ)
- **Wave / dir:** wave 49, `2026-12-13_wave49_proportion_agy/` (memo.md; scripts/pg.py, witness_groups.py, symmetry_p103.py, curve_lp.py, schur_zp.py, char3_twograph.py, union_test.py, tangent_profile.py; out/*.txt)
- **Direction:** NO (attempted lemma), ending in a reduction barrier. Partial repeat of W46-curve-incidence-test (union lemma) and W49-p103-partial-hesse (anatomy, Chebotarev remainder).
- **Method & exact parameters:**
  - Union–averaging argument over PGL(3,p).
  - Exact line profile of A ⊂ E(F_p) via the group law (inclusion–exclusion + Fourier r(A)).
  - Moment LP with (|A|, T(A)), HiGHS, p = 27, 103, 1009, α grid 0.1..1, τ grid 0..1, C = 4, 5.
  - Exhaustive Schur maxima in Z/p (p ≤ 17) vs F_9.
  - Group anatomy of p = 103 (Hesse t = 84, 72), p = 73, p = 37 s93, K_r p = 151, char-3 two-graph q = 9, 27.
  - Union + greedy pruning at p = 13, 73, 103.
  - Tangent profiles of 24 witnesses p = 11..167.
  - About 8 CPU-min.
- **Outcome:**
  - SOLID, Theorem 1: for any (1..C)-set T, cubic E and A ⊂ E(F_p), some gT ∪ A is a (1..C+3)-set with S ∩ E = A up to ≤ C points (p > 4C²). Hence every L(C, δ), every L_θ and every structure-restricted L_X (near-subgroup or expanding branch) is NO-equivalent (headline = W46 union barrier; new: averaging and property classes). f(δ) ≤ liminf c(p) + 3. The same holds for k curves at cost +kd: proportion φ ≤ k/(k + C) − o(1) is NO-equivalent unconditionally (k/(k + σ₀) only conditionally on the unknown σ₀).
  - SOLID, Prop. 2: the line profile of A is fixed by |A| and T(A) (count identity for any set with no 4 collinear points); external lines M(A) = N − a(p+1) + C(a,2) − T(A).
  - NUMERICAL: the LP with (|A|, T) never forces C ≥ 6; its C = 4 exclusions lie only in cells unrealisable on a cubic (τ ≥ (2a − |G| − 6)/(a − 1)), so it excludes nothing. Max Schur count in Z/p = intervals (≈ 3/4 vs 1 in F_3^r), a primality effect on the cuspidal group only (smooth cubics have small-index subgroups), and it vanishes at δ = 1.
  - SOLID (repeat of W49-p103-partial-hesse): at p = 103, A = 5 E[3]-cosets on each of the Hesse members t = 84, 72 (image u·{0, ±1, ±3} in Z/13; T = 174 vs random 122); the coset structure is symmetry-imposed (full stabiliser G36). K_r p = 151: S ∩ E(F_p) = cusp + all smooth points except the flex (0:0:1), all essential with 5 tangents. The char-3 two-graph (every q = 3^r; Bruen–Fisher construction) is a minimal (1..4)-set containing a whole cuspidal cubic, all essential; a proof of Lemma Ess must use a property failing in char 3.
  - HEURISTIC: the minimal/essential version (Lemma Ess, the only form Theorem 1 does not reduce) is NO-equivalent via pruning when YES families have Θ(p) points with O(1) tangents. All witnesses have mean 2.4–13.75 tangents (no monotone trend). Pruning gave 75/117 essential points on a smooth cubic at p = 103 (cap 10).
  - CONDITIONAL, Prop. 5 (robust containment): if a joint derangement exists, ≥ (η/C)|S| points lie off the curves; AGY-type, same counting as the W49-p103-partial-hesse Lemma M (repeat).
- **Why it stopped:** a proportion lemma at any δ, θ or structure class implies NO_{C−3} by union–averaging (W46 union barrier), so the "containment vs proportion" gap of AGY is NO itself, not an intermediate step. The moment LP sees only (|A|, T(A)), and on realisable inputs that excludes nothing. The unreduced essential version fails in char 3 and is reduced heuristically by pruning.
- **Untried variants:**
  - Prove the pruning reduction for Lemma Ess rigorously: independence of k_t tangent events under PGL(3,p) for k_t > 3; a bounded-tangent lemma for (1..C)-sets (separating p prime from char 3).
  - Outer Galois points (j = 0 cubics) as blockers: from them every line meets E in 0 or 3 points.
  - The window k/(k + C) < φ < 1 − η/C for k fixed and C large.
