# W60-S1-singer-moments: moment theorem for Singer-invariant sets (second round)

Status: research memo, reviewed (review_deepen2.md; required edits 1–4 applied); Theorem SM unconditional only in the size regime; in the window the moment theorem is sandwiched J^full ⇒ MT ⇒ J^dist (Conjecture J, no tool). Not a route to proof. Recorded as wave-59 second-round entry W59b-S1-singer-moments. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

Date: 13 December 2026. Directory: `notes/research/2026-12-13_wave59_s1_singer_invariant/` (this file follows
`memo.md` and `review.md` of the same directory). TRIED_LOG id: **W60-S1-singer-moments**.
Compute: about 6 min on one core at nice 19. Scripts: `scripts/deepen2_*.py` (run from `scripts/`). Outputs:
`data/deepen2_*.txt`.
Labels: **solid** (complete proof here; checked numerically where possible), **computed** (exact counts, no
certificate), **heuristic**, **refuted**, **reformulation** (proved equivalent to, or sandwiched between forms of, a known open statement).

Brief: prove an unconditional moment theorem |M_j − μ^j| small for sets invariant under a Singer subgroup H of order
d and index m, in some range with d, m → ∞, without Conjecture J; say exactly where J is still needed.

**Short answer.**
- Theorem SM (solid, any prime power q) is unconditional, explicit and holds for all j. It gives Poisson moments up
  to order j whenever m ≤ q^{j/(2j−2)−ε}, with d and m both unbounded (e.g. m = q^{1/2}).
- That whole range lies inside the size regime d > CN/(q+1): every invariant set there has μ ≥ q^{(j−2)/(2j−2)}. So the
  j0(C) certificate excludes nothing the size bound does not already exclude. W29 noted this for j = 3.
- In the only non-trivial window, λ = (q+1)/m ∈ [λ0, C], the moment theorem is **sandwiched** between two forms of W28's
  Conjecture J: J^full_{≤j} ⇒ MT_j ⇒ J^dist_{≤j} (Proposition E, corrected after review_deepen2.md). No unconditional statement is possible there without new arithmetic input.
- The torus method does not transfer. The Singer torus has no 1-dimensional F_q-subtori, so the line sums are
  single Gauss-sum products with no inner sum to cancel (Lemma Z). There is no analogue of Lemma N to prove.
- Data for p ≤ 68491 (118 window pairs (p, m)) agree with J at the square-root scale (heuristic).
- At prime powers 3^r with r even, the Baer and Kestenband window subgroups are flagged by the mechanisms of
  Lemma P and J fails there; at r = 10 some window subgroups are unflagged (review_deepen2.md).

## 0. Asgarli–Ghioca–Yip re-checked first

Source: arXiv:2510.15332, abstract page and v2 HTML, fetched again on 13 December 2026. The page lists v1
(17 Oct 2025) and v2 (last revised 30 Sep 2026), with no v3. Published as Des. Codes Cryptogr. 94 (2026) 217
("AGY"). Statements, read verbatim in v2:

- **Thm 1.2.** For q an odd prime power, there is an absolute c₀ > 0 such that no blocking set of PG(2,q) is a union
  of fewer than c₀ log q geometrically irreducible conics.
- **Thm 1.3.** Fix d ≥ 3. Let ℓ(q) be the least number of plane curves with degrees in {2..d} whose union is
  blocking. Then ℓ(q) → ∞ for prime powers q of characteristic p > d.
- **Thm 3.1.** Let C have total degree d̃, with every geometrically irreducible component of degree ≥ 2 and
  reflexive. Then C(F_q) is not blocking for q large in terms of d̃. The statement has no parity hypothesis; "q odd"
  is the standing assumption of AGY §3.
- **Text search of v2:**
  - 0 hits each for Singer, torus, cyclic, subgroup, invariant, Gauss sum, Jacobi, Fermat, moment, collineation,
    subfield, Baer, character sum.
  - "orbit" (4 hits) means Frobenius orbits.
  - "Weil" (9 hits here, 8 in the reviewer's extraction: a counting artefact) means Hasse–Weil and Lang–Weil for curves and varieties of bounded degree.

**Already treated by AGY, not re-proved here.** Unions of boundedly many reflexive curves of bounded degree
(Thm 3.1/1.3), and fewer than c₀ log q conics (Thm 1.2).

**How the class here goes beyond AGY.**
- The class is K_Singer = {S : S is H-invariant, H ≤ Singer group, d → ∞ and m → ∞}.
- By W59-S1-singer Theorem B, as sharpened in `review.md` (d ≤ e²): an orbit of size d lies on no curve of degree
  < √d. Hence an H-invariant set inside ⋃_{i≤ℓ} C_i with deg C_i ≤ δ needs ℓδ ≥ √d → ∞.
- So no member of K_Singer lies in AGY's class, even as a subset. Members with d ≥ (log q)^{2+ε} are not covered by
  AGY Thm 1.4-type families either.
- All statements below concern the full line-load distribution (moments over all N lines), asymptotically in q.
  AGY contain no statement of this kind.
- Theorem SM uses only Gauss sums over F_{q³}. AGY use Hasse–Weil / Lang–Weil on curves of bounded degree, which do
  not apply to Singer orbits (Lemma Z).

## 1. Set-up and exact formula (solid)

- q is any prime power, Q = q³, N = q² + q + 1, and G = F_Q^*/F_q^* ≅ Z_N is the Singer group.
- G acts regularly on points and on lines. The lines are the translates α·ℓ₁ of ℓ₁ = {x : Tr_{Q/q}(x) = 0}.
- For m | N, H is the subgroup of index m (order d = N/m). The coset class κ: G → Z_m is read off from x^{(Q−1)/m},
  and the H-cosets are the fibres of the d-th power map on G.
- Let T ⊂ Z_m with |T| = k, and S = κ^{−1}(T). Put ρ = k/m and μ = ρ(q+1), the mean load.
- L(c) = |ℓ₁ ∩ κ^{−1}(c)| is the line profile, and Λ(c) = Σ_{t∈T} L(t − c) is the load of every line of class c.
- M_j := N^{−1} Σ_lines (|ℓ ∩ S|)_j = m^{−1} Σ_c (Λ(c))_j (falling factorials, all lines, no exceptional lines).
- Characters: e_u(c) = e^{2πiuc/m}, a_u = m^{−1} Σ_{t∈T} e_u(−t) (so a_0 = ρ and Σ|a_u|² = ρ), and
  g_u = Σ_c L(c) e_u(c).
- g_u is G(ψ)/q for the character ψ of F_Q^* of order dividing m attached to u. Hence g_0 = q + 1, |g_u|² = q for
  u ≠ 0, and g_{−u} = ḡ_u. Proof: Σ_c L(c)L(c+h) = d + q[h = 0], the difference-set property (W25 S1, W29 D2).

**Proposition 1 (exact moments).** For every j ≥ 1,

  M_j = Σ_{r=0}^{j} C(j,r) ρ^{j−r} (q+1−r)_{j−r} W_r,
  W_r := Σ_{u ∈ (Z_m∖0)^r, Σu = 0} Π_i a_{u_i} · V_r(u),
  V_r(u) := Σ_{π partition of [r]} μ(0̂, π) Π_{B∈π} g_{u_B},  u_B := Σ_{i∈B} u_i,

where μ(0̂, π) = Π_B (−1)^{|B|−1}(|B|−1)! is the Möbius function of the partition lattice. In particular:
- W₀ = 1 and W₁ = 0;
- V₂(u, −u) = q − (q+1) = −1, so W₂ = −(ρ − ρ²);
- V₃(u) = g_{u₁}g_{u₂}g_{u₃} − q + 2, so W₃ = κ₃ − (q−2)ρ(1−ρ)(1−2ρ), with κ₃ := E_c[(Λ − μ)³] the centred third
  moment.

*Proof.*
- Expand (Λ(c))_j = Σ_{distinct x₁..x_j ∈ ℓ₁} Π 1_T(κ(x_i) + c) in characters, and average over c. This forces
  Σu = 0.
- The sum over distinct tuples is Σ_π μ(0̂,π) · (sum over tuples that are constant on the blocks of π), and the
  latter is Π_B g_{u_B}.
- Coordinates with u_i = 0 contribute a_0 = ρ each. They also contribute (q+1−r)_{j−r} placements of the remaining
  points, which gives the r-decomposition.
- V₂ and V₃ are the partition sums written out. For V₃: the three pairs give g_{−u_i}g_{u_i} = q each, and the full
  block gives g_0 = q + 1 with coefficient 2.
- Σ_{u≠0, Σ=0} a_{u₁}a_{u₂}a_{u₃} = E[(1_T − ρ)³] = ρ(1−ρ)(1−2ρ). ∎

*Check* (`scripts/deepen2_check_formula.py`, `data/deepen2_check_formula.txt`). The formula was compared with
direct counts at (q, m) = (7,3), (11,7), (11,19), (9,7), (9,13), (23,7), (13,61), for k = 1..3 and j = 2..4.
The maximum difference is 7·10⁻¹².

Consequence (exact): M₂ = ρ²q(q+1) − ρ + ρ² for every H-invariant set. This was checked on 1824 sets
(`data/deepen2_weil.txt`), with maximum error 1.2·10⁻¹⁰. It is the second-moment barrier, as before.

## 2. Theorem SM (unconditional, explicit, all j): solid

**Theorem SM.** Let q be any prime power, m | N, and S an H-invariant set with mean load μ = k(q+1)/m. For every
j ≥ 2:

  |M_j(S) − μ^j| ≤ C(j,2)(μ^j + μ^{j−1})/(q+1) + Σ_{r=3}^{j} (j)_r μ^{j−r/2} m^{r/2−1}.

*Proof.* Use Proposition 1.
- The r = 0 term is ρ^j(q+1)_j = μ^j Π_{i<j}(1 − i/(q+1)). It is within μ^j C(j,2)/(q+1) of μ^j.
- The r = 2 term is C(j,2)ρ^{j−2}(q−1)_{j−2}(−(ρ−ρ²)). Its modulus is ≤ C(j,2)μ^{j−1}/(q+1).
- For r ≥ 3 and u ∈ (Z_m∖0)^r, a block B contributes |g_{u_B}| ≤ (q+1)^{|B|/2}. A singleton gives √q, and a block
  with |B| ≥ 2 gives at most q + 1. Since Σ_π |μ(0̂,π)| = r!, this yields |V_r(u)| ≤ r!(q+1)^{r/2}.
- Next, A_r := Σ_{u∈(Z_m∖0)^r, Σ=0} Π|a_{u_i}| ≤ ‖a*‖₁^{r−2}‖a*‖₂². Fix u₁..u_{r−2} and apply Cauchy–Schwarz to the
  sum over u_{r−1}. Here a* is a with a_0 removed.
- ‖a*‖₂² ≤ ρ and ‖a*‖₁ ≤ √(mρ) = √k.
- Hence |C(j,r)ρ^{j−r}(q+1−r)_{j−r}W_r| ≤ (j)_r μ^{j−r}(q+1)^{r/2}k^{r/2}/m = (j)_r μ^{j−r/2}m^{r/2−1}. ∎

*Check* (`scripts/deepen2_weil.py`, `data/deepen2_weil.txt`).
- Sample: 1824 invariant sets; every prime p ∈ [50, 1500]; every m | N with 3 ≤ m ≤ p^{0.8}; random T with
  k ∈ {1, 2, 3, ⌊m/3⌋, ⌊m/2⌋}; j = 3, 4, 5.
- Maximum of |M_j − μ^j| / bound: 0.917, 0.841, 0.770. The maximum is reached at T = Z₃ (S is the whole plane, where
  the first term is nearly exact).
- So the bound is valid and its first term is sharp.

**Corollary SM1 (range).** Since μ ≥ (q+1)/m,

  |M_j/μ^j − 1| ≤ j²/(q+1) + Σ_{r=3}^{j} (j)_r m^{r−1}(q+1)^{−r/2},

and the right side is → 0 whenever m ≤ q^{j/(2j−2)−ε}. The exponent r/(2r−2) decreases in r, so r = j is binding.
- j = 3: m ≤ q^{3/4−ε}, d ≥ q^{5/4+ε}.
- j = 4 (= j0(C) for C ≤ 7): m ≤ q^{2/3−ε}, d ≥ q^{4/3+ε}.
- j = 6: m ≤ q^{3/5−ε}.

d and m are both unbounded in this range, e.g. m ≍ q^{1/2}, d ≍ q^{3/2}. Nothing depends on primality.

**Corollary SM2 (what it excludes; honest).** In the range of SM1, every non-empty H-invariant set has
μ ≥ (q+1)/m ≥ q^{(j−2)/(2j−2)} → ∞. So it is not a (1..C)-set as soon as μ > C. This is the size bound (W59-S1-singer
Theorem A, A16(C)). The j0(C) certificate, fed with SM1, excludes **nothing more**. W29 §3.1 made the same
observation for j = 3. SM extends it to every j with explicit constants. What SM adds is structure (Poisson moments
of every order, for every invariant set), not exclusion.

**Corollary T0 (robust transfer in the size regime; solid, elementary, field-free).** Let H be any group of
collineations of a projective plane of order n whose point orbits all have size > C(n²+n+1)/(n+1), e.g. a Singer
subgroup with d > CN/(q+1). Then every (1..C)-set S has η_H(S) ≥ 1/(C(C+1)). Also |S Δ A| ≥ min(q+1,
d − CN/(q+1)) for every H-invariant A.
*Proof.*
- The rounded set A of S2-conjecture Lemma R is H-invariant and has all loads ≤ C.
- A non-empty H-invariant set has > CN/(q+1) points, so its total incidence exceeds CN, and some line carries more
  than C of its points. Hence A = ∅.
- Then all N lines miss A, and Lemma R(c) gives N ≤ C(C+1)ηN.
- For the Hamming bound: |S Δ ∅| = |S| ≥ q + 1, and for A ≠ ∅, |S Δ A| ≥ |A| − |S| ≥ d − CN/(q+1). ∎

So the "S1-robust" input that chain CH needs for Singer subgroups is free for d > CN/(q+1). It is missing exactly in
the window below.

## 3. Lemma Z: why the torus Lemma N has no Singer analogue (solid, structural)

Torus case (deepen.md §3):
- H_{s,t}^{(e)} lies in the 1-dimensional F_p-subtorus a ↦ (a^s, a^t).
- Lines modulo H form a 1-parameter family γ.
- The moment kernel T(c⃗, m⃗) = Σ_γ Σ_a χ(Π a_l^{m_l}) is a character sum over the F_p-points of a curve X_{c⃗}.
- Weil gives |T| ≤ (j+4)t^j√p against a main term p. Lemma N identifies the characters for which this inner sum does
  not cancel.

Singer case:
- The torus T_ns = R_{F_Q/F_q}G_m/G_m has no proper F_q-subtori. Its character lattice is Z[ζ₃] with Frobenius acting
  as ζ₃, which is Q-irreducible (W29 D4).
- Every subgroup H of T_ns(F_q) has finite index in the full group of F_q-points, and G is regular on lines. So the
  line classes form the finite set Z_m, with no continuous parameter.
- The analogue of T(c⃗, m⃗) is V_r(u), a single algebraic number: a signed sum of products of Gauss sums over F_Q. The
  corresponding "variety" is 0-dimensional, so there is no inner sum to cancel.

**Lemma Z.**
- The degenerate configurations, in the sense of Lemma N, are exactly the partition terms whose blocks have zero
  u-sum. They are evaluated exactly by g_0 = q + 1 and |g_u|² = q (V₂ = −1, V₃ = Πg − q + 2).
- Every remaining term is a primitive Gauss product Π_B g_{u_B} of modulus exactly q^{(#blocks)/2}, with no
  cancellation available inside it.
- The only cancellation left is across the m^{r−1} frequency vectors u, weighted by Π a_{u_i}. That is a weighted
  equidistribution statement for Jacobi sums of order m over F_{q³}.

So the "Lemma N step" is trivial here, and all the difficulty moves into the outer sum. The Frobenius relation
g_{qu} = g_u gives further coincidences, e.g. the triples (u, qu, q²u) with product g_u³. There are only O(m) of
them, against m^{r−1} terms, so they do not matter for moments.

## 4. The window: the moment theorem is sandwiched between two forms of Conjecture J (reformulation, solid)

The only range where a moment theorem could exclude anything is μ ≤ C with H in K_Singer. Since μ = kλ with
λ = (q+1)/m, this means:
- (W1) λ ∈ [λ0, C] (d ≍ q, k bounded): W28's setting;
- (W2) λ → 0 (d = o(q), k ≈ μ/λ → ∞).

W28's Conjecture J_i: for each i ≥ 3, max over h ∈ Z_m^{i−1} of |C_i(h) − (q+1)_i/m^{i−1}| = o(q), where C_i(h)
counts ordered i-tuples of **distinct points** of ℓ₀ with prescribed class differences (repeated classes allowed):
this is J^full. J^dist is the same statement restricted to distinct-class patterns, C_i(h) = Σ_x Π_l L(x + h_l).
(Corrected after review_deepen2.md: the first version stated only J^dist and called it W28's J.)

**Proposition E (sandwich in W1; corrected).** Fix j ≥ 3 and 0 < λ0 < λ1. For primes q → ∞ and m | N with
λ ∈ [λ0, λ1]: J^full_{≤j} ⇒ MT_j ⇒ J^dist_{≤j}, where
- (MT_j) max over T ⊂ Z_m with |T| ≤ j, and i ≤ j, of |M_i(T) − μ(T)^i| → 0;
- (J_{≤j}) Conjecture J_i holds for 3 ≤ i ≤ j (in the full or the distinct-class form).
The first version claimed MT_j ⇔ J_{≤j}. That is not proved: MT only sees the symmetrisation A(h) + A(−h) of the
repeated-class counts A(h) = Σ_c (L(c))₂L(c+h), and −1 ∉ ⟨q⟩ at primes (at p = 211, max|A(h) − A(−h)| up to 262 against
main terms ≈ 6000; review_deepen2.md §2). The negative conclusion is unchanged.

*Proof.*
- J^full ⇒ MT is W28 Proposition S's computation (Vandermonde over the boundedly many sub-patterns of T).
- MT ⇒ J^dist: for U ⊂ Z_m, write M_i(U) = Σ_{U'⊆U} Φ_i(U'), where Φ_i(U') collects the terms
  Π_{t∈U'} (L(t−c))_{n_t} with all n_t ≥ 1.
- Möbius inversion over subsets gives Φ_i(T) = Σ_{U⊆T} (−1)^{|T|−|U|} M_i(U).
- For |T| = i the only composition is n_t ≡ 1, so Φ_i(T) = i!·C_i(T)/m.
- Under MT, M_i(U) = (|U|λ)^i + o(1), and Σ_{s=0}^{i} C(i,s)(−1)^{i−s}s^i = i!.
- Hence C_i(T) = mλ^i + o(m) = (q+1)_i/m^{i−1} + o(q), since m ≍ q. ∎

Consequences:
- An unconditional Singer moment theorem in W1, i.e. one avoiding Conjecture J, does not exist without proving J
  itself. That is the asymptotic for cyclotomic numbers of order m ≍ Q^{1/3} over F_Q (W28 Identity 4.1), beyond the
  Weil range, and W29 found no tool for it.
- **Exactly where J is needed:** for every m | N with m ≥ (q+1)/C, i.e. d ≤ CN/(q+1), and for every j ≥ 3. For
  j ≤ 2 everything is exact (Proposition 1).
- In W2 even J does not suffice. Moments of sets made of k → ∞ cosets need the C_i asymptotics with error
  o(m·k^{−i}), uniformly as λ → 0. As d decreases to O(1) the class becomes all sets, and MT becomes the
  restriction of the original problem (NO_C) to H-invariant sets. Hardness is monotone in |H|.

## 5. Data in the window (heuristic support for J; not evidence of a proof)

`scripts/deepen2_window.py` and `scripts/deepen2_analyze.py`; `data/deepen2_window_{small,large}.txt` and
`data/deepen2_analyze.txt`.
- Sample: 118 pairs (p, m), with p from 137 to 68491 (every 7th prime in [100, 3000], every 220th in
  [3000, 70000]), and every m | N with (q+1)/m ∈ [0.5, 6].
- k = 1: D_j = M_j − μ^j for the single coset.
- k = 2: the worst |M_j − μ^j| over all m − 1 pairs {0, h}, computed exactly by FFT cross-correlation.
- Normalisation z_j = D_j / √(Var_Poisson[(X)_j](μ)/m), the sampling scale of m independent Poisson(μ) loads.

| p range | pairs | rms z₃ | max \|z₃\| | rms z₄ | worst k=2, j=3 / √(2 log m) | max \|D₃\| (μ ≤ 2.5) |
|---|---|---|---|---|---|---|
| 100–1000 | 23 | 0.58 | 1.39 | 0.69 | 0.46 | 3.19 |
| 1000–5000 | 56 | 0.56 | 1.55 | 1.05 | 0.58 | 1.05 |
| 5000–20000 | 17 | 0.66 | 1.77 | 1.16 | 0.38 | 0.31 |
| 20000–68491 | 22 | 0.71 | 1.60 | 1.01 | 0.39 | 0.097 |

- The deviations sit at the sampling scale, i.e. at size O(poly(μ)·q^{−1/2}). They decay with q (max|D₃| goes from
  3.19 to 0.097).
- The worst k = 2 shift stays below the Gaussian-maximum scale √(2 log m).
- The trivial (Gauss-magnitude) error, i.e. the Theorem SM bound, is 10⁴–10⁹ times larger than the observed
  deviation (column "ratio_to_SM").
- All this is consistent with J_3, J_4 with square-root cancellation. **Heuristic.** W29 showed that the mean-square
  part of such statistics is forced by Parseval. The maxima over shifts (k = 2) are the informative part, and they
  are only data.

## 6. Characteristic 3 and the q = 27 failure (Lemma P solid; table computed)

There are three known mechanisms by which J (and hence MT) fails in the window for a prime power q = p^r. Let s
range over the proper divisors of r.
- **pure** (semiprimitive): −1 ∈ ⟨p⟩ mod m. This is the sufficient condition; purity can occur outside it in general
  (Aoki), but a direct test of g_u²/q at all 33384 pairs p ≤ 127, 1 < m < N found no accidental pure Gauss sum
  (review_deepen2.md). By Stickelberger the Gauss sums are then pure (a power of q^{1/2} times a root of unity):
  the Baer case.
- **lift:** m | p^{3s} − 1. The characters are Hasse–Davenport lifts from F_{p^{3s}}: the Kestenband case.
- **sub:** (p^t − 1) | (q−1)d for some t | 3r with t ∤ r, t < 3r. Then H̃ ⊇ F_{p^t}^*, and orbits are subfield
  subplanes.

**Lemma P.** For q = p prime and 1 < m < N, none of the three occurs.
*Proof.*
- ⟨p⟩ mod m = {1, p, p²}.
  - −1 ≡ 1 forces m | 2, but N is odd.
  - −1 ≡ p forces p² ≡ 1. With p³ ≡ 1 this gives p ≡ 1, hence m | 2.
  - −1 ≡ p² forces p⁴ ≡ 1, hence again p ≡ 1.
- r = 1 has no proper divisor, so there is no lift.
- For sub, t | 3 and t ∤ 1 give t = 3 = 3r, which is excluded. ∎

Lemma P is the precise point where "no proper subfield" enters the Singer link.

`scripts/deepen2_char3.py`, `data/deepen2_char3.txt` (single coset, k = 1; flags pure / lift / sub):

| q | m | d | μ | flags | M₃ vs μ³ | M₄ vs μ⁴ | max L |
|---|---|---|---|---|---|---|---|
| 9 | 7 | 13 | 1.43 | P–S (Baer PG(2,3)) | 3.43 vs 2.92 | 3.43 vs 4.17 | 4 |
| 9 | 13 | 7 | 0.77 | –L– (Kestenband) | 0 vs 0.46 | 0 vs 0.35 | 2 |
| 27 | — | — | — | N = 757 prime: no proper Singer subgroup | — | — | — |
| 81 | 73 | 91 | 1.12 | P–S (Baer PG(2,9)) | **9.86 vs 1.42** | **69.0 vs 1.59** | 10 |
| 81 | 91 | 73 | 0.90 | –L– (Kestenband) | 0 vs 0.73 | 0 vs 0.66 | 2 |
| 81 | 511 | 13 | 0.16 | ––S (PG(2,3)) | 0.047 vs 0.004 | 0.047 vs 0.001 | 4 |
| 243 | 13 / 4561 | 4561 / 13 | 18.8 / 0.05 | –L– / ––S | bounded m or bounded d | | |

- For the primes 7, 11, 13, 29, 37, 61, 67, 79, 571 and 2521, all flags are 0 for every m, as Lemma P says.
- For q = 3^r, r ≤ 12 (factorisations computed):
  - Divisor pairs with min(m, d) ≥ 20 exist only for r = 4, 6, 8, 9, 10, 12.
  - For r = 4 and r = 6 every such pair carries a flag, except (m, d) = (14383, 37) at r = 6 (λ ≈ 0.05, regime W2,
    not W1).
  - At r = 9 (q = 19683) unflagged pairs exist, e.g. (m, d) = (8209, 47197).

**Which hypothesis breaks for q = 3^r, and where the q = 27 failure sits.**
- **q = 27:** N = 757 is prime, so K_Singer is empty. Theorem SM holds at q = 27, since it is valid for every prime
  power, but only m ∈ {1, 757} exist. The Singer link of the chain is vacuous there, and nothing can fail. The
  only Singer subgroups are trivial or the whole group: no proper non-trivial Singer subgroup exists (W59-S1-singer,
  r = 3, 5).
- **q = 3^r with r even** (9, 81, 729, …): the hypothesis that breaks is Lemma P. The Baer subgroup
  (m = q − √q + 1: pure and sub) and the Kestenband subgroup (m = q + √q + 1: lift) lie in the window, and J fails
  there (q = 81: M₃ = 9.86 against μ³ = 1.42). Any proof of J must therefore use primality, or at least the absence
  of the three mechanisms.
- **q = 3^r with r odd ≥ 9:** unflagged window subgroups can exist, and J may hold for them. This is harmless:
  c(PG(2,3^r)) = 4 is reached by the two-graph sets, which carry no Singer structure. The q = 3^r failure of the
  whole chain is in the bridge (S2), as recorded in the wave-59 synthesis.

## 7. How this plugs into chain CH, and the j0(C) certificate

Chain CH (S2-conjecture §5.4): S2-AI(C) plus a robust S1 statement for every H ∈ K implies no (1..C)-set for p
large.

| Singer range | robust S1 input (Lemma R2 analogue) | status |
|---|---|---|
| d > CN/(q+1) (in particular all of Theorem SM's range) | Corollary T0: η_H(S) ≥ 1/(C(C+1)) for every (1..C)-set | **solid, elementary** |
| d ≤ CN/(q+1), λ ∈ [λ0, C] (W1) | needs MT_{j0(C)}, implied by J^full_{≤ j0(C)} (Proposition E). Then the same argument as torus Lemma R2 / Corollary C gives no H-invariant A with loads ≤ C missing ≤ ξN lines, by the j0 values (j0 = 4 for C ≤ 7, 6 for C ≤ 11, 8 for C ≤ 14; W28 grid scan, certified exactly in the W59-S1-torus memo) | **conditional on J^full (W28 form)** |
| d = o(q) (W2) | needs more than J (§4) | **open** |

- The j0(C) certificate concerns laws on {1..C} with near-Poisson factorial moments. It is group-independent, so it
  applies verbatim once MT_{j0} is available.
- Unconditional C-exclusion obtained here: none beyond the size bound.
- Theorem SM gives the j0 hypothesis only where μ ≥ q^{(j0−2)/(2j0−2)} → ∞.
- **The Singer half of K is therefore unconditional only in the size regime.** In the window it is sandwiched between
  the full and distinct-class forms of Conjecture J.

## 8. Summary by label

- **Solid:**
  - Proposition 1 (exact Gauss-sum formula for all j). V₂ = −1 and V₃ = Πg − q + 2 are not found in the repo in this
    all-j form. W28 Identity 4.1 and W29 D2 are its j = 3 / magnitude parts.
  - Theorem SM with explicit constants, for all j and all prime powers.
  - Corollaries SM1, SM2, T0.
  - Lemma Z (structural: no Lemma N analogue).
  - Proposition E (J^full ⇒ MT ⇒ J^dist in W1).
  - Lemma P (no subfield degeneracy at primes).
  - Novelty wording for all of these: "not found in the repo / literature read". All are elementary. SM2 repeats the
    W29 §3.1 observation for general j.
- **Reformulation:** Proposition E. The Singer moment theorem at bounded μ is sandwiched between W28's Conjecture J
  (full form) and its distinct-class form.
- **Computed:**
  - Formula checks: 7 cases, error ≤ 7·10⁻¹².
  - SM-bound checks: 1824 sets, ratio ≤ 0.917.
  - Window deviations: 118 pairs, p ≤ 68491.
  - q = 9, 81, 243 table; 3^r factorisations for r ≤ 12.
- **Heuristic:** the window data are consistent with J at the square-root scale.
- **Refuted / closed:**
  - "Torus Theorem B transfers to Singer subgroups via Weil on curves". The curves do not exist (Lemma Z).
  - "An unconditional Singer moment theorem can be proved in a range where it excludes something, without J". In
    W1 it is J (Proposition E). Outside W1 and W2 it is the size regime (SM2, T0).

**ROUTE TO PROOF: no.**
- Theorem SM is unconditional, but its whole range lies in the size regime, where nothing needs proving.
- In the window, the Singer moment theorem implies (distinct-class) Conjecture J and follows from its full form (cyclotomic numbers of order ≍ Q^{1/3}
  beyond Weil), for which no tool exists (W29).
- For d = o(q) it is harder still.
- The class is also empty at q = 27 and at about a third of primes (memo §5).

## 9. TRIED_LOG entry draft

### W60-S1-singer-moments — Singer moment theorem: unconditional only in the size regime; sandwiched between forms of Conjecture J in the window
- **Wave / dir:** wave 60, 2026-12-13_wave59_s1_singer_invariant (deepen2.md)
- **Direction:** NO (Strategy 1, structured class K_Singer), moment input for chain CH / transfer T
- **Method & exact parameters:**
  - AGY (arXiv:2510.15332 v2, DCC 94 (2026) 217) Thms 1.2, 1.3, 3.1 re-read first. 0 hits for Singer / Gauss sum /
    Jacobi / Fermat / subgroup.
  - Exact formula M_j = Σ_r C(j,r)ρ^{j−r}(q+1−r)_{j−r}W_r (Möbius over set partitions, Gauss sums over F_{q³}).
  - Bound |V_r| ≤ r!(q+1)^{r/2}; ℓ¹/ℓ² bound on the T-Fourier coefficients.
  - Möbius inversion over subsets of T, for the comparison with Conjecture J (the sandwich of Prop. E).
  - Stickelberger / Hasse–Davenport / subfield flags.
  - Numerics: formula check (7 cases); SM bound (1824 sets, p ≤ 1500); window deviations (118 (p, m), p ≤ 68491,
    k = 1 and worst k = 2 by FFT); q = 9, 81, 243 controls.
  - About 6 min, one core.
- **Outcome:**
  - SOLID: Theorem SM. |M_j − μ^j| ≤ C(j,2)(μ^j+μ^{j−1})/(q+1) + Σ_{r=3}^j (j)_r μ^{j−r/2}m^{r/2−1}, for every prime
    power and every Singer-invariant set. This gives Poisson moments to order j when m ≤ q^{j/(2j−2)−ε} (d and m
    unbounded).
  - SOLID: that range is inside the size regime (μ ≥ q^{(j−2)/(2j−2)}). With the j0 certificate it excludes nothing new
    (W29 §3.1 for j = 3).
  - SOLID: Corollary T0. For d > CN/(q+1), every (1..C)-set has η_H ≥ 1/(C(C+1)) (robust transfer, size regime).
  - SOLID: Lemma Z. There is no Lemma N analogue: no 1-dimensional subtori, line sums are single Gauss products,
    degenerate partition terms are exact (V₂ = −1, V₃ = Πg − q + 2).
  - REFORMULATION (solid): Proposition E. For λ = (q+1)/m ∈ [λ0, λ1], uniform moment asymptotics for |T| ≤ j are
    sandwiched: J^full_{≤j} ⇒ MT_j ⇒ J^dist_{≤j}.
  - SOLID: Lemma P. At prime q there are no pure / Hasse–Davenport-lift / subfield-subplane degeneracies.
  - COMPUTED: they occur at q = 9 and 81 (Baer m = 73 at q = 81: M₃ = 9.86 against μ³ = 1.42). q = 27 has an empty
    class.
  - HEURISTIC: window deviations sit at the Poisson sampling scale (rms z₃ 0.56–0.71; max|D₃| for μ ≤ 2.5 falls from
    3.19 to 0.097 as p grows), consistent with J.
- **Why it stopped:**
  - Outside the size regime the moment theorem is J (cyclotomic numbers of order ≍ q over F_{q³}, beyond Weil; no
    tool, W29).
  - For d = o(q) it is harder than J.
  - The q = 27 failure: the class is empty (N = 757 prime). For even r, the Baer and Kestenband window subgroups are flagged and J
    fails there (some window subgroups are unflagged, e.g. r = 10). The chain's
    3^r failure is in S2.
  - ROUTE TO PROOF: no.
- **Untried variants:**
  - Prove J for the k = 2 maximum over shifts only (a one-parameter family of Fermat-type curves of degree m over
    F_{q³}). Data show max/√(2 log m) ≤ 0.6.
  - Exploit the Frobenius symmetry L(qx) = L(x) of the trace-zero line.
  - A W2 statement (d = o(q)) with averaging over patterns.
  - Check whether unflagged window subgroups at q = 3^9 satisfy the J statistics (it would test whether Lemma P lists
    all degeneracies).
