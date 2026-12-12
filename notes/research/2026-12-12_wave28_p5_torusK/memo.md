# Wave 28, program P5: Theorem K beyond K_r (diagonal groups, conic stabilisers) and the Singer gap

Date: 12 December 2026. Scope: families of group-invariant blocking sets in PG(2,p), p prime. Nothing here bounds
c(PG(2,p)) itself. Read first: W25-Kr-theoremK, W25-singer-S1-S4, W15-sq-lemmaP-thmT, W9-construct-C1, W22A-curvefam,
wave-25 memo `2026-12-12_wave25_singer_barrier/memo.md`, W14-tangents-A17p, W26-alg-mixedtorus.
Scripts: `scripts/` (run from that directory); raw outputs: `results/`. Total CPU about 6 min, one core, nice 19.
Labels: **[proved]** = proof given here and numerically checked; **[proved, sketch]** = proof at the level of detail of
W25 Theorem K (re-derived at sketch level in `review.md`, no gap found); **[conditional]**; **[numerical]**; **[heuristic]**; **[data]**.

Notation. T = {diag(x, y, 1)} ≅ (F_p^*)² (split torus), n = p − 1, V = the three vertices, "sides" = the three lines
of the triangle, generic line = a line through no vertex (y = αx + β, αβ ≠ 0). For coprime integers 0 < s < t:
H_{s,t} = {diag(a^s, a^t, 1) : a ∈ F_p^*} (order n, parametrisation injective because gcd(s,t) = 1).
K_r = H_{1,r}. d_t = Σ_{j≤t} (−1)^j/j! (derangement fraction of S_t; d_t ≥ 1/3 for t ≥ 2).
κ_t(p) = min{k : (k+4)(3·2^t)^k(√p + 1) ≥ p} ~ ln p / (2 ln(3·2^t)).

## 0. Results in one table

| family | status | where |
|---|---|---|
| torus:m, toruscyc:m (order 6m², 3m²) | m ≤ C forced (Lemma P) **[proved]**; no orbit-count barrier can exist (bounded order) **[proved, trivial]**; the family is otherwise as open as the general problem | §1 |
| any H ≤ T | homology parts ≤ C (Lemma P) **[proved]**; Goursat form H = {(g^{ea}, g^{ja+(n/f)b})}, f ≤ C **[proved]**; the power-map form H(e,f,r) holds only up to a coordinate permutation **[numerical, no proof]** (false as originally stated, counterexample at p = 17) | §1 |
| H_{s,t}, any coprime s < t (includes diag(a^s,a^t,1) with all of s, t, t−s non-units mod p−1, the W9 gap) | **Theorem K*** [proved, sketch]: cap ≥ min((p−1)/t, κ_t(p)). Known in substance for bounded t (K*0 + K*1 + AGY Thm 3.1, ineffective); the content here is the explicit κ_t, uniformity for t = o(log p), and coverage of the non-K_r groups | §2 |
| subgroups of index e in H_{s,t} (incl. split conic stabilisers cs:m, csd:m, m = (p−1)/e) | **Corollary K*e** [proved]: cap ≥ min((p−1)/(et), κ_t(p)/e); for split conics cap ≥ min(m/2, κ_2(p)/e) | §2.4, §3 |
| non-split conic stabilisers cn:m, cnd:m; all of the mixed torus F_{p²}^* | m ≤ 2C, resp. |H| ≤ C² (W15 Theorem T applies verbatim) **[proved]**; this settles the W26-alg-mixedtorus cases with d > C² only, the W26 runs with p/4 ≤ d ≤ C² remain uncertified solver verdicts | §3 |
| cyclic H ≤ T of large width D(H) ≫ log p, or of large index in every small-width H_{s,t} | open; same obstruction as Singer | §2.5, §4 |
| Singer subgroups, index m with λ = (p+1)/m in [λ0, C] | **Proposition S** [conditional on Conjecture J]; J = 3 case identified exactly with cyclotomic numbers of order m of F_{p³} **[proved]**, a regime beyond the Weil range | §4 |
| Singer subgroups with λ → 0 (orbits of size o(p)) | open | §4 |
| census data (sets not found in the repo) | exact 1-D census of the non-K_r families H_{2,5}, H_{2,7}, H_{3,7}: cap 8 at p = 43, 71, 127, 151, 181 only; none at 211..541; no cap 7 anywhere tested **[data, exhaustive in family except p = 43 (side orbit of 6 points missed, see §2.6), no certificate]** | §2.6 |

## 1. Subgroups of the split torus; torus:m and toruscyc:m

**Lemma 1.1 (structure, Goursat form) [proved, elementary].** Fix a generator g of F_p^*. Every subgroup H ≤ T is
H = {diag(g^{ea}, g^{ja + (n/f)b}, 1) : a, b ∈ Z} for some e | n, f | n and j with (n/e)j ≡ 0 (mod n/f).
Proof: π₁(H) = (F_p^*)^e = ⟨g^e⟩ and H ∩ ({1} × F_p^*) = μ_f = ⟨g^{n/f}⟩; H is the graph of a homomorphism
⟨g^e⟩ → F_p^*/μ_f, determined by the image g^j μ_f of g^e, and it is well defined iff (n/e)j ≡ 0 (mod n/f).
*Correction.* An earlier version claimed every H is H(e, f, r) = {diag(u, ζ u^r, 1) : u ∈ (F_p^*)^e, ζ ∈ μ_f}, i.e.
that the homomorphism is a power map. This is false as stated: it is a power map only when gcd(e, n/f) divides j.
Counterexample at p = 17: H = ⟨diag(g², g, 1), diag(1, g², 1)⟩ (order 64) is not of the form H(e, f, r). A brute-force
subgroup enumeration of Z_n × Z_n (review) found every subgroup to be H(e, f, r) **up to a coordinate permutation** at
n = 16, 36, 48, 72 (non-H(e,f,r) subgroups before permuting: 16/83, 51/345, 96/498, 179/851), but no proof of the
permuted form is given here **[numerical]**. No main theorem uses Lemma 1.1.

**Lemma 1.2 [proved].** If S is H-invariant with every line load in [1, C], C ≤ p − 1, then each of the three
"homology parts" H ∩ {diag(1, y, 1)}, H ∩ {diag(x, 1, 1)}, H ∩ {diag(x, x, 1)} has order ≤ C.
Proof: each is a group of homologies with common centre and axis (centres (0:1:0), (1:0:0), (0:0:1); axes y = 0,
x = 0, z = 0), so Lemma P (W15-sq-lemmaP-thmT) applies. For H = H_{s,t} these orders are gcd(s,n), gcd(t,n),
gcd(t−s,n) (an element with a^s = 1 is diag(1, a^t, 1), etc.).

**Corollary 1.3 (torus:m, toruscyc:m) [proved].** Both groups contain μ_m × {1}, homologies with centre (1:0:0) and
axis x = 0. So a torus:m- or toruscyc:m-invariant cap-C set needs m ≤ C (the lsinv/gsweep rule m ≤ K − 1 is therefore
almost forced, not a choice). The groups then have order ≤ 6C², so every invariant blocking set has at least
(p+1)/(6C²) orbits. A "bounded number of orbits ⇒ some line misses" statement is vacuous for them, and no Theorem-K
analogue exists. Invariant sets are φ_m-pullbacks (φ_m(x:y:z) = (x^m:y^m:z^m)) of *arbitrary* sets of the quotient, so
the family carries no algebraic restriction beyond bounded symmetry. Status: **open, as hard as the general problem**
up to a factor depending on C. The same holds for every group of order bounded in terms of C (tetra, octa, hesse,
klein, icosa, ...).

## 2. Theorem K* for H_{s,t}

### 2.1 Which cyclic diagonal groups are not K_r
A cyclic H ≤ T of order n is H = ⟨diag(g^s, g^t, 1)⟩. Its exponent triple {0, s, t} ⊂ Z/n is defined up to
translation (projective scaling), permutation (coordinate permutations) and multiplication by units (change of
generator). H is a K_r group iff one of s, t, t−s is a unit mod n (reparametrise by that unit). Otherwise all three
are non-units. Example: (2,5) when 30 | p−1 (orbits on the curves y² = c x⁵). These are the "diag(a^s, a^t, 1)
with both gcds > 1" left open by W9-construct-C1 and outside the W24/W25 census. They exist only when each of
s, t, t−s has a prime factor dividing p − 1 (e.g. (2,15): 2, 13 and one of 3, 5 suffice).
**Width.** D(H) = min over unit multipliers j and integer lifts of max − min of the lifted set {0, js, jt}. The
minimising lift automatically has gcd 1 (otherwise H would not have order n), so H = H_{s',t'} with t' = D(H)
up to coordinate permutation. `scripts/width.py`: among all K_r classes at p = 151..401 only O(1) have D ≤ 6;
D(H) is typically of order √p. Witness classes of waves 9/24: (173, r = 7) D = 7; (197, r = 19) D = 13;
(197, r = 68) D = 8; (293, r = 9) D = 9 [`results/width.out`].

### 2.2 Theorem K* [proved, sketch; every step numerically checked; reviewed at sketch level, no gap found in K*0–K*4]
Let p > t, p ∤ st(t−s), gcd(s,t) = 1, and let S be an H_{s,t}-invariant blocking set with all loads ≤ C. Then
C ≥ (p−1)/t or C ≥ κ_t(p). In particular the cap of H_{s,t}-invariant sets tends to infinity uniformly for t = o(log p).
*Known in substance:* K*0 + K*1 reduce S to V ∪ (≤ C bounded-degree curves, the orbit closures y^s z^{t−s} = c x^t), so for bounded t the statement
follows (ineffectively) from AGY Thm 3.1 (see §7). What is added here is the explicit κ_t, the uniformity for
t = o(log p), and the coverage of the non-K_r groups H_{s,t}.

**(K*0) Sides.** An orbit on the side y = 0 (resp. x = 0, z = 0) has size n/gcd(s,n) (resp. n/gcd(t,n),
n/gcd(t−s,n)), at least n/t, and lies on that side. So if C < n/t, S ∩ sides ⊂ V.
**(K*1) Orbit count.** For any point P ∉ S, Σ_{L∋P} |L∩S| = |S|, so |S| ≤ C(p+1). Each torus orbit has n points,
so the number k of torus orbits in S satisfies k ≤ C(p+1)/(p−1) < C + 1 for C < (p−1)/2. Hence k ≤ C. (This
replaces the K_r pencil lemma K1, which used s = 1.)
**(K*2) 1-D reduction.** Orbit invariant c(x,y) = y^s x^{−t} (a bijection from torus orbits to F_p^*: the kernel of
(u,v) ↦ v^s u^{−t} is exactly {(a^s, a^t)}). Line class γ(α,β) = β^{t−s} α^{−t} for y = αx + β (bijection from
H-orbits of generic lines to F_p^*, fibres of size n). The line meets orbit c in N(cγ) points, where
N(w) = #{a ∈ F_p^* : w^u a^t − w^v a^s − 1 = 0}, su − tv = 1. (Points (x0 a^s, y0 a^t) on the line ⇔ roots of
y0 X^t − αx0 X^s − β; the invariant of A X^t − B X^s − C under X ↦ λX and scaling is A^s C^{t−s}/B^t = cγ, and
classes ↔ invariants bijectively.) Check: 0 mismatches over all generic lines × all orbits, 9.93·10⁶ tests (9,932,448) at
(p,s,t) = (101,2,5), (131,2,5), (61,3,5), (151,2,5), (97,3,4), (109,2,3), (101,1,3) [`results/kstar_check.out`].
**(K*3) Monodromy S_t, and S_t^k for k distinct orbits.**
 - *Lemma (indecomposability).* For gcd(s,t) = 1 and p > t, f(Z) = Z^t + Z^{t−s} is indecomposable over F̄_p.
   Proof: the nonzero critical points are the s roots of tZ^s = −(t−s); their critical values Z^{t−s}·s/t are
   pairwise distinct (Z ↦ Z^{t−s} is injective on them since gcd(s, t−s) = 1) and nonzero; the only other critical
   point is 0, with value 0. If f = g∘h with deg h = b ∈ (1,t), take c with g'(c) = 0 (exists since 2 ≤ deg g < p).
   All points of h^{−1}(c) are critical points of f with the same value g(c). Two distinct ones are impossible, so
   h − c = (Z − Z0)^b. Then Z0 is a critical point of multiplicity ≥ 2b − 1 ≥ 3, so Z0 = 0 and h = Z^b + c, so b
   divides every exponent of f: b | gcd(t, t−s) = 1. Contradiction.
 - Tame (p > t) and indecomposable ⇒ primitive monodromy (Lüroth); a simple critical value gives a transposition;
   primitive + transposition ⇒ S_t (Jordan). (Consistent with the classical result on trinomials with two
   indeterminate coefficients, S. D. Cohen 1980, recalled, not re-read here.)
 - Base change: substituting a = w^{−v/s} Y turns w^u a^t − w^v a^s − 1 into σY^t − Y^s − 1 with σ = w^{1/s}; with
   Z = 1/Y this is σ = Z^t + Z^{t−s}. So the geometric monodromy over F̄_p(w) contains, and is contained in, S_t.
   The s critical values σ_i all map to the single branch point w* = (−1)^{t−s} s^s (t−s)^{t−s}/t^t, with inertia a
   transposition (w = σ^s is unramified at σ_i ≠ 0). Other branch points: 0, ∞ only.
 - k distinct orbits c_1..c_k: the covers of the γ-line have finite branch points w*/c_i, pairwise distinct. If the
   compositum group were not S_t^k, Goursat (induction) gives a nontrivial common Galois subextension of M_k and
   M_1⋯M_{k−1}. Its group is a nontrivial quotient of S_t, in which the transposition (normal closure = S_t) survives,
   so it is ramified at w*/c_k, where M_1⋯M_{k−1} is unramified. Contradiction. Arithmetic = geometric (sandwiched).
 - Check: distribution of N(w) against the fixed-point distribution of S_t, e.g. p = 4001, t = 7:
   (0.369, 0.367, 0.181, 0.065, 0.0145, 0.0038, 0, 0) against (0.368, 0.368, 0.183, 0.063, 0.0139, 0.0042, 0, 0.0002);
   joint zero density over random T (k = 2, 3, 4) matches d_t^k to 3 decimals at p = 2003, 4001
   [`results/kstar_check.out`].
**(K*4) Sieve.** Exactly as W25 (K4): 1[N=0] = Σ_{j≤t}(−1)^j binom(N,j); the curve X_J of ordered distinct root
tuples is geometrically irreducible (S_t^k is transitive on them), of degree D_J = Π (t)_{j_c}, ramified over at most
k + 2 points, so g ≤ kD_J/2; Hasse–Weil plus at most (k+2)D_J + 1 removed points; Σ_J D_J/Π j_c! = 2^{tk}. Result:
#{γ : N(cγ) = 0 for all c ∈ T} ≥ d_t^k p − 2^{tk}(k√p + k + 3) − (k + 2), positive when k < κ_t(p).
Such a γ gives generic lines (no vertex, no side point by K*0) that miss S. With k ≤ C (K*1) this proves the theorem.
**Size.** As for K_r the constant is useless at census scale: κ_t(p) ≥ 9 only from p ≈ 3·10^19 (t = 2), 1.8·10^24 (t = 3),
10^34 (t = 5), 10^44 (t = 7).

### 2.3 Fourier form (for comparison with Singer) [proved, standard]
N(cγ) = (1/(p−1)) Σ_χ χ̄(c) χ^{−t}(−β/α) χ^s(β) J(χ^{−t}, χ^s): the profile N on Z_{p−1} has Fourier coefficients
Jacobi sums of modulus √p whenever χ^s, χ^t, χ^{t−s} are nontrivial. This is the exact analogue of W25 (S1)
(|L̂|² = q for Singer). The difference is not in the magnitudes. Here the phases are traces of a rank-t local system
(K*3), and Deligne–Chebotarev controls their products when t = o(log p).

### 2.4 Corollary K*e (index-e subgroups, by saturation) [proved, given K*]
Let H' ≤ H_{s,t} have index e, and S be H'-invariant with cap C < (p−1)/(et). Then C ≥ κ_t(p)/e.
Proof: H'-orbits on the sides have size ≥ n/(e·t), so S ∩ sides ⊂ V. The saturation S' = H_{s,t}·(S ∩ torus) is a union
of k' curve orbits, each containing ≥ n/e points of S, so k' ≤ C(p+1)e/(p−1) < Ce + 1. S ⊂ S' ∪ V, and lines
missing S' ∪ V exist when k' < κ_t(p) (K*4 needs no cap). So cap → ∞ whenever e·t = o(log p).
Any H ≤ T is covered through its best intersection: C ≥ max over (s,t) of κ_t(p)/[H_{s,t} : H ∩ H_{s,t}]
(side condition aside).

### 2.5 What stays open in the split torus [heuristic]
Cyclic H ≤ T whose every small-width H_{s,t} meets it in a subgroup of large index, e.g. order-n groups with
D(H) ≫ log p (most of them, §2.1), or subgroups of K_2/K_3 of order p/(log p)². The K*-sieve error 2^{Dk}√p is then
vacuous: the same mechanism as Singer (S4). The profile still has |N̂| = √p exactly (§2.3), so only the phases are
missing.

### 2.6 Census of the non-K_r families [data; exhaustive in family except at p = 43, single implementation, no certificate]
`scripts/hst1d_search.c` (generic 1-D enumeration over T ∋ 1, all k ≤ C) + `hst_vcheck.py` (vertex/side lines) +
`hst_verify.py` (full direct line count, independent of the 1-D formulas). Validation: on (1,3) = K_3 it reproduces the
W25 kr:3 cap-7 counts (101: 6 at k = 3; 149: 1 at k = 4; 151: none).
| family (all three exponents non-units) | primes | cap 7 | cap 8 |
|---|---|---|---|
| H_{2,5} (30 \| p−1) | 151, 181, 211, 241, 271, 331, 421, 541 | none | 151 (16 T, k = 4), 181 (8 T, k = 4); none 211..541 |
| H_{2,7} (70 \| p−1) | 71, 211, 281, 421 | none | 71 (k = 3, 4); none 211..421 |
| H_{3,7} (42 \| p−1) | 43, 127, 211, 337, 379, 421, 463 | none | 43, 127 (k = 3, 4, 5 at 43; k = 3, 4 at 127); none 211..463 |
Fully verified examples (all lines counted): p = 151, H_{2,5}, T = {1,10,63,94} + 2 vertices, 602 points, loads
1..8; p = 181, T = {1,3,141,153}, 722 points; p = 127, H_{3,7}, T = {1,3,110}, 380 points (3 orbits)
[`results/hst_verify.out`, `results/census_hst.out`]. These sets are not found in the repo. They do not improve any
c(PG(2,p)) bound recorded in the repo (cap-8 sets were already known at these primes). As for kr:3, these families
stop at cap 8 after p ≈ 200, in line with K*.
**Caveat at p = 43 (H_{3,7}).** The 1-D search assumes S ∩ sides ⊂ V. At p = 43 the side orbit on x = 0 has
42/gcd(7,42) = 6 ≤ C points, so the census is **not exhaustive** there. Independent orbit-level recount including side
orbits (review): still no cap 7 at 43; cap 8 has 7,624 additional solutions containing a 6-point side orbit (10,143
cap-8 (T, side, vertex) solutions containing (1:1:1) in total). p = 43 is also outside the K* regime C < (p−1)/t.
At all other census primes the side orbits have more than 8 points.

## 3. Conic stabilisers
Notation: cs:m and cn:m denote the cyclic parts (index ≤ 2) of the repo groups csd:m and cnd:m.
- **Split (cs:m, csd:m) [proved].** Sym²(diag(z,1)) = diag(z², z, 1): exponents {0,1,2}, i.e. H_{1,2} = K_2 (orbits =
  the conics y² = cxz of a bitangent pencil). cs:m has index e = (p−1)/m in it. Corollary K*e: cap ≥ min(m/2, κ_2(p)/e)
  (the side condition C < (p−1)/(et) = m/2 of K*e). Excluded
  at bounded cap for m ≥ (p−1)/o(log p). csd adds an involution and only helps. Known in substance for whole conics
  (AGY Thm 1.2); the index-e form via saturation is not found in the repo.
- **Non-split (cn:m, cnd:m) [proved].** A generator B of the non-split torus of GL(2,p) has eigenvalues λ, λ^p; Sym²B
  has eigenvalues λ², λ^{p+1} ∈ F_p, λ^{2p}. So up to scalars it fixes a point O and a line ℓ∞ and acts on
  AG(2,p) = F_{p²} as multiplication by μ = λ^{1−p} (norm 1). So cn:m ≤ F_{p²}^*, and W15 Theorem T applies:
  |H̄| ≤ C on ℓ∞, kernel H ∩ F_p^* ⊂ {±1}, so **m ≤ 2C**. Fully excluded for unbounded m, elementarily.
- **Mixed torus in general [proved, already in W15].** Every subgroup of F_{p²}^* (acting on AG(2,p)) has
  |H| ≤ C² (W15 Theorem T). The W26-alg-mixedtorus "uncertified INFEASIBLE" verdict is therefore a theorem for
  |H| > C² only; that entry did not use W15. W26 tested all d ≥ p/4 (K = 6, 7, p = 41..101; K ≤ 10 at p = 61), so
  the cases with p/4 ≤ d ≤ C² (e.g. d ≤ 49 at K = 7) are not covered by Theorem T and remain uncertified solver
  verdicts.

## 4. Singer subgroups of order ≍ p: the exact missing ingredient

Setting: N = p²+p+1, H of index m, d = N/m, λ = (p+1)/m, L(γ) = #{z ∈ ℓ0 : class(z) = γ} on Z_m, S = ⋃_{c∈T} cosets,
Λ(γ) = Σ_{c∈T} L(γ+c). Blocking ⇔ Λ ≥ 1 everywhere. |S| ≤ C(p+1) gives k ≤ C(p+1)/d, kλ ≤ C(1 + 1/p).
So k is bounded once λ ≥ λ0 > 0, and λ ≤ C is forced. Singer subgroups of order ≍ p are therefore *not* blocked by
k (W25 S3 is weaker than it looks). Each orbit meets a line in up to ~d points, which is the obstacle.

**(J2) [proved, folklore].** For h ≠ 0, C_2(h) := Σ_γ L(γ)L(γ+h) = d exactly (difference-set property; equivalently
|L̂|² = p, W25 S1).

**Identity 4.1 [proved; checked].** For distinct nonzero h2, h3:
C_3(h2,h3) := Σ_γ L(γ)L(γ+h2)L(γ+h3) = (h2,h3)_m := #{x ∈ F_{p³} : log x ≡ h2, log(1−x) ≡ h3 (mod m)},
the cyclotomic number of order m of F_{p³} (F_p^* lies in the index-m subgroup since m | N).
Proof: an ordered triple of distinct collinear points is (⟨v⟩, ⟨vx⟩, ⟨v(1−x)⟩) with x ∉ F_p, with exactly p − 1
representations (choice of v). Relative classes are log x, log(1−x). Summing over the N lines (Singer is regular on
lines, and relative classes are invariant) gives N·C_3 = (p³−1)/(p−1)·(h2,h3)_m. Check: 0 mismatches in 870 and 1722
patterns at (p,m) = (67,31), (79,43) [`results/cyclo_check.out`].
Consequence: Weil gives |(i,j)_m − p³/m²| ≤ O(p^{3/2}), nontrivial only for m ≲ p^{3/4}. In our regime m ≍ p the main
term is p³/m² ≍ p and the needed error is o(p). **The J = 3 step is exactly "cyclotomic numbers of order m ≍ p of
F_{p³} (for m | p²+p+1) are asymptotic to p³/m²", a statement beyond the Weil range.** The J-point analogues are
generalised cyclotomic counts (J collinear points in prescribed classes).

**Conjecture J_j [heuristic].** For fixed j ≥ 3 and λ ∈ [λ0, λ1]: max over all patterns h ∈ Z_m^{j−1} of
|C_j(h) − (p+1)_j/m^{j−1}| = o(p), where C_j(h) counts ordered j-tuples of distinct points of ℓ0 with classes
class(z_i) − class(z_1) = h_i.

**Proposition S [conditional; proof complete given J_j].** Fix C and λ0 > 0. If J_j holds for 3 ≤ j ≤ J0, where J0 is
odd with C^{J0+1}/(J0+1)! < e^{−C}/2, then for p large no Singer subgroup H with λ ∈ [λ0, C] has an H-invariant
cap-C blocking set.
Proof: Vandermonde gives Σ_γ binom(Λ(γ), j) = Σ_{(j_c)} C_j(pattern)/Π j_c!, which equals m(kλ)^j/j!·(1 + O(j²/p))
plus at most binom(j+k−1, j)·o(p). Bonferroni (odd truncation) gives
#{γ : Λ = 0} ≥ m[e^{−kλ} − (kλ)^{J0+1}/(J0+1)!] − o(m) > 0, with kλ ≤ C(1+1/p) and m ≍ p.
Bonferroni needs J0 ≈ 27 for C = 8. **[numerical]** An LP on {1,..,C}-supported distributions with exactly
Poisson factorial moments (`scripts/moment_lp.py`, μ grid of 400 points in [1,C]) is infeasible from j0 = 4 moments for
C ≤ 7, 6 for C ≤ 11, 8 for C = 12. This is a grid scan, not a
certificate. A finer scan (review) gives minimal relative margins 3.3·10⁻³ (C = 7, j = 4), 6.1·10⁻³ (C = 8, j = 6),
2.3·10⁻³ (C = 9), 7·10⁻⁴ (C = 10), 4.5·10⁻⁴ (C = 12, j = 8), but only **≈ 3·10⁻⁵ for C = 11, j0 = 6**, within
floating-point noise of the LP solver: that entry needs an exact rational certificate before it is quoted. So, asymptotically, J_3 and J_4 alone would exclude Singer subgroups of order ≍ p at
cap ≤ 7. With 2% relative slack, j0 = C. [`results/moment_lp.out`]

**Data on J_3, J_4 [heuristic].** `scripts/singer_corr.py` on 24 pairs (p,m), p ≤ 373, λ ∈ [0.73, 4.11], compared
with a random-phase model (same |L̂|, independent uniform phases). J = 3: std(C_3 − mean)/√mean = 0.92–0.99 for Singer
against 0.83–0.99 random-phase (square-root cancellation, Poisson-size fluctuations). Max|dev|/mean is 1.0–1.8×
the random-phase value (e.g. p = 373, m = 147: 0.087 vs 0.080–0.090; p = 211, m = 111: 0.254 vs 0.144–0.168).
J = 4 (3000 sampled patterns): std ratio equal to random-phase within 10%; max up to 2× (p = 373, m = 273: 0.497 vs
0.256–0.277) [`results/singer_corr.out`]. The data cannot tell √p·log p from p^{1−ε} errors. Slightly heavier
extremes than random-phase are visible. Not explained; the multiplier symmetry L(pγ) = L(γ + c0) is a candidate.

**Why the K* method stops here (precise).** In §2 the phases of the √p-size Fourier coefficients are traces of a
rank-t sheaf with big monodromy, and Chebotarev controls all joint moments with error 2^{tk}√p. For Singer orbits of
size d ≍ p the analogous rank is ≍ d (W25 S4), and the only available tool (Weil/Deligne on each character sum,
then summing over the m^{j−1} characters) loses exactly the factor that square-root cancellation among Jacobi-sum
phases would recover. The same applies to split-torus groups of width D ≫ log p (§2.5). The missing ingredient
is one statement in two guises: **equidistribution of the joint phases of {G(χ)}_{χ of order | m} over F_{p³}
(equivalently, cyclotomic numbers of order m ≍ p in F_{p³}, and their J-point analogues), at accuracy o(main term)**.
No theorem covering m ≍ p is known to us (no literature search done in this lead).

## 5. Classification of cyclic invariance groups [proved for cyclic G; sketch for general G]
Let G ≤ PGL(3,p) be cyclic and S a G-invariant cap-C blocking set, p ≥ p0(C). Jordan decomposition and Hilbert 90
place G in one of four disjoint cases (a)–(d), plus remark (e):
(a) p | |G|: G contains an elation (excluded: Lemma P, |G_elation| ≤ C < p) or a regular unipotent element (excluded
    by W14-tangents-A17p once p ≥ ((C−1)2^{C−2})²);
(b) G in a mixed torus: |G| ≤ C² (Theorem T);
(c) G in the split torus: homology parts ≤ C, and C ≥ κ_t(p)/[H_{s,t} : G ∩ H_{s,t}] for every coprime (s,t)
    with C < (p−1)/(et), e = [H_{s,t} : G ∩ H_{s,t}] (K*, K*e); open when all these indices are ≫ log p / t;
(d) G in a Singer group: conditional (Prop. S) for |G| ≍ p; open for |G| = o(p) and unconditionally;
(e) Remark, not a separate case (it overlaps (b)–(d)): any G of bounded order is unrestricted beyond Lemma P.
Non-cyclic G **[sketch]**: G is invariant-compatible with each cyclic subgroup. By Jordan's theorem for p'-subgroups
of PGL(3, F̄_p) (recalled, not re-checked), a p'-group whose cyclic subgroups all have order ≤ B has order ≤ f(B).
So a large G either contains elements of order p (case a) or a large cyclic subgroup (cases b–d).

## 6. Which group-invariant families are now fully excluded at bounded cap, and which remain open
Fully excluded for p large (cap → ∞ along the family): elation and unipotent groups; the whole mixed torus beyond order
C², including non-split conic stabilisers (m ≤ 2C); torus:m/toruscyc:m with m > C; split-torus groups H_{s,t} of width
t = o(log p) and their subgroups of index e with et = o(log p), which includes all K_r (r bounded or o(log p) after
normalisation), the cuspidal and higher binomial-curve families (W9 gap), and split conic stabilisers cs:m/csd:m with
m ≥ p/o(log p).
Open: (i) Singer subgroups (conditional on J_j for order ≍ p; nothing for order o(p)); (ii) split-torus cyclic groups
of large width or large index in all small-width tori (most K_r classes with r ~ √p; the data witnesses kr:19/kr:68 at
p = 197 have D = 13 and 8, far outside any effective range); (iii) all bounded-order groups (torus:m, toruscyc:m,
Hesse, Klein, ...), which is the general problem; (iv) non-abelian groups mixing these (e.g. Singer ⋊ Frobenius: no
new constraint, the cyclic part decides).

## 7. Summary by strength
- Proved and checked: Lemma 1.1 in Goursat form (the original power-map form was false; it holds up to a coordinate
  permutation only numerically, no proof), Lemma 1.2, Corollary 1.3; K*0–K*2 and the indecomposability lemma; Corollary K*e (given K*);
  non-split conic stabilisers m ≤ 2C (Theorem T); mixed torus |H| ≤ C², which settles W26-alg-mixedtorus only for
  d > C² (the W26 runs with p/4 ≤ d ≤ C² remain uncertified); Identity 4.1 (C_3 = cyclotomic numbers of F_{p³}); J2 flatness.
- Proved, sketch level (same level as W25 Theorem K; reviewed in `review.md`, no gap found in K*0–K*4 at sketch
  level): Theorem K* (K*3 Goursat step, K*4 constants).
- Conditional: Proposition S (Singer, order ≍ p) on Conjecture J_j.
- Numerical: moment LP (j0 = 4 for C ≤ 7, exact Poisson moments; grid scan, not a certificate; the C = 11, j0 = 6
  entry has relative margin ≈ 3·10⁻⁵ and needs an exact certificate); J_3/J_4 statistics consistent with random phases.
- Data: census of H_{2,5}, H_{2,7}, H_{3,7} (exhaustive in family except p = 43, no certificate); three fully verified cap-8 sets.
- Known in substance: K* for whole curves of bounded degree is covered by AGY Thm 3.1 (bounded number of bounded-degree
  curves is not blocking); split conics by AGY Thm 1.2; Lemma P and Theorem T are folklore-level (W15). What is not
  found in the repo: the automatic orbit bound for all H_{s,t}, the saturation corollary, the explicit monodromy for
  general trinomial families, the cn:m exclusion, the cyclotomic identification of the Singer J = 3 step and the
  conditional Proposition S.

## TRIED_LOG entry draft

### W28-p5-torusK — Theorem K beyond K_r: diagonal groups H_{s,t}, conic stabilisers, and the exact Singer gap
- **Wave / dir:** wave 28 (program P5), 2026-12-12_wave28_p5_torusK
- **Direction:** NO (family-only lower bounds) + data
- **Method & exact parameters:** (1) Subgroups of T in Goursat form {(g^{ea}, g^{ja+(n/f)b})}; Lemma P bounds the
  three homology parts by C, so torus:m/toruscyc:m need m ≤ C (bounded order, no orbit-count barrier possible). The
  original power-map form H(e,f,r) is false as stated (counterexample at p = 17); it holds up to a coordinate
  permutation numerically only (n = 16, 36, 48, 72), no proof. (2) Theorem K* for H_{s,t} = {diag(a^s,a^t,1)},
  gcd(s,t) = 1: sides (K*0), orbit count k ≤ C from |S| ≤ C(p+1) (K*1), 1-D reduction with c = y^s x^{−t},
  γ = β^{t−s}α^{−t} (K*2), monodromy S_t via indecomposability of Z^t + Z^{t−s} and Goursat (K*3), W25 sieve (K*4).
  Corollary K*e for index-e subgroups by saturation (side condition C < (p−1)/(et)). (3) Conic stabilisers (cs:m/cn:m
  = cyclic parts of csd:m/cnd:m): split = K_2-type (K*e, cap ≥ min(m/2, κ_2(p)/e)); non-split ⊂ mixed torus ⇒
  m ≤ 2C by W15 Theorem T. (4) Singer: C_3 identified with cyclotomic numbers of order m of F_{p³}; Proposition S
  (Bonferroni) conditional on J-point correlation bounds; moment LP for how many moments suffice. Computations:
  kstar_check.py (9.93·10⁶ reduction tests; N(w) vs S_t, t ≤ 7, p ≤ 4001), width.py, hst1d_search.c census of H_{2,5}
  (p = 151..541, 8 primes), H_{2,7} (71..421, 4), H_{3,7} (43..463, 7) at C = 7, 8; singer_corr.py on 24 (p,m),
  p ≤ 373; cyclo_check.py at (67,31), (79,43); moment_lp.py for C = 4..12.
- **Outcome:** Proved: K* (sketch level; reviewed in this wave's adversarial review: no gap found in K*0–K*4 at sketch
  level): cap ≥ min((p−1)/t, κ_t(p)), κ_t ~ ln p/(2 ln(3·2^t)), so the W9 "both gcds > 1" diagonal groups are dead
  at bounded width. Known in substance: K*0 + K*1 + AGY Thm 3.1 give K* for bounded t (ineffective); the content not found
  in the repo is the explicit κ_t, uniformity for t = o(log p), and coverage of the non-K_r groups. K*e: cap ≥ κ_t(p)/e when
  C < (p−1)/(et). cn:m needs m ≤ 2C. Mixed torus |H| ≤ C² (W15 Theorem T) settles the W26-alg-mixedtorus cases with
  d > C² only; the W26 runs with p/4 ≤ d ≤ C² remain uncertified solver verdicts. C_3 = cyclotomic numbers (checked,
  0 mismatches; independently re-checked in review). Conditional: Singer subgroups of order ≍ p excluded at cap C if
  J_j holds for j ≤ J0(C). Numerical (grid scan, not a certificate): exact Poisson moments up to j0 = 4 (C ≤ 7),
  6 (C ≤ 11) suffice; the C = 11, j0 = 6 entry has relative margin only ≈ 3·10⁻⁵ and needs an exact certificate.
  Singer J = 3, 4 fluctuations equal random-phase size (std/√mean 0.92–0.99), with max deviations up to 2×
  random-phase. Data (sets not found in the repo): non-K_r families have cap-8 sets only at 43, 71, 127, 151, 181
  (e.g. p = 127, 380 points, 3 orbits of H_{3,7}); none at 211..541; no cap 7. The 1-D census is not exhaustive at
  p = 43 (H_{3,7}: the x = 0 side orbit has 6 ≤ C points; p = 43 is outside the K* regime C < (p−1)/t); independent
  orbit-level recount including side orbits: still no cap 7 at 43; cap 8 has 7,624 additional solutions containing a
  6-point side orbit. Effective constants useless (κ_t ≥ 9 only from p ≈ 3·10^19, 1.8·10^24, 10^34, 10^44 for
  t = 2, 3, 5, 7).
- **Why it stopped:** finished. Remaining gap: equidistribution of joint Gauss/Jacobi phases (cyclotomic numbers of
  order m ≍ p in F_{p³}, beyond the Weil range m ≲ p^{3/4}); the same obstruction applies to split-torus groups of
  width ≫ log p.
- **Untried variants:** a proof (or refutation) that every H ≤ T is H(e,f,r) up to a coordinate permutation. Rigorous
  LP certificates (exact rational) for the j0 table, first for C = 11, j0 = 6. A literature search for cyclotomic
  numbers of large order m | p²+p+1 in F_{p³}, or sum-product bounds for subgroups containing F_p^*. J = 3 statistics
  for p up to 2000 and for high-width split-torus profiles (Jacobi-sum phases J(χ^{−t}, χ^s) with t ~ √p). The census
  of H_{s,t} with t = 8..11 and cap 8 at p ≤ 1000, including side orbits whenever some side orbit has ≤ C points.
  Non-cyclic part of the §5 classification (Jordan's theorem step, unverified). Singer subgroups with λ → 0.
