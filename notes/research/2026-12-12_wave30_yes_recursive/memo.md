# Wave 30, YES lens: constructions whose description grows with p

Status: research memo, reviewed (review.md); no YES family — the five truncated families are erased by the cap
enforcement over 113 ≤ p ≤ 997, and Theorem PS (polar Schreier sets) is a correct field-agnostic family barrier,
cap ≥ (½ − o(1)) log₂ q, not a NO argument. Required review edits R1–R10 applied.

**Question.** Is there a family of point sets S_p ⊂ PG(2,p), p prime, with a description that grows with p (so the bounded-degree / definable-set barrier of Asgarli–Ghioca–Yip, arXiv:2510.15332, and the bounded-orbit barriers A01 / K_r do not apply), that blocks every line and keeps the largest line load bounded, or at least beats the repo's upper-bound records, which fit K ≈ 1.26 + 1.09 ln p?

**Short answer.** No such family was found. Six families were tested: ternary and binary "linear sets", powers of a cubic irrational, monomial curves of degree about √p, digit-swap graphs, and a new conic-polar Schreier family built from PGL(2,p). At fixed cap K their uncovered-line fraction does not go down as p grows; over 113 ≤ p ≤ 997 it goes up, about like the random capped fill (f ≤ 1, so saturation is expected). The best family (conic-polar) is flat in p. A family with bounded cap would need this fraction to fall like p^-2. For the conic-polar family a logarithmic lower bound is proved (Theorem PS), and it holds equally for q = 9, 27, 81. The ternary family is the prime-field version of the F_3-linear-set mechanism. A control shows it blocks at q = 27, 81 and fails at the nearby primes. So subfields are what the mechanism needs.

Labels used: **SOLID** (proved here, or a checked elementary fact), **SOLID-std** (proved, using one standard character-sum bound that is cited, not re-proved), **DATA** (computation, with no certificate needed), **HEURISTIC**, **REFUTED**.

Compute: 1 core, nice 19, about 27 min in total. Scripts are in `scripts/`. Build with `gcc -O2 -o scripts/repair scripts/repair.c`, then run the `batch*.sh` scripts from inside `scripts/`.

---

## 0. Set-up and the measuring stick

S is a blocking set that is also a (k,C)-arc. Write load(L) = |S ∩ L|, cap = max load, and u(S) = #{L : load(L) = 0}. N = p²+p+1.

**Measuring stick (fixed-K uncovered fraction).** Give a family instance and a cap K. First delete points greedily until every load is ≤ K. Then add points in random order, keeping a point only if it lies on an uncovered line and no load goes above K (`repair.c`, `FILL` mode). Report f_K(p) = u/N. The baseline `rand:fill` is the same process started from one point, i.e. the random capped greedy (nibble) process.

A family with bounded cap K must reach f_K(p) < 1/N ≈ p^-2. So the slope of ln f_K against ln p must eventually be ≤ -2. A family that "beats the log trend" should at least show f_K(p) going down in p.

Why this measure and not "smallest K after repair": the first batch (`data_batch1.txt`, greedy repair plus a min-conflicts tabu search, ITERS = 1000) gave the same K for every family at each p: 8–9 at p = 113, 10 at p = 211. The repair step decides the outcome and the seed family does not matter. (DATA. This repair is much weaker than the repo's SAT searches: the repo has cap 7 at 113 and cap 8 at 211; cap-7 sets are known only up to p = 197, wave 23.)

## 1. Families tested (all with descriptions that grow with p)

| id | definition | why it is a candidate |
|---|---|---|
| tern r | S = ⟨Σ ε_i u_i⟩, ε ∈ {−1,0,1}^r, u_i random in F_p³, r = round(log_3 6p) | prime-field copy of an F_3-linear set (in PG(2,3^m), rank-(m+1) F_3-linear sets block every line; random ones have cap 10–13, and the cap-4 sets of PG(2,3^r) are special ones); r ≍ log p generators |
| terntheta r | the same with u_i = θ^i, θ a root of an irreducible cubic (F_{p³} as F_p³) | structured generators ("digits" in F_{p³}) |
| digit 2 r | {0,1}-combinations, 2^r ≈ 3p | binary version |
| mono k J | J curves y = a_j x^k, k = ⌊√p⌋ | torus-invariant, with k growing past the K_r barrier range (r = o(log p)) |
| dgraph J | J graphs y = a_j·swap_b(x) + c_j, swap_b = digit swap in base b = ⌈√p⌉ | "digit-expansion" approximately additive maps (prime analogue of Bruen–Fisher additive graphs) |
| polar k | conic-polar Schreier sets (Section 2), T ⊂ PGL(2,p), \|T\| = k | Cayley/expander structure of PGL(2,p); cap is bounded by construction |

Not run, with the reason (SOLID unless marked otherwise):
- **Products of multiplicative subgroups / Bohr products.** Suppose a set is fibred over a pencil: S ∩ ℓ_a = {points with φ(a,·) ∈ B} for the lines ℓ_a of a pencil, with φ(a,·) a bijection. Then the lines of the pencil have load |B|, so cap ≥ |B|. Grids H×H, and every set of the form {x ∈ A, y − λx ∈ B}, have cap ≥ max(|A|, |B|) ≥ √|S|: the vertical lines x = a have load |B| and the lines y = λx + b have load |A|. For a single-pencil fibration, cap ≥ max fibre ≥ |S|/(p+1). A set invariant under the homologies of order d with a fixed centre has loads ≡ (0 or 1) mod d on the lines through the centre; this is a mod-d variant of Lemma P of W15-sq-lemmaP-thmT (perspectivity groups). So a subgroup of size ≍ √p used as a coordinate factor gives cap ≳ √p.
- **Bohr sets of growing rank.** Already tested in W3-bohr (worse than greedy). Not repeated.
- **Baer recursion PG(2,p) ⊂ PG(2,p²)** (HEURISTIC). The inclusion goes the wrong way for a construction. A set T ⊂ PG(2,p²) with small cap restricts to T ∩ PG(2,p), which has to meet every Baer subline. The structured T (Baer subplanes, unitals, F_p-linear sets) meet PG(2,p) in a subline plus a point, a conic, or a subplane, and none of these blocks. PG(2,p) has no proper subplane to recurse into. No candidate was found to test.

## 2. Theorem PS (polar Schreier): the conic-polar Schreier family (SOLID-std; new object, standard counting)

Novelty: the object (Schreier sets of PGL(2,q) on a conic) is new to the repo; the counting is the W13-kestenband
Lemma W / AGY Thm 3.1 Weil template (a union of t definable pieces, a product of quadratic characters, Weil, the
same ½ log₂ q − log₂ log₂ q threshold). "PGL(2,p) on a conic" appears as an untried variant in TRIED_LOG (W14-era
group searches, W15-sq-witnesses), but as invariant sets, not Schreier sets.

Fix q odd, the conic 𝒞 : XZ = Y², and P¹(F_q) ≅ 𝒞 via t ↦ (1 : t : t²). For x ≠ y on 𝒞 let E{x,y} = T_x ∩ T_y be the pole of the secant xy. In coordinates E{a,b} = (2 : a+b : 2ab). Each point Q ∉ 𝒞 defines an involution ι_Q ∈ PGL(2,q): ι_Q sends x to the second intersection of the line Qx with 𝒞. The map Q ↦ ι_Q is a bijection from the q² points off 𝒞 onto the q² involutions; this is classical. Every line is Q^⊥ for exactly one point Q.

**Definition.** For T ⊂ PGL(2,q) containing no involution, let
S_T = { E{x, gx} : g ∈ T, x ∈ P¹, gx ≠ x } ∪ { x ∈ 𝒞 : gx = x for some g ∈ T }.
This is the edge set of the Schreier graph of T on P¹, embedded as external points, plus the fixed points on the conic.

**P1 (load formula, SOLID, elementary).** For Q ∉ 𝒞, the point E{x,y} lies on Q^⊥ ⟺ Q ∈ xy ⟺ ι_Q(x) = y. A conic point x lies on Q^⊥ ⟺ ι_Q(x) = x. Hence
 load(Q^⊥) ≤ Σ_{g∈T} |Fix(g^{-1} ι_Q)| ≤ 2|T|,
because g ≠ ι_Q, so g^{-1}ι_Q ≠ 1 has at most 2 fixed points on P¹. For Q ∈ 𝒞, load(T_Q) ≤ #{(g,x) : Q ∈ {x, gx}} ≤ 2|T|. So **cap(S_T) ≤ 2|T| for every q**, and
 S_T is blocking ⟺ every involution ι has some g ∈ T with g^{-1}ι non-elliptic (it has a fixed point on P¹(F_q)).
Tangent lines are always met.

**P2 (counting, SOLID-std).** Write ι as a trace-zero matrix (u, v, w) ∈ PG(2,q). Then g^{-1}ι is elliptic ⟺ Δ_g(ι) := tr(g^{-1}ι)² − 4 det(g^{-1}ι) is a non-square. Δ_g is a quadratic form in (u, v, w). A symbolic computation (sympy) gives det Hess(Δ_g) = −32 (tr g)² (det g)². So **Δ_g is a nondegenerate conic exactly when g is not an involution**. Also Δ_{g^{-1}} ∝ Δ_g, since adj(g) = tr(g)·I − g and tr ι = 0 (in fact Δ_{adj g} = Δ_g exactly).

**Lemma R2 (SOLID).** For non-scalar g, h, Δ_h = λΔ_g with λ ∈ F_q^* holds iff h ∈ {g, g⁻¹} in PGL(2,q), and then λ is a square.
*Proof.* Δ_g(ι) = tr(gι)² − 4 det g · det ι (identity confirmed with sympy in review.md; the same form up to replacing g by g⁻¹). Comparing Δ_h = λΔ_g gives ℓ_h² − λℓ_g² = 4(det h − λ det g)·det, where ℓ_g(ι) = tr(gι) is linear, det is a rank-3 form on trace-zero matrices and the left side has rank ≤ 2. So det h = λ det g and ℓ_h² = λℓ_g², hence λ = μ² is a square and h₀ = ±μ g₀ on the trace-zero part, which gives h ∝ g or h ∝ adj g. ∎
So two Δ's are never proportional with a non-square factor; this rules out the opposite-character case (χ flipping sign, E(T) ≈ 0) on which the expansion below depends.

Let k' be the number of classes {g, g⁻¹} in T (equivalently, of distinct conics Δ_g up to scalars, by Lemma R2), and E(T) = #{ι : g^{-1}ι elliptic for all g ∈ T}. Expand Π_g (1 − χ(Δ_g))/2. A product of distinct absolutely irreducible conics is never a constant times a square. The standard bound |Σ_{P²(F_q)} χ(F)| ≤ (deg F) q^{3/2} + O((deg F)² q) for such F applies (SOLID-std: standard, cited, not re-proved; no named source checked here). Sketch of the fibring argument: fibre into the lines through a generic F_q-point P₀ and apply Weil on each line; only O(1) lines through P₀ can make F|_L a constant times a square, because the Δ_g lie in no common pencil (Lemma R2). The zeros of the Δ_g contribute O(k'q). Together:
 |E(T) − q²/2^{k'}| ≤ k' q^{3/2} + O(k'² q).

**Corollary P3 (SOLID-std).** Assume T does not contain the identity (the identity is not an involution, so the definition allows it, but it contributes a conic Δ_1 and no edges; if it is present, replace k′ by k′ − 1 in the |S_T| bound). If S_T is blocking, then 2^{k'} ≥ q^{1/2}/(k' + o(1)), so k' ≥ ½ log₂ q − log₂ log₂ q − O(1). Moreover |S_T| ≥ (q−1)k' − 4k'². Each non-involution g gives at least q−1 distinct edges {x, gx}, since a repeat forces g²x = x. g and g^{-1} give the same edges, and also the same conic Δ_g. Two maps that are neither equal nor mutually inverse share at most 4 edges. Averaging over the q² non-tangent lines then gives cap ≥ |S_T|(q−1)/q² ≥ k'(1 − O(k'/q)). Hence

 **cap(S_T) ≥ (½ − o(1)) log₂ q for every blocking S_T, for all odd q, prime or not.**

In the other direction, a random T with k = 2 log₂ q + O(1) has E(T)·(expected) < 1. So the family reaches cap ≤ 4 log₂ q + O(1) (HEURISTIC/first-moment; greedy covers in the data below).

**Checks (DATA, `polar_check.py`, `data_polar_check.txt`).** These use exact GF(q) arithmetic for q = 7, 9, 11, 13, 25, 27, 29, 31, 61, 81, 83, with 4 random T per k (3 for q > 31) and k = 1..6.
- The blocking criterion P1 agrees with direct line loads 24/24 times at each q ≤ 31.
- cap ≤ 2k always holds, and equality holds once q ≥ 25.
- E(T) tracks q²/2^k at every q. Examples: q = 27, k = 6: 11.0 against 11.4. q = 81, k = 5: 193 against 205. q = 83, k = 5: 212 against 215. k = 1 gives exactly q(q−1)/2.
- Smallest greedy cover found: k = 3, 4, 4, 5 for q = 7, 9, 11, 13; k = 6, 6, 7, 6 for q = 25, 27, 29, 31; k = 9 for q = 61, 81, 83. The prime powers behave like the neighbouring primes, as P2 predicts.
- At p = 113..997 (`repair.c`), polar:3 has cap exactly 6 and uncovered fraction 0.117–0.126 (prediction 1/8). polar:4 has cap 8 and fraction 0.062 (prediction 1/16).

**What PS says.** A Cayley/Schreier structure on PGL(2,p) gives the cleanest bounded-cap object found here: the cap is fixed at 2k with no dependence on p. But it is "definable of complexity k", and Weil makes the uncovered fraction 2^{-k} exactly, so blocking needs k ≍ log q. This is a family-level barrier in the spirit of AGY Thm 3.1, extended to k up to ½ log₂ q (unbounded complexity). It does not use primality, so it cannot be part of a NO proof, and it rules this family out as a YES route.

## 3. The ternary family: the subfield mechanism, with and without a subfield

In PG(2,3^m), rank-(m+1) F_3-linear sets block every line; random ones have cap 10–13 (table below), and the
cap-4 sets of PG(2,3^r) are special ones.

**Why it works in characteristic 3 (SOLID, elementary).** In PG(2,3^m), S = ⟨U⟩ with U an F_3-subspace of F_q³ of F_3-dimension r. A line is an F_q-plane W, which has F_3-dimension 2m. So dim_{F_3}(U ∩ W) ≥ r − m. If r ≥ m+1, every line is met, and the loads have the form (3^d − 1)/2 up to collapsing of F_q-proportional vectors.

**Control (DATA, `tern_control.py`, `data_tern_control.txt`; best of 6 random draws, 2 for q > 50).**

| q | r | \|S\|/q | uncovered lines | load values |
|---|---|---|---|---|
| 27 | 4 | 1.37 | **0** | {1, 4, 10} |
| 29 | 4 | 1.34 | 122 of 871 | 0..12 spread |
| 31 | 4 | 1.26 | 182 of 993 | 0..12 spread |
| 81 | 5 | 1.49 | **0** | {1, 4, 13} |
| 83 | 5 | 1.45 | 1149 of 6973 | 0..13 spread |
| 9 | 3 | 1.44 | **0** | {1, 4} |
| 11 | 3 | 1.18 | 24 of 133 | 0..4 |
| 25 | 4 | 1.60 | 74 of 651 | 0..13 |

So the mechanism needs the subfield F_3. The value q = 25, where {−1,0,1} is not a subfield, behaves like a prime.

**At large primes (DATA, `data_batch3.txt`, pure loads compared with a Bernoulli set of the same size).** At mean load ≈ 3.3, ternary sets leave fewer lines uncovered than random sets: 1.1% against 4.0% at p = 113, 1.65% against 3.5% at p = 331, 2.2% against 3.6% at p = 997. The advantage shrinks with p, and the cap is much larger: 19–40 against 11–15. The coverage gain comes with a heavy upper tail (an anti-concentration effect of subset sums), not with bounded loads. After truncation to cap K it disappears completely (Section 4).

**REFUTED (as a route):** "Replacing F_3 by the digit set {−1,0,1} keeps the linear-set behaviour at primes." The dimension count has no analogue, and at primes the loads spread out like random loads.

## 4. Main table: fixed-K uncovered fraction f_K(p) (DATA, `data_batch2.txt`, `data_batch3.txt`, `table_fixedK.txt`)

Each entry is the mean of 3 fill seeds, with one generator seed per family.

K = 6:

| family | 113 | 211 | 331 | 503 | 701 | 997 | d ln f / d ln p |
|---|---|---|---|---|---|---|---|
| rand:fill (baseline) | 0.080 | 0.102 | 0.122 | 0.141 | 0.157 | 0.176 | +0.36 |
| tern | 0.074 | 0.100 | 0.123 | 0.143 | 0.158 | 0.181 | +0.41 |
| terntheta | 0.075 | 0.099 | 0.123 | 0.145 | 0.159 | 0.181 | +0.41 |
| mono √p, 3 | 0.076 | 0.103 | 0.114 | 0.140 | 0.157 | 0.175 | +0.38 |
| dgraph 3 | 0.078 | 0.103 | 0.123 | 0.142 | 0.157 | 0.177 | +0.37 |
| polar 3 | 0.117 | 0.121 | 0.123 | 0.126 | 0.125 | 0.125 | +0.03 |

K = 8:

| family | 113 | 211 | 331 | 503 | 701 | 997 | d ln f / d ln p |
|---|---|---|---|---|---|---|---|
| rand:fill | 0.019 | 0.029 | 0.036 | 0.044 | 0.051 | 0.059 | +0.51 |
| tern | 0.015 | 0.026 | 0.035 | 0.044 | 0.050 | 0.061 | +0.62 |
| mono | 0.017 | 0.029 | 0.035 | 0.042 | 0.051 | 0.059 | +0.55 |
| dgraph | 0.019 | 0.029 | 0.037 | 0.045 | 0.051 | 0.059 | +0.52 |
| polar 4 | 0.053 | 0.060 | 0.061 | 0.062 | 0.062 | 0.062 | +0.07 |

**Reading.**
1. Every family with a large pure cap (tern, terntheta, dgraph, mono) matches the random capped fill within seed noise (about ±0.003) once truncated to cap K. The structure is erased by the truncation.
2. The only family whose f_K does not grow with p is polar, and it sits exactly at 2^{-K/2}, as Theorem PS predicts. At p = 997 it beats the random fill for K = 6 (0.125 against 0.176); for K = 8 the curves are projected to cross somewhat above 10³ (at 997: 0.0621 against 0.0588). Its fraction is still a constant, not something tending to 0.
3. **Fit.** A bounded-cap family needs slope ≤ −2. The observed slopes are +0.03 to +0.62 over 113 ≤ p ≤ 997 (local slopes decreasing; f ≤ 1, so saturation is expected). No family beats the log trend.
4. The repo's upper-bound records (largest p with a verified cap ≤ K: 7 @ 197, 8 @ 461, 9 @ 1229) fit K ≈ 1.26 + 1.09 ln p.

Within the polar family, K ≈ 2 log₂(p²) ≈ 5.8 ln p is needed for blocking: 0.72 ln p by the lower bound P3, and about 5.8 ln p by first moment. Taking the empirical per-unit-K decay of the random fill at p = 997 (f_6/f_8 ≈ 3) and extrapolating gives K ≈ 28 at p = 997 for the greedy fill alone (HEURISTIC). All of these are worse than the SAT-found records.

## 5. Status of the YES lens

- SOLID / SOLID-std: Theorem PS (P1, P2 with Lemma R2, P3). Δ_g is nondegenerate ⟺ g is not an involution. Fibred/product sets have cap ≥ max(|A|,|B|) ≥ √|S|. Dimension count for F_3-linear sets.
- DATA: no family tested has f_K(p) decreasing in p. The ternary mechanism blocks at q = 9, 27, 81 and fails at 11, 25, 29, 31, 83. Polar uncovered fractions equal 2^{-k} for p up to 997.
- HEURISTIC: data are consistent with c(PG(2,p)) ≍ log p. The structured families give no hint of a plateau. None of this is evidence against YES: every family here is either random-like after truncation or definable with Weil-controlled statistics, and a YES construction would have to be neither.
- What a YES family would need, from the obstructions met here: (i) no fibration with large fibres; (ii) no Weil-equidistributed "definable" defining condition, even of complexity up to ½ log₂ p (P3); (iii) no subspace mechanism, since primes have none. Nothing tested meets all three.

ROUTE TO PROOF: no. Each of the six families tested either turns random-like once the cap is enforced (the uncovered fraction at fixed cap increases over 113 ≤ p ≤ 997, log-log slopes +0.36..+0.62, local slopes decreasing; f ≤ 1, so saturation is expected) or is definable, in which case Weil pins its uncovered fraction at 2^{-k}, with a proved cap ≥ (½ − o(1)) log₂ q (Theorem PS). Neither gives a bounded-cap blocking family, and Theorem PS does not use primality, so it gives no NO argument either.

---

## TRIED_LOG entry draft

### W30-yes-recursive — Constructions with p-growing description (ternary/binary linear sets, θ-powers, √p-degree monomials, digit-swap graphs, conic-polar Schreier sets) at fixed cap
- **Wave / dir:** wave 30, 2026-12-12_wave30_yes_recursive
- **Direction:** YES (constructions) + family barrier
- **Method & exact parameters:**
  - Families: tern / terntheta r = round(log_3 6p); digit 2, 2^r ≈ 3p; mono k = ⌊√p⌋, 3 curves; dgraph 3 digit-swap graphs (b = ⌈√p⌉); polar k = 3, 4 (S_T = poles of the secants {x, gx}, g ∈ T ⊂ PGL(2,p) \ involutions).
  - Measure: truncate to cap K, then random capped fill (`repair.c` FILL mode); uncovered fraction f_K(p), K = 6, 8, p = 113, 211, 331, 503, 701, 997, 3 fill seeds; baseline = random capped fill.
  - Also: greedy+tabu repair to the smallest K (p = 113, 211; repair-dominated); pure loads of ternary sets against Bernoulli sets of the same size (p = 113, 331, 997); exact GF(q) checks of the polar family and of the ternary family at q = 7..83, including 9, 25, 27, 81.
- **Outcome:**
  - SOLID-std (Theorem PS, polar Schreier; new object, counting is the W13-kestenband Lemma W / AGY Thm 3.1 Weil template with the same ½ log₂ q − log₂ log₂ q threshold; cf. TRIED_LOG untried items "PGL(2,p) on a conic", which concern invariant sets): cap(S_T) ≤ 2|T|. S_T blocks ⟺ every involution ι has some g ∈ T with g^{-1}ι non-elliptic. Δ_g = disc(g^{-1}ι) is a nondegenerate conic ⟺ g is not an involution (det Hess = −32 tr(g)² det(g)²). Lemma R2: Δ_h ∝ Δ_g ⟺ h ∈ {g, g⁻¹}, with a square factor; k' = number of classes {g, g⁻¹} in T (identity excluded). E(T) = q²/2^{k'} + O(k' q^{3/2}). Hence cap ≥ (½ − o(1)) log₂ q for every blocking S_T, for every odd q (field-agnostic). Single input taken as standard: the 2-D character-sum bound for products of distinct conics.
  - DATA: f_K(p) increases over 113 ≤ p ≤ 997 for every family (log-log slopes +0.36..+0.62; local slopes decreasing; f ≤ 1, so saturation is expected) except polar (flat at 2^{-K/2}: 0.125, 0.0625). A bounded-cap family needs ≤ −2. tern, terntheta, mono and dgraph match the random fill within noise after truncation. The repo's upper-bound records fit K ≈ 1.26 + 1.09 ln p.
  - DATA: the ternary set is an F_3-linear set at q = 9, 27, 81 and blocks there (loads {1,4,10} / {1,4,13}; rank-(m+1) F_3-linear sets block every line, random ones have cap 10–13, the cap-4 sets of PG(2,3^r) are special ones). At q = 11, 25, 29, 31, 83 it leaves 12–18% of lines uncovered. At primes 113–997 it covers 1.6–3.5× better than random at equal size, but with cap 19–40, and the gain shrinks with p.
  - SOLID: fibred/product sets (multiplicative-subgroup grids, {x ∈ A, y − λx ∈ B}) have cap ≥ max(|A|,|B|) ≥ √|S|; a single-pencil fibration has cap ≥ max fibre ≥ |S|/(p+1).
- **Why it stopped:** each of the six families tested is either erased by cap truncation (random-like) or definable with Weil-fixed statistics (Theorem PS). None uses primality.
- **Untried variants:** Schreier sets for non-Möbius permutations π of P¹ (load = number of agreements of π with the involutions; this is the general problem in a different language); the polar family combined with SAT completion at p ≥ 200 (polar:3 seeds cap 6 with 1/8 of lines missing); the anti-concentration behind the ternary coverage gain, made quantitative (inverse Littlewood–Offord over the 3-dimensional space of hyperplane coefficient vectors).
