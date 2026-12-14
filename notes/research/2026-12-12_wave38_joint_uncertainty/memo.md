# Wave 38: joint (multi-pencil) uncertainty at prime order (W38-joint-uncertainty)

Status: research memo, reviewed (review.md); NO-GO as a route: a refinement of Barrier LF (W35-linearforms) and W30-lit-typeset Lemma U, not a separate barrier; Theorem Z repeats W35-linearforms Prop 3.3, (Z3) and the "1 + C" bound were wrong and are corrected, Prop. N is solid but falls back on the existing mod-p lens. Review edits 1–8 applied.

Lens: the untried variant of Lemma U (W30-lit-typeset §3.1), i.e. a joint
statement over all pencils that uses the fact that all pencil projections g_d come from one 0/1 set (Fourier slice
theorem), with Tao/Chebotarev (prime order only), Biró–Meshulam–Tao refinements, Chebotarev minors on unions of
lines, and the moment identities.

Labels: **solid** (proved here, or a direct consequence of a statement whose text was read), **standard**
(well-known fact, proof sketched), **heuristic**, **data** (finite computation), **refuted**.
Sources: Tao, math/0308286 [abs + statement known]; Garcia–Karaali–Katz, arXiv:1807.07648 [abs] (uncertainty for
functions with symmetry, generalising Biró–Meshulam–Tao); W30-lit-typeset, W31-directions, W31-bbm-arcs,
W31-modcount, W30-sumproduct, W35-linearforms, W35-pfr-km (repo).

Compute: about 2.5 CPU-minutes in total, one core, nice 19. Scripts in `scripts/`, outputs in `out/`
(run every script from the repository root).

---

## 0. Summary

1. **Theorem Z (cone theorem; solid, repeat: it is W35-linearforms Prop 3.3, = W31-bbm-arcs Lemma R / L1).** For every integer-valued f on F_p² (p prime) and ξ ≠ 0:
   f̂(ξ) = 0 ⟺ the projection of f along ξ^⊥ is constant ⟺ f̂ vanishes on the whole punctured radial line F_p^*ξ.
   So the zero set of f̂ is a union of punctured radial lines, one for each *balanced direction*.
   Every support-type uncertainty statement (Tao, Biró, Meshulam, Garcia–Karaali–Katz) applied to any
   integer function built from S therefore reduces to counting balanced directions or balanced pencils.
2. **Corollary U (Lemma U collapses; solid).** For a non-constant integer h on Z/p:
   |supp h| + |supp ĥ| − (p+1) = |supp h| − 2 + [Σh ≠ 0].
   With h = g_d − mode this is p − m_d − 2 + [mean ≠ mode]. So at primes Lemma U says exactly "g_d is not constant".
   The formula was checked on 3 048 chart-directions (out/joint.txt). The W30 margins (minimum 0 at p = 7) are this formula.
3. **Lemma M (modulated line sums; solid).** For every q = p^r, c ≠ 0 and U ⊂ F_q: Σ_{u∈U} ψ(Tr(cu)) = 0 forces p | |U|.
   So every restriction of f̂ to a frequency line not through 0 is the transform of a function with no zeros on
   nonempty lines whenever C < p, for every q (prime or not). This is the "invisible for C < p" phenomenon in
   Fourier form.
4. **Proposition N (Galois/p-adic content; solid).** On a punctured radial line the values f̂(s n_d), s ∈ F_p^*,
   are the Galois conjugates of one algebraic integer α_d = Σ_t g_d(t) ζ^t ∈ Z[ζ_p]. This element is the projection g_d
   modulo constants, with no loss and no gain. Its norm N_d = Π_{s≠0} f̂(s n_d) is a positive integer
   (g_d non-constant), N_d ≡ |A|^{p−1} (mod p), and v_p(N_d) = j*(g_d), the least j ≤ p−2 with Σ_t g_d(t) t^j ≢ 0
   (mod p). That is a mod-p (Rédei-type) moment of the projection.
   Checked exactly on 276 directions, p = 7..19 (out/norms.txt). The integrality floor log N_d ≥ 0 sits far below
   the actual values log N_d ≈ ((p−1)/2) log p (mean ratio 0.87–1.10 in units of ((p−1)/2) log p). It is non-binding.
5. **Proposition R (no robust Tao; standard, data).** Tao's inequality has no ℓ²-stable form. The periodised
   Gaussian on Z/p has ε-supports 186 + 186 ≪ 10 008 at p = 10 007 (ε = 10⁻³), and 588 + 588 at p = 100 003.
   Magnitude information therefore cannot inherit the prime-specific rigidity.
6. **Proposition S (joint Parseval = second moment; solid, field-agnostic).**
   - Σ_d Var_d = μ(p − μ) with μ = |A|/p, and Var_d ≤ (μ−1)(C−μ) for every direction not in S_∞.
   - The joint statement over all pencils is exactly the second-moment bound C ≥ μ + μ/(μ−1) ≥ 4.
   - It also implies that every k directions carry at most a k(μ−1)(C−μ)/(μ(p−μ)) = O(kC/p) share of the nonzero
     spectral energy. So the hoped-for structural conclusion ("f̂ dense on few lines ⇒ S near few lines") has a hypothesis
     that (1..C)-sets never satisfy.
7. **Data.** At every prime tested (witnesses p = 7..101, all flags for p ≤ 31) there are no zeros of f̂ at all:
   0 balanced flags, 0 isolated zeros, 0 vanishing modulated sums. Random sets are the same.
   - **Sanity check at q = 9 (passes).** Isolated zeros appear: Baer 312 (52 flags), Hermitian 1 512 (252 flags), local-search cap-4
     sets 288 / 372, and random 22-sets 104–160. So the argument breaks at q = 9, as it must, but random sets break it too.
   - **At q = 27:** the two-graph obstruction has **no** zeros at all, while random and cap-6 local-search 80-sets
     have about 1 000 partial flags. The zero lens fails to see the q = 27 obstruction.
   - **Galois statistics.** The Jensen gap of |f̂|² along radial lines is ≈ γ = 0.577 for witnesses and random sets in random charts.
     The constructed witnesses at p ≥ 31 deviate (gap 1.21–1.30, ε-support 0.45–0.49 vs 0.61) **only** in charts whose
     line at infinity is a side of the invariant coordinate triangle (the standard chart, and in review one random chart
     at p = 41 with line at infinity y = 0), which their symmetry group fixes (out/charts_check.txt).
8. **Theorem G (Galois reduction).** The three listed pieces below are solid; that they exhaust the prime-specific
   Fourier content of S in a chart at prime p is heuristic (corrected in review, matching §8):
   - the balanced directions (direction theory: W31-directions, W31-bbm-arcs Lemma R and Thm P);
   - the mod-p moments of the projections (the mod-p / Rédei lens: W31-modcount);
   - the Galois-invariant power sums Σ_s ĝ_d(s)^k = p·r_k(g_d) − |A|^k (k-term zero-sum counts of projections: the
     additive lens of W30-sumproduct / W35).

   The joint coupling between pencils is the 0/1 (Radon) consistency of S. It has the same form over every F_q.
   Primality makes Galois orbits larger, so it *removes* invariants: it forbids exact cancellations and never
   creates them. A tool of this kind can only exclude structured sets. It cannot turn bounded loads into structure.

ROUTE TO PROOF: no (a refinement of W35-linearforms Barrier LF and W30-lit-typeset Lemma U, not an independent
finding) — at prime order every uncertainty-type (support) statement on Fourier data of integer
functions derived from S collapses to cyclotomic non-vanishing (Theorem Z, Lemma M). The (1..C)-sets in the window
centre have no balanced directions, so those statements are slack. Their only robust or quantitative residues are
integrality of Galois norms (non-binding by a factor ≈ p^{(p−1)/2}), mod-p moments (an existing barrier) and Parseval
(the known second-moment bound C ≥ 4). The joint version adds nothing that is prime-specific.

---

## 1. Setting

S ⊂ PG(2,p) is a (1..C)-set: 1 ≤ x_L = |S ∩ L| ≤ C for every line L. A chart is a choice of line ℓ_∞. Write
A = S \ ℓ_∞ ⊂ F_p², S_∞ = S ∩ ℓ_∞, f = 1_A, μ = |A|/p. For a direction d ∈ ℓ_∞ with normal vector n_d, the
projection is g_d(t) = |A ∩ {n_d·x = t}| = x_L − [d ∈ S], so g_d: F_p → [1, C] if d ∉ S_∞, and → [0, C−1] if d ∈ S_∞.
f̂(ξ) = Σ_x f(x) ω^{−ξ·x}, ω = e^{2πi/p}.

**Fourier slice (standard).** f̂(s n_d) = ĝ_d(s). The p+1 punctured radial lines F_p^* n_d partition F_p² \ {0}. So the
2D spectrum is exactly the family of 1D spectra of the p+1 projections, glued at 0 (ĝ_d(0) = |A| for all d).

The lens asks for a statement about all g_d at once, using Tao's theorem: |supp h| + |supp ĥ| ≥ p+1 for h ≠ 0 on Z/p,
equivalently Chebotarev's theorem that all minors of the DFT matrix of prime order are nonzero.

## 2. The cone theorem and the collapse of every support statement

**Theorem Z (solid, repeat of W35-linearforms Prop 3.3 / W31-bbm-arcs Lemma R, L1).** Let p be prime and F: F_p² → Q (any rational-valued function), ξ ≠ 0, G(t) = Σ_{ξ·x=t} F(x).
Then F̂(ξ) = 0 ⟺ G is constant ⟺ F̂(sξ) = 0 for all s ∈ F_p^*.

*Proof.* F̂(sξ) = Σ_t G(t) ω^{−st}. The numbers 1, ω, …, ω^{p−2} are a Q-basis of Q(ω) and ω^{p−1} = −Σ_{i<p−1} ω^i,
so Σ_t c_t ω^t = 0 with c_t ∈ Q iff all c_t are equal. Replace t by −st (a permutation of F_p). ∎

*Consequences.*
- (Z1) supp F̂ = (F_p² \ {0}) \ ∪_{d balanced} F_p^* n_d, plus 0 when ΣF ≠ 0. Hence |supp F̂| = p² − 1 − (p−1)·b(F) +
  [ΣF ≠ 0], where b(F) is the number of balanced directions (constant projections).
- (Z2) Every support-uncertainty inequality on F_p² or on a radial line is a statement about b(F) and |supp F|. This
  covers Tao 1D and Meshulam's bound for Z_p² (|supp F̂| ≥ p+1 − |supp F|/p when p ≤ |supp F| ≤ p², and ≥ p(p+1−k) when
  |supp F| = k ≤ p). The Garcia–Karaali–Katz symmetric refinements are covered too: they are again support
  statements, and the support of F̂ is fixed by (Z1).
  The only nontrivial instance is: an integer F supported on k ≤ p points has at most p(k−1)/(p−1) balanced
  directions (Meshulam). Corrected in review: Blokhuis bounds |S| ≥ 3(p+1)/2, so |A| ≥ 3(p+1)/2 − C, and the
  instance is vacuous for integer F with |supp F| ≥ p (e.g. F = 1_A); small-support derived functions such as
  1_{A∩L} give b = 0 trivially, not vacuously.
- (Z3) (Rewritten in review; the earlier statement was wrong.) Chebotarev minors on Z_p² indexed by unions of radial
  lines are **not** all nonzero: for U = F_p^*·(1,0) and T = {(0,y) : y = 0..p−2}, ξ·x = 0 on U×T and the minor has
  rank 1. The correct statement is only that, for integer F, the support of F̂ is fixed by (Z1).

**Corollary U (solid).** For integer, non-constant h on Z/p, supp ĥ ⊇ F_p^*. Hence
|supp h| + |supp ĥ| − (p+1) = |supp h| − 2 + [Σh ≠ 0].
For W30's h = g_d − mode, the margin is p − m_d − 2 + [mean ≠ mode]. Tao's inequality is then equivalent to "g_d is
not constant". This is why W30 found it "true but non-discriminating". The prime witnesses' minimum margins
0, 1, 1, 6, 7, 9, 14, 13 (p = 7..31, out/flagzeros.txt) are the modal multiplicities rewritten.
Check: the per-chart formula equals the computed margin on 3 048/3 048 non-constant chart-directions
(out/joint.txt, column LU).

**Balanced directions and pencils (data).** A balanced flag (d, ℓ) is one where all lines through d other than ℓ carry
the same number of points of S off d. Counted over all flags:

| set | p | flags | balanced | flags with isolated zeros | Lemma U min margin |
|---|---|---|---|---|---|
| witnesses cap 4–5 | 7, 11, 13, 17, 19, 23, 29, 31 | 456 … 31 776 | 0 | 0 | 0, 1, 1, 6, 7, 9, 14, 13 |
| random, same size | same | same | 0 | 0 | 0, 2, 2, 3, 7, 7, 13, 13 |

In 4 charts each (2 for p = 59, 101): witnesses at p = 41 (cap 5), 59 and 101 (cap 7), and random sets have
Z_cone = Z_iso = 0 (out/joint.txt). The cone theorem is not tested by these numbers, since it is a proof. What they
show is that the prime-specific zero structure is *empty* for all these sets. Earlier census data agree: W31-bbm-arcs
records 0 pure directions for p = 29..41.

## 3. Modulated projections (restrictions of f̂ to non-radial frequency lines)

For a frequency line M = {ξ₀ + sη} not through 0, the 1D inverse transform along M is
G(t) = p·Σ_{x∈A, η·x=t} ω^{−ξ₀·x}, a "modulated projection". Tao on M gives |supp f̂|_M| ≥ p+1 − |supp G|.

**Lemma M (solid).** Let q = p^r, c ∈ F_q^*, U ⊂ F_q nonempty. If Σ_{u∈U} ψ(Tr(cu)) = 0, then p | |U|. For r = 1,
the sum vanishes iff U = F_p.
*Proof.* The sum is Σ_{a∈F_p} n_a ω^a with n_a = #{u ∈ U : Tr(cu) = a}. It vanishes iff all n_a are equal (proof of
Theorem Z), so |U| = p·n_0. ∎

So for C < p, G(t) ≠ 0 on every line that meets A, in every characteristic. Tao on M then only says
|supp f̂|_M| ≥ 1 + #{lines of the class that miss A}. Those lines are the tangents at d ∈ S_∞ other than ℓ_∞, so the
bound is at most 1 + τ(d), where τ(d) ≤ p+1 − (|S|−1)/(C−1) is the number of tangents at d (corrected in review from
"at most 1 + C"; data: τ = 8 at p = 31 for the octa witness with C = 5, τ = 6 at p = 23). The conclusion (slack,
since τ(d) ≪ p) survives. (Nit from review: the displayed G(t) carries a spurious factor p.)

Data (out/joint.txt, column MOD0 = number of (line, c) pairs with a vanishing modulated sum on a nonempty line):
- 0 at every prime.
- At q = 9 and 27 such pairs occur only on lines with |A ∩ L| ∈ {3, 6, 9}: Baer 240, Hermitian 768, two-graph 1 728,
  random 4 880–5 536 at q = 27.

The F_p-additive structure of the q = 9 / 27 obstructions is visible here only because their caps reach C ≥ p = 3.
This agrees with the wave-33 fact "additive structure forces a line with ≥ p points".

## 4. Galois structure on a radial line: what is genuinely prime-specific

**Proposition N (solid).** Fix d and let α_d = Σ_t g_d(t) ζ^t ∈ Z[ζ], ζ = ζ_p. Then:
- (N1) f̂(s n_d) = σ_{−s}(α_d), where σ_s(ζ) = ζ^s. The punctured radial line is one Galois orbit. Z[ζ] ≅ Z^p/Z·(1,…,1),
  so the orbit is *equivalent* to g_d modulo constants, with no extra information.
- (N2) If g_d is not constant, N_d := Π_{s≠0} f̂(s n_d) = N_{Q(ζ)/Q}(α_d) is a positive integer. It is positive
  because conjugates pair up as complex conjugates.
- (N3) N_d ≡ |A|^{p−1} (mod p).
- (N4) v_p(N_d) = j*(g_d) := min{j ∈ [0, p−2] : Σ_t g_d(t) t^j ≢ 0 mod p}, when such a j exists.

*Proof of (N3), (N4).* Put π = ζ − 1. Then (π) is the unique prime above p, (p) = (π)^{p−1}, and
α_d = Σ_j π^j B_j with B_j = Σ_t g_d(t) binom(t, j) ∈ Z.
- For j ≤ p−2, binom(t, j) = (1/j!) Σ_{i≤j} s(j,i) t^i with j! invertible mod p. So B_0..B_k ≡ 0 (mod p) iff the
  moments M_0..M_k ≡ 0. Terms with p | B_j, and the j = p−1 term, have π-valuation ≥ p−1.
- Hence v_π(α_d) = j*. Since p is totally ramified in Q(ζ_p) (f = 1), v_p(N_d) = v_π(α_d) = j*.
- Mod π, every conjugate is ≡ B_0 = |A|, so N_d ≡ |A|^{p−1} (mod π), hence mod p. ∎

Exact check (out/norms.txt; N_d is the determinant of multiplication by α_d on Z[ζ]): 276 directions at
p = 7, 11, 13, 17, 19, witnesses and random sets. Charts were chosen with p | |A| where available (j* > 0 in 140
directions). N_d > 0, (N3) and (N4) hold in 276/276.

**What this adds (heuristic verdict, with data).**
- The archimedean content of N_d is a geometric mean of |f̂|² on the line. Its lower bound 1 (integrality) is
  slack: log N_d / (((p−1)/2) log p) has mean 0.87–1.10 (p = 7..19) and minimum 0.21–0.94 (p = 11..19). The extreme value 0 occurs
  only at p = 7, where an α_d is a unit; that happens for random sets too.
- Equivalently, the Jensen gap log(mean|f̂|²) − mean log|f̂|² on each line is ≈ γ = 0.577 (the complex-Gaussian value)
  for witnesses and random sets alike in random charts (0.47–0.61; out/charts_check.txt).
- The p-adic content (N4) is the vanishing pattern of the power sums Σ_{x∈A}(n_d·x)^j mod p. That is the Rédei /
  mod-p polynomial lens, which already has a barrier (W31-modcount, W31-bbm-arcs L2).
- The Galois-invariant symmetric functions of the orbit are generated by P_k = Σ_{s≠0} ĝ_d(s)^k = p·r_k(g_d) − |A|^k,
  with r_k(g) = Σ_{t₁+…+t_k=0} Π g(t_i). These are zero-sum k-tuple counts of the projection. Summed over d they give
  the k-term zero-sum counts of A (an additive statistic of the W30-sumproduct / W35-linearforms type, where the
  search witnesses are at the random level).

**Comparison with q = p^r.** At q = p^r the Galois group of Q(ζ_p) still acts only by F_p^*. A punctured radial line
splits into (q−1)/(p−1) orbits, and zeros can occur orbit by orbit (Lemma M applied to ξ-classes). So the prime case
has the *fewest* Galois invariants. Primality acts as a no-cancellation condition, and it is the subfield/additive
obstructions that use the extra invariants (Baer: 78 cone flags and 52 flags with isolated zeros; Hermitian: 28 / 252).

## 5. Robustness: magnitudes cannot carry Tao's rigidity

**Proposition R (standard; numerical confirmation).**
- Let T_ε(f) be the least number of points carrying 1−ε of ‖f‖₂². The periodised Gaussian G(t) = Σ_k e^{−π(t+kp)²/p}
  satisfies Ĝ = √p·G by Poisson summation, so T_ε(G) = T_ε(Ĝ) = O(√(p log 1/ε)).
- Measured with ε = 10⁻³: 19+19 (p = 101), 59+59 (1 009), 186+186 (10 007), 588+588 (100 003), against p+1.
  With ε = 10⁻⁶: 28+28 … 873+873.
- So no inequality T_ε(f) + T_ε(f̂) ≥ c·p holds on Z/p. Prime order gives nothing beyond the Donoho–Stark
  |T||Ω| ≳ p behaviour of every cyclic group.
- Consequence (heuristic; the standard part is only the Gaussian computation): every statement about magnitudes (loads in [1, C] are magnitude/sup-norm constraints on the
  inverse transforms of the radial lines) is field-agnostic in strength. Prime order enters only through the exact
  algebraic facts of §§2–4.

Data (out/robust.txt, part 2; standard chart): the ε = 0.1 support fraction of the pencil spectra on F_p^* is
0.63–0.78 for the search witnesses p = 7..29, and the same as random. The constructed witnesses at p = 31, 41, 59, 101
give 0.45–0.49 in the standard chart, but 0.59–0.63 in 4 random charts, the same as random (out/charts_check.txt).
The deviation is the symmetry group (which fixes the coordinate triangle) acting on the standard chart. Cap
structure plays no part. This is consistent with the W35-linearforms correction that constructed witnesses are not
Fourier-random in fixed coordinates.

## 6. The joint statement over all pencils: what it actually is

**Proposition S (solid, field-agnostic).** By Parseval, Σ_{s≠0}|ĝ_d(s)|² = p²·Var_d, where Var_d is the variance of
g_d over t ∈ F_p, and
  Σ_d Var_d = Σ_{ξ≠0}|f̂(ξ)|²/p² = μ(p − μ).
- Bhatia–Davis gives Var_d ≤ (μ−1)(C−μ) for d ∉ S_∞ and ≤ μ(C−1−μ) for d ∈ S_∞. Therefore
  μ(p−μ) ≤ (p+1)(μ−1)(C−μ) + |S_∞|(C − 2μ).
- To leading order μ ≤ (μ−1)(C−μ), i.e. C ≥ μ + μ/(μ−1) ≥ 4. This is the repo's second-moment bound c ≥ 4, so the
  joint ℓ²-statement over all pencils is exactly the second moment.
- Any k radial lines carry at most k(μ−1)(C−μ)/(μ(p−μ)) of the nonzero spectral energy, which is O(kC/p). The
  spectrum of a (1..C)-set is therefore spread over ≳ p/C directions. The proposed structural conclusion
  "f̂ supported densely on few lines ⇒ S near a union of few lines" has a hypothesis that no (1..C)-set with
  C = o(p) satisfies. Its contrapositive is the trivial direction.

Higher joint moments (Σ_ξ|f̂|⁴ = p²E(A), etc.) decompose over radial lines into 1D energies of the projections. That is
W12-radon / W35-linearforms territory, and none of it is prime-specific.

**Attempted joint theorem (what would be needed).** Combine (Z1), (N1)–(N4) and Proposition S. The most a joint
"uncertainty" argument can say about a (1..C)-set at prime p is:
- (i) the number b of balanced directions is ≤ p − 1 − p/C per chart (W31 Thm P, char p > C);
- (ii) every N_d is a positive integer ≡ |A|^{p−1} mod p, with v_p(N_d) given by the mod-p moments;
- (iii) the second moment.

Every random set (no cap) also satisfies (i)–(ii), and the cap enters only through (iii). A contradiction would need
an inverse step that turns bounded loads plus (ii) into a balanced direction or a forced cancellation. That is the
missing step "bounded loads ⇒ intermediate-scale structure" again. This lens supplies only no-cancellation
statements, which point the wrong way.

## 7. Sanity check at q = 9, 27 (the argument must break there)

| q | set | |S| | loads | balanced flags | flags with isolated zeros (zeros) | Lemma U violations |
|---|---|---|---|---|---|---|
| 9 | Baer subplane | 13 | 1..4 | 78 | 52 (312) | 52 |
| 9 | Hermitian unital | 28 | 1..4 | 28 | 252 (1 512) | 252 |
| 9 | local search cap 4 | 20 / 22 | 1..4 | 0 | 136 (288) / 174 (372) | 4 / 6 |
| 9 | local search cap 5 | 30 | 1..5 | 0 | 19 (44) | 2 |
| 9 | random | 22 (×3) | 0..6/7 | 0 | 50–72 (104–160) | 3–4 |
| 27 | two-graph + 1 ideal point | 54 | 1..4 | 0 | **0** | 0 |
| 27 | local search cap 6 | 80 | 1..6 | 0 | 1 048 (2 230) | 0 |
| 27 | random | 80 (×3) | 0..9 | 0 | 985–1 110 (2 088–2 392) | 0 |

(out/flagzeros.txt. The q = 27 random range 985–1 110 includes the two extra controls produced by
`python3 scripts/flagzeros.py --extra` (random.Random(5)); that code path was added after review and reproduces the
two lines exactly. The W30 counts 52 and 252 for Baer and Hermitian are reproduced. In W30 the Hermitian violations
are exactly the 63·4 flags (external point, tangent): there the 3 tangent parameters can be Tr-equidistributed.)

Reading:
- Theorem Z fails at q = 9 and 27, as it must.
- The failure is generic at q = 9 and 27: random sets have isolated zeros too.
- The q = 27 obstruction (c(PG(2,27)) = 4) has no zeros at all, so the zero lens does not see it. Its structure shows
  instead in the Galois statistics: Jensen gap 1.23 vs ≈ 0.5 for random and cap-6 sets (out/joint.txt).
- So the step "prime ⇒ no zeros" is real, but zeros are neither necessary (q = 27) nor sufficient (random q = 9) for
  small caps. The lens cannot separate primes from prime powers in the way a NO proof needs.

## 8. Labels

| item | label |
|---|---|
| Theorem Z | solid, repeat (W35-linearforms Prop 3.3 = W31 Lemma R / L1) |
| Corollary U, Lemma M, Proposition N (N1–N4), Proposition S | solid |
| (Z3) as first stated | refuted (singular radial-line minors exist); rewritten |
| "Tao on modulated lines gives at most 1 + C" | refuted; it is 1 + τ(d) |
| Proposition R | standard (Poisson summation), numerically confirmed; its "Consequence" bullet is heuristic |
| Theorem G as a list of the prime-specific content | solid for the three listed pieces. "Nothing else is prime-specific" is heuristic: it holds for Galois-equivariant algebraic data, not for every conceivable argument |
| "Joint uncertainty yields a lower bound on C" | refuted as a route (its prime-specific content is absent for every set tested, random sets included, and its non-prime-specific content is the second moment) |
| "Constructed witnesses have non-random pencil spectra" | data: true in the symmetric chart only; random level in random charts |
| Lemma U violations at q = 9 detect subfield structure | refuted (random q = 9 sets violate it; W30 review already saw this) |

Novelty: Theorem Z, Lemma M and Proposition N are elementary cyclotomic facts; Theorem Z is W35-linearforms Prop 3.3
(= W31 Lemma R / L1), and the route verdict is the W35-linearforms Barrier LF sentence. F_p² uncertainty literature:
arXiv:1808.07424 ("Uncertainty in finite planes": |supp f|·|supp f̂| ≥ 3p(p−2) outside classified line-type
exceptions, for complex f), Bonami–Ghobber arXiv:1003.5060 (Z_p × Z_p equality cases), Tao math/0308286. The exact
Lemma U collapse formula, the Galois-norm / j* reading, and the q = 27 zero-free observation are not in the repo; the
literature check was one search.

## 9. Files

- `scripts/gf.py`: copy of the wave-35 GF(q) toolkit (trace, 2D transform).
- `scripts/sets.py`: plane, collineations, charts, readers (repo witnesses), Baer/Hermitian/two-graph,
  min-conflicts local search.
- `scripts/joint.py` → `out/joint.txt`: per-chart zero census, Lemma U formula, modulated sums, Jensen gap, orbit
  norms; 4 charts (2 for p ≥ 59).
- `scripts/flagzeros.py` → `out/flagzeros.txt`: all-flag census (p ≤ 31, q = 9, 27).
- `scripts/norms.py` → `out/norms.txt`: exact Galois norms, congruence, p-adic valuation = j*.
- `scripts/robust.py` → `out/robust.txt`: Proposition R; ε-supports of pencil spectra.
- `scripts/charts_check.py` → `out/charts_check.txt`: standard chart against random charts for p ≥ 23.

---

## TRIED_LOG entry draft

### W38-joint-uncertainty — Joint (multi-pencil) Tao/Chebotarev uncertainty via the Fourier slice theorem
- **Wave / dir:** wave 38, `2026-12-12_wave38_joint_uncertainty/` (memo.md, review.md; required edits 1–8 applied)
- **Direction:** NO (attempted) → method obstruction + data; a refinement of W35-linearforms (Barrier LF) and W30-lit-typeset Lemma U (its untried variant), not a separate barrier.
- **Method & exact parameters:**
  - Theorem Z (cone theorem; repeat of W35-linearforms Prop 3.3): for rational F on F_p², F̂(ξ) = 0 iff the projection
    along ξ^⊥ is constant, iff F̂ = 0 on F_p^*ξ.
  - Corollary U: the Lemma U margin equals p − m_d − 2 + [mean ≠ mode].
  - Lemma M: vanishing modulated line sums need p | |A∩L|, for every q.
  - Proposition N: a radial line is one Galois orbit of α_d ∈ Z[ζ_p]; N_d ∈ Z_{>0}, N_d ≡ |A|^{p−1} mod p,
    v_p(N_d) = first nonvanishing mod-p moment of g_d.
  - Proposition R: no ℓ²-robust Tao (Gaussian ε-supports 588+588 at p = 100 003).
  - Proposition S: joint Parseval over pencils = second moment (C ≥ 4), and spectra spread over ≳ p/C directions.
  - Data: all-flag census (balanced flags, isolated zeros, Lemma U) at p = 7..31 for witnesses and random sets,
    q = 9 (Baer, Hermitian, local search cap 4/5, random), q = 27 (two-graph, local search cap 6, random). Per-chart
    census plus modulated sums, Jensen gap and orbit norms in 4 charts for witnesses p = 7..41, and in 2 charts at
    p = 59, 101. Exact norms (determinants on Z[ζ]) at p = 7..19 (276 directions). Standard vs random charts for p ≥ 23.
  - 1 core, nice 19, about 2.5 CPU-min.
- **Outcome:**
  - At primes every support-uncertainty statement on integer data derived from S collapses to "no balanced
    direction / pencil". Witnesses and random sets both have 0 balanced flags and 0 zeros at all p tested, and
    0 vanishing modulated sums.
  - Norm integrality is slack by a factor of about p^{(p−1)/2}. Its p-adic part is the mod-p moment lens.
  - The Jensen gap is ≈ γ for all prime sets in random charts. The constructed witnesses (p ≥ 31) deviate only in the
    standard chart that their symmetry group fixes.
  - At q = 9, isolated zeros occur for every set (Baer 52 flags, Hermitian 252, cap-4 local search 136/174, random
    50–72).
  - At q = 27 the two-graph obstruction has 0 zeros, while random and cap-6 sets have about 1 000 flags with zeros.
  - Primality only removes Galois invariants (no-cancellation). It cannot produce structure (heuristic as a verdict).
  - Corrections from review: (Z3) was wrong (singular radial-line minors exist); the modulated-line bound is
    1 + τ(d) (τ = 8 at p = 31), not 1 + C; Prop. N (v_p(N_d) = first nonzero mod-p moment) is solid but falls back on
    the mod-p lens.
- **Why it stopped:** wrong-sided, the same barrier as W31-directions / W31-bbm-arcs / W31-modcount. The joint ℓ²
  content is the second moment. A contradiction needs the missing inverse step "bounded loads ⇒ cancellation or
  structure".
- **Untried variants:**
  - Joint statements across *different charts*: projective changes of chart do not act linearly on f̂, so the Galois
    structure of different charts is not linked by anything used here.
  - Class-group or unit structure of Z[ζ_p] applied to the p+1 elements α_d (e.g. whether many α_d can be units, as
    seen at p = 7). Heuristically it is slack, since log N_d ≈ ((p−1)/2) log p.
  - Garcia–Karaali–Katz symmetric uncertainty for witnesses invariant under a group fixing the chart (only support
    statements, so moot by Theorem Z for integer data).
