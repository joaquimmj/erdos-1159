# Wave 60: Singer moments — can Conjecture J (or a weaker input) be proved? (W60-singer-J)

Status: research memo, reviewed (review.md; required edits 1–4 in the errata section below); Conjecture J is not proved and no sufficient weaker input is proved; J^dist and J^full were conflated (corrected below); the arc inverse theorem implies NO_C (repeat of W30/W33), so the Singer track is CLOSED as a route. Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## Errata after review.md (authoritative where they differ from the text below)

1. **J definitions (§1, §3.2, §4.5, §6, §7, lead summary).** C_i(h) = Σ_c Π L(c+h_l) over distinct h_l is
   **J^dist**. J^{(0)}_j is **J^full** (deepen2 §4: distinct points, repeated classes allowed) at h = 0, with falling
   factorials Z_i = Σ(L)_i. The stress test measures J^dist_{3,4} and the diagonal Z_j only; mixed repeated-class
   patterns (e.g. Σ_c (L(c))₂L(c+h)) are untested. "J fails at the Baer subgroup" reads: "J^full fails (Z_3/main =
   7.2, Z_5/main = 262); J^dist_3 holds (max|dev|/main = 0.003)".
2. **Arc inverse theorem (§4.5, §9, TRIED_LOG).** A (1..C)-set is itself a (k; C)-arc with k ≥ p+1, so the arc inverse
   theorem plus the W33-synthesis Closure Lemma gives NO_C directly: it is S*⁺, **not weaker than NO_C**, and a repeat
   (W30-dichotomy untried variant, W33-synthesis S*⁺, W33-nie-adapt untried variant). It is withdrawn as an untried
   route to (A_C). The step from it to (A_C) also needs a robust form of Theorem B (o(p) exceptions; sketch in
   review.md item 11: a component of degree ≤ e with ≥ d/(2e) orbit points has stabiliser of order ≥ d/(4e) once
   d > 8e⁴, and Theorem B for that subgroup gives a contradiction). (A_C) also fails for every C ≥ 2 at square q
   (Kestenband subgroups: L* = 2 at (9, 13), (81, 91)).
3. **Prop. 5.1 novelty (§5, §9, AGY check).** "General i is not found in the repo" → "W29 §4.1 sketched every fixed j
   (not checked); exact formula and integer checks here". Cor. 5.2: for i ≥ 4 generic patterns also carry s ≥ 1
   terms; with the full mean square the count of bad patterns is about q^{i−2}(1+λ)^i/ε².
4. **Small corrections.** §4.2: "solid for the stated proof template" (it says nothing about cancellation over χ).
   §4.3: Z_j → 0 only for j ≥ 4 (Z_3 = O(1)). §4.4: the height identity is a routine Stickelberger-type fact; "one
   Galois orbit" only for u coprime to m; −1 ∉ ⟨p⟩ also holds at q = p^r with r odd, so it does not separate primes
   from q = 27-type fields. Prop. 3.2(1): "non-negative" (p_{C−1} = 0 at λ = 1). §7: "primality hypotheses of
   Lemma P" → "absence of the pure/lift/sub mechanisms (Lemma P at primes)". BARRIERS_INDEX citations "row 37/38" are
   file line numbers: read the wave-26 factorial-moment LP route. §6: (A_3) fails at p = 61, 67, 79 (L* = 3,
   λ ≈ 0.6–0.7); the "norm" uses the sampled pattern count (worst pair 1.42 with the full count, not 1.55).

- Proved here: a scope reduction; an exact obstruction in three formulations; a sharper reduction of what the Singer
  link needs (one class profile, not all patterns); an all-order mean-square identity.
- Computed: a stress test at 226 window pairs (p, m) with 2207 ≤ p ≤ 99721, plus controls at small primes and at
  q = 9, 27, 81, 243.
- Recommendation: **close the Singer track as a proof route.**

Date: 13 December 2026. Continues `notes/research/2026-12-13_wave59_s1_singer_invariant/deepen2.md` (with
`memo.md`, `review*.md` there), W28-p5-torusK §4, and W29-conjJ-lit.

Compute: about 17 min on one core at nice 19. Scripts are in `scripts/` (run them from that directory); outputs are
in `out/`.

Labels: **solid** (full proof here, checked numerically where possible), **sketch**, **heuristic**, **refuted**,
**computed** (exact counts, no certificate), **known in substance** (already in the repo or in the literature read).

## 0. Asgarli–Ghioca–Yip first

AGY = Asgarli–Ghioca–Yip, arXiv:2510.15332 (v2), Des. Codes Cryptogr. 94 (2026) 217. I used the statements recorded
in `novelty_log.md` / `PRIOR_ART.md` and in the wave-59 Singer memo §0 (I did not fetch the paper again).
- Thm 1.2: fewer than c₀ log q conics never block (q odd).
- Thm 1.3: ℓ(q) → ∞ for curves of degree in {2..d} when char > d.
- Thm 3.1: unions of reflexive curves of bounded total degree are not blocking for q large.
- Thm 1.4: about c_d log q curves of degree d do block.
- The v2 text never mentions Singer, torus, subgroup, Gauss/Jacobi sums or moments.

Nothing below re-proves an AGY statement. Every object here is a union of orbits of a Singer subgroup H of order
d → ∞ and index m → ∞. By wave-59 Singer Theorem B, such an orbit lies on no curve of degree < √d. So these sets are
not in AGY's class, not even as subsets. All statements are asymptotic in q, with order and index both unbounded.

## 1. Set-up (as in deepen2.md §1)

- q = p prime unless stated otherwise; Q = q³, N = q²+q+1.
- G = F_Q^*/F_q^* ≅ Z_N is the Singer group. H is the subgroup of order d = N/m and index m. The class map is
  κ: G → Z_m.
- The window is λ := (q+1)/m ∈ [λ0, C], i.e. d ≍ q.
- For one line ℓ, L(c) = |ℓ ∩ κ^{-1}(c)|. Since G is regular on lines, the multiset of L-values, and every statistic
  maximised over patterns, is the same for all lines.
- Gauss sums: g_u = Σ_c L(c) e(uc/m), with |g_u|² = q for u ≠ 0.
- Pattern counts: C_i(h) = Σ_c Π_{l≤i} L(c + h_l) with h_1 = 0. For distinct h_l, the i points are automatically
  distinct.
- Conjecture J_i: max over h of |C_i(h) − (q+1)_i/m^{i−1}| = o(q). Its arithmetic form is (M3)/(M4) of W29.
- Diagonal counts: Z_j := Σ_c (L(c))_j. This is the number of ordered j-tuples of distinct collinear points in a
  single H-orbit, counted over the m orbits and one line.

## 2. Scope: the range "d ≥ q^{1+ε}" is empty of content (solid, elementary)

**Proposition 2.1.** Fix C and ε > 0. For q ≥ q₀(C, ε), every Singer subgroup H with d ≥ q^{1+ε} satisfies
d > C·N/(q+1). Hence, by deepen2.md Corollary T0:
- (a) no H-invariant (1..C)-set exists;
- (b) every (1..C)-set S satisfies η_H(S) ≥ 1/(C(C+1)) (the robust S1 input of chain CH).

*Proof.* We have N/(q+1) < q+1, so d ≥ q^{1+ε} > C(q+1) > CN/(q+1) once q^ε > C(1+1/q). Then apply T0. ∎

Consequence: any moment theorem proved for d ≥ q^{1+ε}, of the kind the brief suggests, adds nothing to the chain.
- Theorem SM of deepen2.md already gives Poisson moments of every order j for m ≤ q^{j/(2j−2)−ε}.
- In the rest of that range, q^{1/2} < m ≤ q^{1−ε}, I can prove no moment theorem. This needs the same kind of
  cancellation as below, at a smaller deficit: SM's r-th term is m^{r−1}q^{−r/2} relative to μ^j.
- It would exclude nothing new in any case.

The only range that matters is the window d ≍ q, i.e. m ≍ q.

## 3. What the Singer link actually needs: a statement about one orbit (solid; known in substance)

**Lemma 3.1.** Let H ≤ G and put L* := max_c L(c) (the largest intersection of a line with an H-orbit).
1. Every non-empty H-invariant set has a line with at least L* points.
2. If L* ≥ C+1, then:
   - no H-invariant (1..C)-set exists;
   - every (1..C)-set S has η_H(S) ≥ 1/(C(C+1));
   - |S Δ A| ≥ q+1 for every H-invariant A with all loads ≤ C (indeed A = ∅).

*Proof.*
- (1) Let A = κ^{-1}(T) with t₀ ∈ T, and let c* attain L*. The line class j = t₀ − c* has load
  Λ(j) = Σ_{t∈T} L(t − j) ≥ L(c*).
- (2) By (1), the only H-invariant set with all loads ≤ C is ∅. Rounding S as in Lemma R of the S2 conjecture gives
  an H-invariant set with loads ≤ C. So that set is ∅, it misses all N lines, and Lemma R(c) gives N ≤ C(C+1)ηN.
  The Hamming bound is |S| ≥ q+1. ∎

Part (1) is wave-59 Singer Theorem A(1) ("C ≥ max L") and the orbit-arc lemma of W1-A16. Part (2) is the T0 argument
with "orbit size" replaced by L*. So the whole Singer link of chain CH reduces to the single-orbit statement below,
for every H in the window.

**(A_C)** L*(H) ≥ C+1. Equivalently, no orbit of H is a C-arc. Equivalently, Z_{C+1}(p, m) > 0.

Comparison with deepen2.md Proposition E. That proposition shows the *moment theorem* MT_j for all unions T is
equivalent (sandwiched) to J at all patterns. MT is therefore stronger than needed. Unions never have to be treated,
because by Lemma 3.1(1) a union is always at least as bad as its worst orbit.

**Proposition 3.2 (what diagonal moments can certify).** Call J^{(0)}_j the statement
Z_j = (q+1)_j/m^{j−1} · (1 + o(1)), i.e. J at the single pattern h = 0, order j.
1. If λ ≤ 1, no family of statements J^{(0)}_j with j ≤ C implies (A_C).
2. Let j₁(C, λ) be the least j such that J^{(0)}_{≤ j} implies (A_C). Values from the LP (`out/lp_diag.txt`, exact
   HiGHS feasibility, relative slack 0 and 2%):

   | C | λ ≤ 1 | λ = 1.5 | λ = 2 | λ = 3 | λ = 4 | λ = 6 |
   |---|---|---|---|---|---|---|
   | 4 | 5 | 4 | 4 | 3 | 2 | – |
   | 7 | 8 | 7 | 7 | 5 (6 at 2%) | 4 | 3 |
   | 10 | 11 | 10 | 10 | 8 (9) | 7 (8) | 5 |

*Proof of (1) (solid; known in substance, BARRIERS_INDEX row 37, "truncated Poisson is feasible").*
- Put p_x = (λ^x/x!)·Σ_{r=0}^{C−x}(−λ)^r/r! for x = 0..C.
- This is the inversion formula for a law on {0..C} whose factorial moments are λ^i for i ≤ C and 0 for i > C.
- For λ ≤ 1 the terms λ^r/r! decrease, so each alternating partial sum of e^{−λ} is positive, and p is a probability
  law on {0..C}.
- It matches Poisson(λ) in every factorial moment of order ≤ C, so these moments cannot force mass above C. ∎

So the diagonal route needs J^{(0)} up to order C+1 when λ ≤ 1. That is a lower bound on Z_{C+1}, i.e. (A_C) itself.
For larger λ it needs J^{(0)} up to order j₁(C, λ). Compare the all-pattern route: all m^{j−1} patterns, but only up
to order j₀(C) = 4 for C ≤ 7. One route trades uniformity over patterns for order; neither is within reach (§4).

**Range of (A_C) beyond the window (heuristic).** Under the Poisson model,
E#{c : L(c) ≥ C+1} ≈ m·λ^{C+1}/(C+1)! ≍ q·λ^C. So (A_C) is expected exactly when d ≫ q^{1−1/C}. It therefore also
covers part of W2 (d = o(q)), which deepen2 left open. For d ≪ q^{1−1/C}, single orbits are expected to be C-arcs,
and unions with k → ∞ classes have to be treated. That regime approaches the full problem.

## 4. Why J, J^{(0)} and (A_C) cannot be proved with the tools named in the brief: exact obstruction

All three statements are about Fourier coefficients g_u of one integer function L on Z_m. The magnitudes are known
exactly (|g_u|² = q). Everything else is phase information.

**4.1 Size of the needed saving (solid).**
- Write Z_j = (q+1)_j/m^{j−1} + m^{−(j−1)} Σ_{u ∈ (Z_m)^j, Σu=0, u≠0} V_j(u), with V_j as in deepen2.md Prop. 1.
- Each generic term has modulus q^{j/2}, and there are ≍ m^{j−1} of them.
- J^{(0)}_j needs the *untwisted average* of the products Π g_{u_l} over the hyperplane Σu = 0 to be o(q) (relative
  accuracy) or > −q λ^{j−1} (for (A_C)). The terms have size q^{j/2}.
- So the needed saving is q^{j/2−1}: q^{1/2} at j = 3, and q^{(C−1)/2} at j = C+1. Square-root cancellation would
  give the saving m^{(j−1)/2} ≍ q^{(j−1)/2}, which is enough with room q^{1/2}.
- J (all patterns) needs the same saving uniformly against the twists e(−u·h/m). That is W29's (M3)/(M4).

**4.2 Deligne/Weil: a dimension count (solid as stated).**
- Suppose a count of size ≍ q is written as (1/M)·Σ_{χ ∈ X} χ̄(z)·S(χ), where S(χ) is a character sum over the
  F_q-points of an n-dimensional variety V of complexity B, and |X| = M (the characters of a subgroup of index M of a
  torus).
- Then main term ≍ q^n/M ≍ q, and Deligne bounds the error by max_χ |S(χ)| ≤ B·q^{n−1/2}.
- Since the count is ≍ q (main ≍ qλ^{j−1}), this is o(q) only if n = 1 and B = o(q^{1/2}), and then M = O(1).
- So a Deligne proof of J^{(0)}_j would need a curve over F_q of complexity o(q^{1/2}) whose point count is
  Z_j + O(o(q)), twisted by boundedly many characters.
- The natural models are:
  - the Kummer curve [m]^{-1}(ℓ) ⊂ T_ns (genus ≈ m²/2 ≍ q², from Riemann–Hurwitz over ℓ ∩ T = P¹ minus 3 points,
    branching of order m at each);
  - the Fermat curve x^m + y^m = 1 over F_Q (genus ≍ m² ≍ q²);
  - the 0-dimensional schemes of Lemma Z (deepen2.md §3): weight 0, with no Riemann hypothesis to use.
- All of these are out of range by a power of q.
- Statement (solid): through these models Weil/Deligne bounds the error in C_3 or Z_3 by ≍ √Q = q^{3/2} (Fermat
  model, as in W29 §3.1), against a main term ≍ q. Weil is nontrivial only for m ≤ q^{1/2} (line loads) or
  m ≤ Q^{1/4} = q^{3/4} (cyclotomic numbers), and both ranges are inside the size regime.

**4.3 Katz / Forey–Fresán–Kowalski (sketch).**
- The thin family is the *full* family of a pushed-forward sheaf: for every χ ∈ T̂(F_q),
  g(χ^d) = Σ_{P∈ℓ} χ([d]P) = M(K_d)(χ), with K_d := [d]_* Q̄_ℓ|_{ℓ∩T}. Here [d] is multiplication by d on
  T = R_{F_Q/F_q}G_m/G_m, and χ ↦ χ^d is d-to-1 onto the characters of order | m.
- So the thin-family problem *is* a full-family Mellin problem, but for a sheaf whose complexity grows with d:
  - K_d is supported on the curve [d](ℓ);
  - that curve has degree ≍ d and ≍ d² singular points, namely the pairs {P, ζP} ⊂ ℓ with ζ ∈ T[d] ∖ 1, one for each
    of the d² − 1 nontrivial geometric d-torsion points.
- Two independent obstacles:
  - (i) Horizontal (q → ∞) Mellin equidistribution on tori of dimension ≥ 2 is not known (FFK v6, quoted by W29).
  - (ii) Even if it were, every quantitative form has error ≥ c(K_d)·q^{−1/2} with c(K_d) ≳ d. That is ≫ 1 for
    d ≍ q. The cut-off for this route is d ≤ q^{1/2−ε}, which lies deep in W2, and there J^{(0)} carries no
    asymptotic content because Z_j → 0.
- So no version of Deligne/Katz reaches d ≍ q.

**4.4 Galois-orbit / height formulation (solid computation; relevance heuristic; not found in the repo / literature read).**
- Take ℓ = the trace-zero line. Frobenius preserves it, so L(pc) = L(c). This was checked for every case in
  `out/controls.txt`, column frob_ok.
- Hence g_{pu} = g_u. The values {g_u : u ∈ (Z/m)^*} are the Galois conjugates of the single element g := g_1 of
  O_K, with K = Q(ζ_m)^{⟨p⟩} and [K:Q] = φ(m)/3. Indeed σ_a(g_1) = g_a, since g_1 ∈ Z[ζ_m].
- **Claim (solid).** h(g/√p) = (1/4)·log p exactly.
  *Proof.*
  - p is unramified in Q(ζ_m) with decomposition group ⟨p⟩, so p splits completely in K: p = 𝔭_1⋯𝔭_n.
  - We have g·ḡ = p, so v_𝔭(g) + v_𝔭(ḡ) = 1 and v_𝔭(g) ∈ {0, 1}.
  - Complex conjugation is not in ⟨p⟩ (Lemma P of deepen2: −1 ∉ ⟨p⟩ mod m at primes). So 𝔭̄ ≠ 𝔭, and
    v_𝔭(ḡ) = v_{𝔭̄}(g). Hence g is divisible by exactly one prime of each pair {𝔭, 𝔭̄}, i.e. by exactly n/2 of the n
    primes.
  - All archimedean absolute values of g²/p equal 1. At 𝔭 ∤ g, |g²/p|_𝔭 = p; at 𝔭 | g, it is p^{−1}.
  - So h(g²/p) = (1/2)·log p and h(g/√p) = (1/4)·log p. ∎
- Consequence: Bilu-type equidistribution of conjugates (and its quantitative forms, with discrepancy ≪ √(h + log n/n))
  needs h → 0. Here h ≍ log p, so it says nothing, even for the *marginal* distribution of the angles of g_u.
- J needs more than marginals in any case: it needs joint, additively twisted correlations of σ_{u1}g, σ_{u2}g and
  σ_{u1+u2}g.
- The only exact phase information available is: Stickelberger (the ideal (g), fixed above), the Galois relations,
  the multiplier relation, and the Gauss–Jacobi product relations. None of these constrains the arguments of
  individual conjugates.

**4.5 The arc formulation and its 3^r test (solid; route open).** (A_C) says that Singer orbits of size ≍ q at primes
are not C-arcs. This would follow from two inputs:
- wave-59 Theorem B (an orbit lies on no curve of degree < √d), and
- an "inverse theorem for large arcs": every (k; C)-arc of PG(2, p) with k ≥ λ0·p lies, up to o(p) points, on a curve
  of degree ≤ f(C, λ0).

The inverse theorem is known only near the extremal sizes:
- Segre–Voloch: 2-arcs of size > (44/45)p lie on a conic;
- Barlotti/Ball bounds for C-arcs of size ≳ (C−1)p.

It is **false at square orders**:
- At q = 9 and q = 81 the Kestenband subgroup (m = q + √q + 1, d = q − √q + 1) has L* = 2 (`out/controls.txt`).
- So its orbits are 2-arcs of size ≈ q, and by Theorem B they lie on no curve of degree < √d.
- So (A_2) fails at every square q, and any proof of (A_C), or of the arc inverse theorem, must use non-squareness;
  at primes this is Lemma P.
- At q = 9^r the Baer subgroup (m = q − √q + 1) has L* = √q + 1 (4 at q = 9, 10 at q = 81), so (A_C) holds there,
  while J fails badly: Z_3/main = 7.2 and Z_5/main = 262 at q = 81.

**Exact obstruction, in one sentence.** Each sufficient input:
- J (all patterns, j ≤ j₀(C)),
- J^{(0)} (one pattern, j ≤ j₁(C, λ) ≤ C+1),
- (A_C) (positivity of Z_{C+1}),

is a statement about the phases of a thin family of m ≍ Q^{1/3} Gauss sums of F_{p³} (one Galois orbit of height
(1/4)log p), at relative accuracy that needs a saving q^{j/2−1}. The available tools stop at the following points:
- Weil/Deligne: m ≤ q^{1/2} or m ≤ Q^{1/4} (both in the size regime);
- Jacobi equidistribution: family size ≥ Q^{1/2+ε} and no rate (W29);
- Katz/FFK: unknown for 2-dimensional tori, and complexity ≍ d anyway;
- Bilu: needs height → 0;
- Stepanov/sum-product: one-sided, prime fields, |H| below the required size (W29).

None of these reaches m ≍ q.

## 5. What *is* provable: the mean-square layer, all orders (solid; extends W29 §4.1 from i = 3 to all i)

**Proposition 5.1.** For every i ≥ 2 and every m | N,

  Σ_{h ∈ Z_m^{i−1}} C_i(h)² = m^{−(i−1)} Σ_{s=0}^{i} C(i,s)(q+1)^{2s} q^{i−s} A_{i−s},
  where A_n := #{u ∈ (Z_m∖0)^n : Σu = 0} = ((m−1)^n + (−1)^n(m−1))/m.

The s = 0 term, q^i A_i/m^{i−1}, is exactly Σ_h dev_i(h)², where dev_i is the part of C_i coming from frequency
vectors with all u_l ≠ 0.

*Proof.* C_i(h) = m^{−(i−1)} Σ_{Σu=0} Π_l g_{u_l} e(−u·h/m). Apply Parseval on Z_m^{i−1}, with |g_0| = q+1,
|g_u|² = q, and group the frequency vectors by the number s of zero coordinates. ∎

*Check* (`scripts/meansquare.py`, `out/meansquare.txt`): exact integer equality in all 12 cases, at
(p,m) = (67,31), (79,43), (211,111), (29,13), (37,67) and i = 3, 4, 5.

**Corollary 5.2.**
- The mean of dev_i² over patterns is q^i A_i/m^{2(i−1)} = main·(1 + O(1/q + 1/m)).
- Hence, for each fixed i, J_i holds at error εq for all but O(λ^{i−1}m^{i−2}/ε²) of the m^{i−1} patterns, a fraction
  O(λ^{i−1}/(ε²q)).
- For i = 3 this is W29 §4.1; the general i is not found in the repo. Like W29's statement, it cannot handle an
  adversarial pattern.
- It is also useless for (A_C): Z_j is a single number and does not average over anything. All lines are equivalent
  under G, so there is no averaging over lines either. This is the structural reason the Singer problem has no
  "almost all" escape.

## 6. Numerical stress test, primes 10³..10⁵, window λ ∈ [0.5, 6] (computed)

Script: `scripts/stress.py` (seed 7), `scripts/analyze.py`. Outputs: `out/stress_main.txt`,
`out/stress_summary.txt`. Wall time 564 s.

**Sample.**
- Every 40th prime in [1000, 100000]: 84 primes with window divisors, 226 pairs (p, m), λ ∈ [0.525, 5.96], up to
  p = 99721 and m = 149389.

**Per pair, computed:**
- L, via vectorised F_{p³} arithmetic. Cross-checked against an independent log-table implementation on the
  trace-zero line: histograms equal, and the difference-set autocorrelation equals d exactly (`scripts/test_lib.py`).
- J_3: every generic pattern (h₁, h₂) when m ≤ 2500 (12 pairs, up to 4.8·10⁶ patterns). Otherwise all h₂ for 300
  random h₁, i.e. up to 4.5·10⁷ patterns per pair.
- J_4: all h₃ for 60 random (h₁, h₂), up to 9·10⁶ patterns.
- Diagonal: Z_3..Z_6 against their Poisson means.
- L* against the Poisson prediction k* = max{k : m·P(Pois(λ) ≥ k) ≥ 1}.

**Results by prime range** (dev = C − (q+1)_i/m^{i−1}; "norm" = max|dev| / √(main·2 ln #patterns)):

| p range | pairs | J_3 max\|dev\|/main | J_3 norm (mean, max) | J_3 rms/√main | J_4 max\|dev\|/main | max\|z₃\|, max\|z₄\| (diagonal) | min L* | L* − k* |
|---|---|---|---|---|---|---|---|---|
| 2·10³–10⁴ | 25 | ≤ 0.205 | 1.11, 1.55 | 0.989–1.001 | ≤ 0.548 | 1.57, 3.40 | 5 | −2..+5 |
| 10⁴–3·10⁴ | 57 | ≤ 0.078 | 1.04, 1.31 | 0.998–1.002 | ≤ 0.186 | 3.71, 5.46 | 5 | −2..+2 |
| 3·10⁴–10⁵ | 144 | ≤ 0.062 | 1.02, 1.32 | 0.998–1.001 | ≤ 0.121 | 2.00, 3.21 | 5 | −2..+3 |

Fits over all 226 pairs:
- log(J_3 max|dev|/main) = 1.79 − **0.503** log p − 1.016 log λ;
- log(J_4 max|dev|/main) = 2.34 − **0.488** log p − 1.121 log λ.

**Reading (heuristic).**
1. The worst deviation over all sampled patterns scales like p^{1/2} (exponent 0.503 for J_3, 0.488 for J_4).
   - The Gaussian-extreme normalisation stays at 1.0–1.55 for J_3 across two decades of p, with no upward drift.
   - This is the square-root behaviour J predicts. It is far from any p^{1−δ} failure.
   - The worst pair is p = 7639, m = 5817 (norm 1.55, relative 0.073).
   - The J_4 Gaussian-normalised maxima (1.8–5.0) are larger only because dev_4 also carries the 3-point sub-pattern
     variance. It grows with λ, as it should; max/main → 0 at rate p^{−1/2}.
2. The mean square is exactly at the Parseval value (rms/√main = 1.000 ± 0.002, forced by Proposition 5.1). As W29
   noted, this is not evidence; only the maxima are.
3. Diagonal moments are Poisson within sampling error, apart from heavy-tailed z₅, z₆ at small λ.
   - The largest is p = 23431, m = 39553, λ = 0.59: L* = 7 > k* = 6, z₄ = 5.5.
   - A single class with 7 points dominates there. This is an extreme-value artefact of the normalisation, not a
     drift.
4. (A_C) data: L* ≥ 5 for all 226 pairs, and L* ≥ k* − 2 always. Distribution of L*: 5 (13 pairs), 6 (40), 7 (34),
   8 (15), …, 18 (1). The median L* is 6, 8, 11, 14 in the λ bands [0.5,1), [1,2), [2,4), [4,6].
   - So no window subgroup at a sampled prime has 4-arc orbits, and L* tracks the Poisson extreme value
     ≈ log m / log log m.
   - This also shows that the Singer link at C ≥ L* is numerically *false as a route to large C*: at p ≈ 10⁵ and
     λ ≈ 0.6, L* is only 5–6. A Singer-invariant set therefore cannot be excluded by the single-orbit bound for C ≥ 6
     at these p. For such C the unions themselves must be excluded through moments, i.e. J is needed again. This
     agrees with the lottery picture (BARRIERS_INDEX row 38).

**Controls** (`scripts/controls.py`, `out/controls.txt`; full J_3 maximum over all patterns):
- Small primes 7–373, every m with λ ∈ [0.3, 8]: J_3 norm 0.18–1.62; L* ≥ k* − 1 except at p = 29, m = 13 (L* = 4,
  k* = 5). Frobenius symmetry L(pc) = L(c) holds in every case.
- **q = 9** (N = 91):
  - m = 7 (Baer, λ = 1.43): L* = 4 = √q + 1, Z_3/main = 1.63.
  - m = 13 (Kestenband, λ = 0.77): L* = 2, Z_3 = Z_4 = 0. (A_2) fails.
- **q = 27** (N = 757 prime): no proper non-trivial Singer subgroup, so the window is empty.
- **q = 81** (N = 7·13·73):
  - m = 73 (Baer, λ = 1.12): L* = 10, Z_3/main = 7.22, Z_4/main = 46.7, Z_5/main = 262. J fails; (A_C) holds for
    C ≤ 9.
  - m = 91 (Kestenband, λ = 0.90): L* = 2, Z_3 = 0. (A_2) fails.
  - m = 13 (λ = 6.3, outside the window): Poisson-like.
- **q = 243** (N = 13·4561): no divisor in the window.

## 7. How this plugs into the chain, and what fails at q = 27

Chain CH (S2-conjecture §5.4): S2-AI(C) together with robust S1 for every H ∈ K implies no (1..C)-set for p large.
Singer part of "robust S1 for H":

| range of d | input | status |
|---|---|---|
| d ≥ q^{1+ε} (and all d > CN/(q+1)) | T0 / Prop. 2.1 | solid |
| window d ≍ q | Lemma 3.1 + (A_C); or J^{(0)}_{≤ j₁(C,λ)} (Prop. 3.2); or J^{full}_{≤ j₀(C)} via deepen2 Prop. E | conditional; every condition is a thin-family phase statement (§4); data fully consistent with J at the square-root scale (§6) |
| q^{1−1/C} ≪ d = o(q) | (A_C) (heuristically true) | open |
| d ≪ q^{1−1/C} | unions with k → ∞ classes; approaches NO_C itself | open, as hard as the problem |

**q = 27.**
- K_Singer is empty (N = 757 is prime). The Singer half of S1 is vacuous: there is nothing to prove and nothing fails.
- The failure of the chain at q = 27 sits in S2. S2-AI is false at 3^r under the tame reading (S2-conjecture review),
  and c(PG(2, 3^r)) = 4 is reached by sets with no Singer structure.
- At q = 3^r with r even, every Singer-side input above is *false* for some window subgroup:
  - J and J^{(0)} fail at the Baer subgroup;
  - (A_2) fails at the Kestenband subgroup.
- So any proof must use the hypotheses of Lemma P, i.e. primality.
- This is consistent with the rule that a NO argument must fail at 3^r. It does fail there, at S2 for r odd and at
  the Singer inputs for r even.

## 8. Should the Singer track be closed? Yes (as a route to proof)

1. Every input that would complete the Singer link in the window is a power-saving phase statement for a thin family
   of Gauss sums of F_{p³} (§4).
   - The tools named in the brief (Gauss/Jacobi sums, Deligne/Katz, monodromy of the curves cut by lines) are each
     blocked by an explicit power or by unavailability.
   - There are no curves with bounded monodromy: the only curves are Kummer/Fermat curves of genus ≍ q², or
     0-dimensional schemes (Lemma Z).
   - Proving any of these inputs would be a new theorem in analytic number theory, not a lemma.
2. Even granting them, the Singer link covers only d ≫ q^{1−1/C} (heuristically). The chain still needs S2-AI, which
   is equivalent to NO_C (wave-59 synthesis).
3. The data hold no surprises (§6): no anomalous pair at primes, and square-root scaling. So there is no
   counterexample route either.
4. Worth keeping for a restricted-class write-up: Theorem B, Corollary T0, Theorem SM, Lemma 3.1/Proposition 3.2, and
   the obstruction §4.4. The write-up must cite AGY and state the comparison of §0.

**ROUTE TO PROOF: no.** Conjecture J is not proved here. Neither is any weaker sufficient statement, including the
single-orbit statement (A_C). Each is a thin-family Gauss-sum phase problem beyond Weil (needed saving q^{j/2−1};
family size Q^{1/3}; Galois orbit of height (1/4) log p). Data at 226 window pairs up to p ≈ 10⁵ agree with J at the
square-root scale (max deviation ∝ p^{0.50}). The Singer link would in any case leave S2 open.

## 9. Labels summary

- **Solid:**
  - Prop. 2.1 (the range d ≥ q^{1+ε} is the size regime);
  - Lemma 3.1 (known in substance: Theorem A(1), W1-A16(B), T0);
  - Prop. 3.2(1) (known in substance, row 37);
  - the dimension-count statement §4.2;
  - the height identity h(g/√p) = (1/4) log p (§4.4; not found in the repo / literature read);
  - Prop. 5.1 for all i (i = 3 is W29; general i not found in the repo);
  - the Kestenband counterexample to (A_2) at square q (q = 9, 81 computed; classical arcs).
- **Computed:** the LP table for j₁(C, λ) (floating-point LP, not a certificate); the stress test; the controls.
- **Sketch:** §4.3 (complexity of K_d ≳ d; FFK statement as quoted by W29).
- **Heuristic:** the range of (A_C) (d ≫ q^{1−1/C}); the reading of the stress data as support for J.
- **Refuted / closed:**
  - "A moment theorem for d ≥ q^{1+ε} helps the chain" (Prop. 2.1).
  - "Deligne/Katz with curves cut by lines reaches d ≍ q" (§4.2–4.3).
  - "The large-arc inverse theorem holds for all prime powers" (Kestenband, §4.5).

## AGY check (for novelty_log.md)

- **Source:** AGY = arXiv:2510.15332 v2, Des. Codes Cryptogr. 94 (2026) 217. Statements as recorded in
  novelty_log.md / PRIOR_ART.md (Thms 1.2, 1.3, 1.4, 3.1); not re-fetched here.
- **Already treated by AGY, not re-proved here:** blocking sets contained in unions of boundedly many curves of bounded
  degree (Thm 3.1/1.3), fewer than c₀ log q conics (Thm 1.2), and the c_d log q construction (Thm 1.4).
- **This memo's objects:** unions of orbits of Singer subgroups with d ≍ q (window), d ≥ q^{1+ε} (Prop. 2.1), or
  d ≫ q^{1−1/C} (A_C). By wave-59 Theorem B, an orbit lies on no curve of degree < √d → ∞. So none of these sets is
  in AGY's class, even as a subset, and for d ≥ (log q)^{2+ε} not in Thm 1.4-type families either.
- **Beyond AGY:** the statements are asymptotic with order and index both unbounded:
  - Lemma 3.1 / Prop. 3.2 (reduction of the Singer link to one orbit);
  - §4 (obstruction);
  - Prop. 5.1 (all-order mean square);
  - the stress data.
  AGY contain no Gauss-sum, Singer, moment or arc-of-orbit statement.
- **Novelty wording:** h(g/√p) = (1/4) log p and Prop. 5.1 for i ≥ 4: not found in the repo / literature read. Lemma 3.1
  and Prop. 3.2(1): known in substance in the repo. No new statement about c(PG(2,q)).

## TRIED_LOG entry draft

### W60-singer-J — Conjecture J / Singer moments in the window: not provable with current tools; the Singer link needs only a one-orbit statement (A_C); stress test to p ≈ 10⁵; track closed
- **Wave / dir:** wave 60, `2026-12-13_wave60_singer_moments/` (memo.md; scripts/; out/)
- **Direction:** NO, Strategy 1 (class K_Singer), input for chain CH
- **Method & exact parameters:**
  - AGY (Thms 1.2, 1.3, 1.4, 3.1) checked first via novelty_log/PRIOR_ART.
  - Scope reduction (d ≥ q^{1+ε} ⊂ size regime).
  - Single-orbit reduction (Lemma 3.1).
  - LP for diagonal moment certificates on {0..C} (C = 3..10, λ grid 0.5–6, slack 0 and 2%).
  - Obstruction analysis: Deligne dimension count; Katz/FFK complexity of [d]_*; Galois-orbit height via the
    splitting of p in Q(ζ_m)^{⟨p⟩}; arc inverse theorem.
  - Parseval for all orders (exact checks at 5 (p,m), i = 3..5).
  - Stress test: 226 window pairs, 84 primes 2207..99721 (every 40th prime), λ ∈ [0.5, 6]. J_3 over all or ≥ 10⁶
    sampled patterns; J_4 over ~10⁶ patterns; Z_3..Z_6; L*.
  - Controls: primes 7..373; q = 9, 27, 81, 243.
  - About 17 min, one core.
- **Outcome:**
  - Not proved: J, J^{(0)}, (A_C).
  - SOLID: d ≥ q^{1+ε} adds nothing (T0).
  - SOLID (known in substance): the Singer link needs only (A_C) "no H-orbit is a C-arc" (L* ≥ C+1 excludes all
    invariant sets and gives robust transfer).
  - SOLID: diagonal moments up to order C cannot certify (A_C) when λ ≤ 1 (truncated Poisson).
  - COMPUTED: j₁(C, λ) table.
  - SOLID: h(g_1/√p) = (1/4) log p, so Bilu-type tools fail.
  - SOLID: Σ_h C_i(h)² exact for all i.
  - COMPUTED: J_3 max|dev|/main ∝ p^{−0.503}, Gaussian-normalised max 1.0–1.55 with no drift; J_4 exponent −0.488;
    L* ≥ 5 at every sampled pair, median 6 at λ < 1.
  - COMPUTED controls: q = 9, 81 Kestenband L* = 2 ((A_2) false at square q); Baer Z_5/main = 262 at q = 81 (J
    false); q = 27, 243 have no window subgroup.
- **Why it stopped:**
  - Every sufficient input is a thin-family (m ≍ Q^{1/3}) Gauss/Jacobi phase statement over F_{p³} needing a saving
    q^{j/2−1}.
  - Weil/Deligne stop at m ≤ q^{1/2} or Q^{1/4}; Katz/FFK is unknown for 2-dimensional tori and has complexity ≍ d;
    Bilu needs height → 0; Stepanov is one-sided.
  - The chain still needs S2 (≡ NO_C).
  - At q = 27 the Singer link is vacuous (N prime); the failure there is in S2.
  - ROUTE TO PROOF: no. Track closed as a proof route.
- **Untried variants:**
  - An inverse theorem for (k;C)-arcs of size ≥ λ0·p at primes (Kestenband shows it needs non-square order); with
    Theorem B it would give (A_C).
  - Exact rational certificates for the j₁ table.
  - Stickelberger plus Galois structure of the single orbit {σ_a g} for a one-sided bound on Z_3.
