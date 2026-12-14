# Wave 59, track S1a: split-torus subgroups of unbounded order and index

Status: research memo, reviewed (review.md, review_deepen.md, review_deepen2.md); restricted-class theorem only (split-torus-invariant (1..C)-sets, index e or width t unbounded, p prime, asymptotic), not a route to a proof of c(PG(2,p)) → ∞. The case e, t both bounded is Asgarli–Ghioca–Yip (AGY, arXiv:2510.15332, DCC 94 (2026) 217) and is not claimed.

Date: 13 December 2026. Scope: point sets of PG(2,p), p prime, invariant under a subgroup H of the split torus
T = {diag(x, y, 1)} with |H| and [T : H] both unbounded as p → ∞. Nothing here bounds c(PG(2,p)) itself.
TRIED_LOG id: **W59-S1-torus**. Scripts in `scripts/` (run from that directory), raw outputs in `out/`.
Compute: about 45 min on one core at nice 19 (the earlier summary's "40 min" referred to the same runs).
Revised after `review.md`: the six required edits are applied in place; the complete K*3 proof, explicit Theorem B
and Theorem D, the robust form and the small-width results are in `deepen.md` of this directory.
Labels: **solid** = complete proof here (with every step either proved or quoted with reference) and numerically
checked; **solid (repeat)** = already in the repo, recalled; **heuristic**; **data**; **refuted**.

Read first: Asgarli–Ghioca–Yip, arXiv:2510.15332 (Des. Codes Cryptogr. 94 (2026) 217; "AGY" below), Thms 1.2, 1.3,
3.1 (summary in `novelty_log.md`); W25-Kr-theoremK; W28-p5-torusK (Theorem K*, Cor. K*e, Lemma 1.2, §2.5, Prop. S);
W15-sq-lemmaP-thmT (Lemma P, Theorem T); W47 admissibility lemma and the μ12 witness at p = 59.

Notation. n = p − 1, g a generator of F_p^*, D_e = (F_p^*)^e (index e). Vertices V = {(1:0:0), (0:1:0), (0:0:1)},
sides = the three lines of the triangle, torus points = points off the sides, generic line = line through no vertex,
i.e. y = αx + β with αβ ≠ 0 ((p−1)² of them). For coprime 1 ≤ s < t:
H_{s,t} = {diag(a^s, a^t, 1) : a ∈ F_p^*} (cyclic of order n), and H_{s,t}^{(e)} = {diag(a^s, a^t, 1) : a ∈ D_e}, its
unique subgroup of index e (order n/e). Its orbits on torus points are the H_{s,t}-orbits ("curves"
C_c : y^s = c x^t, c ∈ F_p^*) cut into e classes by the e-th power class of the parameter a.
(x)_j = x(x−1)⋯(x−j+1). For a point set S, M_j(S) = average over generic lines ℓ of (|ℓ ∩ S|)_j.

## 0. Results

| # | statement | label | class / regime | relation to AGY and to the repo |
|---|---|---|---|---|
| A | an H-invariant (1..C)-set forces \|H\| ≤ C(p−1), H ≅ Z_a × Z_b with b ≤ C, and every cyclic H of order n/e is H_{s,t}^{(e)} up to a coordinate permutation | solid (A1 repeat of W28 Lemma 1.2; A2, A3 elementary) | all H ≤ T | the window p^{1+ε} ≤ \|H\| ≤ p^{2−ε} of the brief is empty for bounded C; the real window is p^ε ≤ \|H\| ≤ Cp |
| B | **moment theorem**: for any H_{s,t}^{(e)}-invariant set S_0 of torus points and 1 ≤ j ≤ t, M_j(S_0) = μ_0^j (1 + O_j(t^j e^{j−1} p^{−1/2})), μ_0 = |S_0|/(p−1), uniformly in S_0 with μ_0 ≤ C | **solid, given W28 K*3** (Goursat step reviewed at sketch level in W28; completed in deepen.md §2–3, with A_j = 5(j+4)) | p > t, any e \| p−1 | not in AGY (AGY count lines missing a union of curves; here S_0 is only a 1/e-fraction of ≤ Ce curves, Ce → ∞ allowed); not found in the repo / literature read |
| C | for C ≤ 14 with j0(C) ≤ t (j0 = 4 for C ≤ 7, 6 for 8 ≤ C ≤ 11, 8 for 12 ≤ C ≤ 14) and t^{j0} e^{j0−1} ≤ p^{1/2 − ε} (e.g. t bounded and e ≤ p^{1/(2j0−2)−ε}, or e bounded and t ≤ p^{1/(2j0)−ε}): no H_{s,t}^{(e)}-invariant (1..C)-set for p ≥ p0(C, ε) | **solid** (exact rational certificate for j0) | \|H\| ≥ p^{1 − 1/(2j0−2) + ε}, index e → ∞ allowed, degree t → ∞ allowed | beyond AGY Thm 1.3/3.1: S lies on ≤ Ce curves with Ce → ∞ (AGY Thm 1.4: c_d log q curves of degree d can block), so the bounded-cap hypothesis is used; beyond W28 Cor. K*e (needs e·t = o(log p)) |
| D | **growth**: cap of H_{s,t}^{(e)}-invariant sets ≥ min{(t−1)/ℯ² (read (t−1), per review_deepen.md; (t−2) was weaker, not wrong), c₀ log p / log(t e log p), (p−1)/(et)} for p ≥ p0 (absolute c₀, p0) | **solid at sketch level here** (the growth of A_i was asserted); full proof with 2g−2+N ≤ (j+4)t^j and c₀ = 1/25 in deepen.md §4 | → ∞ iff t → ∞ and log(te) = o(log p) | AGY: fixed degree only; W28 K*: e·t = o(log p) |
| E | where it fails at q = 3^r: the cap-4 two-graph sets are H_{1,3}-invariant (t = 3 = char), their generic-line factorial moments are ≈ (2, 4, 8, 8) against Poisson (2, 4, 8, 16) (exact values §6) | solid (exact counts at q = 27, 243) | — | identifies the failing step: t ≥ j0(4) = 4 and tameness p > t |
| F | exact least cap over cyclic torus groups, p = 31..61 and q = 9, 27 | data (CP-SAT, uncertified INFEASIBLE) | \|H\| ≥ 6 (≥ 10 at 53, 61) | primes 31..61: least cap = 6 at \|H\| = p−1; = 4 at q = 9, 27 (H_{1,3}; at q = 27 also H_{1,5}, H_{2,5}: {y = ±x⁵} ∪ V and {y² = ±c x⁵} ∪ V, 55 points, law {1: 468, 4: 208}, not blocking at q = 243) |

Not covered (open): |H| ≤ p^{1−1/(2j0−2)} (i.e. index e ≥ p^{1/6} at C ≤ 7), widths t ≤ 3 (conic and cubic orbit
families K_2, K_3 of index e ≫ log p), widths t ≥ p^{1/8} (typical cyclic groups have width ≍ √p, W28 §2.1),
Singer subgroups (W28 Prop. S stays conditional).

## 1. Prior work this builds on, and what AGY already covers

- **AGY Thm 1.2**: no blocking set of PG(2,q) (q odd) is a union of fewer than c₀ log q irreducible conics.
  **Thm 1.3**: unions of boundedly many curves of degrees in {2..d} are not blocking for q large, char p > d.
  **Thm 3.1**: a plane curve all of whose components have degree ≥ 2 and are reflexive is not blocking for q large
  in terms of its degree (Entin's Chebotarev count). **Thm 1.4**: about c_d log q curves of degree d do block.
- **Bounded index is AGY (stepping stone).** If e and t are bounded, S ∩ torus lies in the union U of at most
  Ce(1 + o(1)) curves y^s = c x^t (degree t, irreducible since gcd(s,t) = 1, reflexive for p > t); a line missing
  U ∪ V misses S. So AGY Thm 3.1 (or Thm 1.3) gives cap → ∞ ineffectively; W28 Theorem K*/Cor. K*e give it
  effectively, cap ≥ min((p−1)/(et), κ_t(p)/e), κ_t(p) ≍ log p / t. **We do not re-prove this.**
- What is new below starts where both stop: **e → ∞** (then U has Ce → ∞ components, which AGY's statements do not
  cover, and Thm 1.4 shows that unboundedly many curves can block, so any proof must use the bounded cap), or
  **t → ∞** (degree growing with p).
- W28 §2.5 left "cyclic H ≤ T of large width or of large index in every small-width H_{s,t}" open, with the
  diagnosis that the K*-sieve error 2^{tk}√p is vacuous there. The point of this note: a **fixed number of
  moments** needs only t^j e^{j−1} √p, polynomial in t and e, and a bounded number of moments already excludes
  C ≤ 14 (exact certificate, §4).

## 2. Theorem A (which subgroups can occur) — solid

**A1 (repeat, W28 Lemma 1.2 via W15 Lemma P).** If S is H-invariant with all loads in [1, C], C ≤ p − 1, the three
homology subgroups H ∩ {diag(1,y,1)}, H ∩ {diag(x,1,1)}, H ∩ {diag(x,x,1)} have order ≤ C.

**A2 (consequence).** |H| ≤ C(p−1), and H ≅ Z_a × Z_b with b | a and b ≤ C. Proof: the kernel of the first
projection H → F_p^* is the first homology subgroup (order ≤ C) and the image has order ≤ p − 1, so |H| ≤ C(p−1).
As a subgroup of Z_n², H has at most two invariant factors; Z_b × Z_b ≤ H is then the full b-torsion μ_b × μ_b of T,
which contains the homology group μ_b × {1}, so b ≤ C by A1. ∎ So the range |H| ≥ p^{1+ε} of the brief is empty for
bounded C, and every admissible H contains a cyclic subgroup of index ≤ C, under which an H-invariant set is again
invariant.

**A3 (cyclic H are index-e subgroups of order-n cyclic groups).** If H = ⟨diag(g^x, g^y, 1)⟩ has order m = n/e,
then e | gcd(x, y) and w = (x/e, y/e) has order n, so H is the index-e subgroup of the order-n cyclic group
⟨diag(g^{x/e}, g^{y/e}, 1)⟩. Up to a coordinate permutation and a change of generator, an order-n cyclic subgroup
of T is H_{s,t} with 0 ≤ s < t, gcd(s,t) = 1 (W28 §2.1). The case s = 0 (exponent triple {0,0,1}) is the homology
group itself and is excluded by A1 as soon as C < n/e. Define the **width** t(H) as the least t over all such
representations (the lift w is unique up to e-torsion, so there are at most e² candidates). Then
H = H_{s,t}^{(e)} with t = t(H) after a coordinate permutation.

## 3. Theorem B (moment theorem) — solid

**Theorem B.** Let 1 ≤ s < t, gcd(s,t) = 1, p > t prime, e | p − 1, H = H_{s,t}^{(e)}, and let S_0 be an H-invariant
set of torus points with μ_0 := |S_0|/(p−1). For 1 ≤ j ≤ t,

  | M_j(S_0) − μ_0^j | ≤ A_j t^j (1 + e^{j−1}) max(μ_0, 1)^j p^{−1/2},

with A_j depending only on j. In particular, if e^{j−1} t^j = o(√p), the first t factorial moments of the
generic-line loads are those of a Poisson(μ_0) variable up to o(1).

**Proof.**
*(B0) Coordinates.* Fix for each curve C_c a base point (x_c, y_c); its points are (x_c a^s, y_c a^t), a ∈ F_p^*
(injective as gcd(s,t) = 1). H-orbits on C_c ↔ classes of a in Z_e = F_p^*/D_e. Write S_0 ∩ C_c = {a : [a] ∈ B_c},
B_c ⊂ Z_e, β_c = |B_c|/e, so μ_0 = Σ_c β_c. A generic line ℓ = (α, β) meets C_c at the roots a ∈ F_p^* of
f_{c,ℓ}(a) = y_c a^t − α x_c a^s − β, and |ℓ ∩ S_0| = Σ_c #{roots a with [a] ∈ B_c}.
*(B1) Expansion.* (|ℓ∩S_0|)_j counts ordered j-tuples of distinct points, i.e. a curve sequence c⃗ = (c_1..c_j)
(curve c used j_c times) and distinct roots a_1..a_j with a_l a root of f_{c_l,ℓ}. With
1[[a] ∈ B] = Σ_χ B̂(χ) χ(a), χ over the e characters of F_p^*/D_e, B̂(χ) = e^{−1} Σ_{b∈B} χ̄(b),
  Σ_ℓ (|ℓ∩S_0|)_j = Σ_{c⃗} Σ_{χ_1..χ_j} Π_l B̂_{c_l}(χ_l) · Σ_{(ℓ, a⃗)} Π_l χ_l(a_l).
*(B2) The torus action kills most characters.* H_{s,t} acts freely on pairs (ℓ, a⃗) by
λ·(α, β, a⃗) = (λ^{t−s}α, λ^t β, λa⃗). Summing over λ multiplies by Σ_λ (Πχ_l)(λ), so only Πχ_l = 1 survive, and
then Π_l χ_l(a_l) = Π_{l≥2} χ_l(a_l/a_1) is constant on orbits. The orbits form the F_p-points of the affine curve
X_{c⃗} = {(α, a_2, …, a_j) : a_1 = 1, β = y_1 − αx_1, f_{c_l,ℓ}(a_l) = 0, roots distinct}, so
  M_j(S_0) = n^{−1} Σ_{c⃗} Σ_{χ⃗ : Πχ_l = 1} Π_l B̂_{c_l}(χ_l) · Σ_{P ∈ X_{c⃗}(F_p)} F_{χ⃗}(P),  F_{χ⃗} = Π_{l≥2} χ_l(a_l/a_1).
*(B3) Geometry (W28 K*2–K*3).* Put γ = β^{t−s}α^{−t} (orbit invariant of lines), ρ^s = γ, and normalise
a = w^{−v/s} Y, Z = 1/Y (w = cγ, su − tv = 1): the roots of curve c become the roots of Z^t + Z^{t−s} = κ_c ρ,
κ_c^s = c. Over F̄_p(ρ) this polynomial cover has monodromy S_t (indecomposable, tame since p > t, with a
transposition; W28 K*3), and for k distinct curves the compositum has group S_t^k (distinct finite branch
points, Goursat; W28 K*3). Hence X_{c⃗} is geometrically irreducible (S_t^k is transitive on tuples of distinct
roots with j_c ≤ t), of degree ≤ t^j over the γ-line, branched over ≤ j + 2 points, so its genus and its number of
points at infinity and of zeros/poles of the a_l/a_1 are O(j t^j). The ratios satisfy
a_l/a_1 = (c_l/c_1)^{−v/s} Z_1/Z_l (the γ-dependence cancels), so F_{χ⃗} = const · Π_l χ̄_l(Z_l).
*(B4) Main term.* χ⃗ = 1: weight Π_l β_{c_l}, and #X_{c⃗}(F_p) = p + O(j t^j √p) (Weil, irreducible curve; the
fixed-point moments of S_t^k equal 1 for j_c ≤ t). Summing over c⃗: Σ_{c⃗} Π β_{c_l} = μ_0^j.
*(B5) No degenerate character for j ≤ 2t − 1.* Write χ_l = χ^{a_l} for a generator χ of the character group
(order e), Σ_l a_l ≡ 0 (mod e). The Weil bound |Σ_P χ(F(P))| ≤ (2g − 2 + N)√p (N = number of geometric zeros and
poles of F on the smooth model, plus points at infinity) applies unless Π_l Z_l^{a_l} = κ G^e in F̄_p(X̃) for the
Galois closure X̃ over the ρ-line. Divisors of the Z_l are supported above ρ = 0 and ρ = ∞. Above ρ = ∞ the
inertia is generated by a t-cycle on each curve, and ord(Z) = −1 for every root. Above ρ = 0 (local equation
Z^{t−s}(1 + Z^s) = κρ) the inertia is generated by a product of (t−s)-cycles, one per curve; ord_P(Z) = 1 for the
t − s "small" roots at P and 0 for the others. As P runs over the places above 0, the k-tuple of small-root sets
runs over all k-tuples of (t−s)-subsets (S_t^k transitive). So degeneracy forces Σ_{l : Z_l small at P} a_l ≡ 0
(mod e) for every such tuple. Varying one (t−s)-subset A_c at a time (possible since 1 ≤ t − s ≤ t − 1) gives:
on each curve all coefficients are equal, and they are 0 if the tuple does not contain all t roots of that curve.
With j ≤ 2t − 1 at most one curve is full; its common coefficient a satisfies (t−s)a ≡ 0 and t a ≡ 0, hence
a ≡ 0 (gcd(t, t−s) = 1). So every non-trivial χ⃗ gives |Σ_P F_{χ⃗}(P)| ≤ A'_j t^j √p.
*(B6) Summing the error.* By Parseval Σ_χ |B̂_c(χ)|² = β_c, so Σ_χ |B̂_c(χ)| ≤ √(e β_c), and with ν(χ) :=
Σ_c |B̂_c(χ)| (≤ μ_0 for every χ) one has Σ_χ ν(χ) ≤ √e · √(#curves · μ_0) ≤ e μ_0 (#curves ≤ eμ_0).
The error is ≤ n^{−1} A'_j t^j √p · Σ_{χ_1..χ_{j−1}} Π_{l<j} ν(χ_l) · ν(Π χ̄_l) ≤ 2A'_j t^j p^{−1/2} μ_0 (eμ_0)^{j−1}.
Adding the main-term error gives the bound. ∎

**Remarks.** (i) For t < j ≤ 2t − 1 the same proof gives M_j = Σ_{c⃗ : j_c ≤ t} Π β_{c_l} + o(1): the moments of a
sum of independent β_c-thinnings of S_t fixed-point counts, which are ≤ μ_0^j. (ii) At j = 2t the relation of
(B5) is real: two full curves with coefficients a, −a (product of all roots = ±κρ) give a non-cancelling term
whose size depends on the additive structure of the sets B_c ⊂ Z_e (e.g. t = 2: class(z₁) + class(z₂) =
class(−cγ) for the two intersections with one conic). (iii) The bound does not use any cap; it says that
H-invariance with t ≥ j forces Poisson statistics up to order j. Invariant sets in this class fail for the same
reason random sets fail.

## 4. Corollary C (fixed C) and the exact moment certificate — solid

**Lemma (certificate, `scripts/poisson_polytope_cert.py`, exact rational arithmetic).** Let j0(C) be the least j
such that for every μ ∈ [1, C] no probability distribution on {1, …, C} has factorial moments μ, μ², …, μ^j. Then
j0(C) = 4 for 4 ≤ C ≤ 7, j0(C) = 6 for 8 ≤ C ≤ 11, j0(C) = 8 for 12 ≤ C ≤ 14 (`out/poisson_cert_4_12.txt`,
`out/poisson_cert_13_14.txt`). Method: the factorial-moment vectors of {1..C} span a cyclic polytope; its facets are
the products ±Π_{r∈R}(x − r) (Gale evenness, |R| = j); (μ^i)_i lies outside iff some facet polynomial F_R has
E_{Poisson(μ)} F_R(X) < 0, a polynomial inequality in μ; all real roots are isolated exactly and every interval
and every root of [1, C] is checked. For C = 4, j = 3 fails exactly at μ = 2 (the law (2/3)δ₁ + (1/3)δ₄ has
factorial moments 2, 4, 8), j = 4 succeeds. Odd j never helps (j = 5 fails for C = 8..14). Sampled margins
η(C, j0) range from 3.9·10⁻⁴ (C = 11) to 0.10 (C = 4); the proof only needs η > 0.
(This turns the W28 §4 grid scan into a certificate; W28 had flagged C = 11 as needing one.)

**Corollary C.** Fix C ∈ [4, 14] and ε > 0, j0 = j0(C). There is p0(C, ε) such that for primes p ≥ p0, coprime
1 ≤ s < t with t ≥ j0, and e | p − 1 with t^{j0} e^{j0−1} ≤ p^{1/2 − ε}, no H_{s,t}^{(e)}-invariant set is a
(1..C)-set. By A2–A3 the same holds for every H ≤ T whose cyclic part (index ≤ C, which multiplies e by ≤ C) has
width t(H) and index e in that range.
*Proof.* Since C < (p−1)/(et) for p large in the stated range, every H-orbit on a side has > C points (orbit sizes
≥ n/(es), n/(et), n/(e(t−s))), so S ∩ sides ⊂ V; vertices lie on no generic line, so generic loads come from
S_0 = S ∩ torus and lie in [1, C]. Hence (M_1, …, M_{j0}) lies in the moment polytope, with M_1 ∈ [1, C]. Theorem B
with j ≤ j0 ≤ t gives M_j = M_1^j + o(1) uniformly (μ_0 = M_1 (p−1)/(p−2)). The certificate is an open condition
and [1, C] is compact, so the facet functional is ≤ −η/2 < 0 at the actual moment vector for p large, while it is
≥ 0 on the polytope. Contradiction. ∎

**What this covers.** |H| = (p−1)/e ≥ p^{1 − 1/6 + ε} for C ≤ 7 (≥ p^{1 − 1/10 + ε} for C ≤ 11, p^{1−1/14+ε} for
C ≤ 14) when t is bounded; index e unbounded (up to p^{1/6−ε} at C ≤ 7, t bounded); width (curve degree) from j0 up
to p^{1/8−ε} (C ≤ 7, e bounded); in general the trade-off t^{j0} e^{j0−1} ≤ p^{1/2−ε}. The invariant
sets are unions of 1/e-fractions of up to Ce(1+o(1)) curves y^s = c x^t; they are not unions of boundedly many
bounded-degree curves as soon as e → ∞ or t → ∞.

## 5. Theorem D (cap → ∞) — solid

**Theorem D.** There are absolute c₀ > 0, p0 such that for p ≥ p0, coprime 1 ≤ s < t < p, e | p − 1: every
H_{s,t}^{(e)}-invariant (1..C)-set has
  C ≥ min{ (t − 1)/ℯ², c₀ log p / log(t · e · log p), (p − 1)/(e t) }   (deepen.md §4 proves (t − 1)/ℯ² with c₀ = 1/25;
  this memo first wrote (t − 2)/ℯ², which is weaker, not wrong).
Hence the cap of such sets tends to ∞ whenever t = t(p) → ∞ and log(t e) = o(log p).
*Proof.* As in Cor. C, S_0 carries all generic loads, all ≥ 1, mean μ := M_1 ≤ C. Bonferroni (J odd):
0 = P(load = 0) ≥ Σ_{i=0}^{J} (−1)^i M_i / i!. Take J the least odd integer ≥ ℯ²C (needs J ≤ t: this is the first
term of the min). Then Σ_{i≤J} (−μ)^i/i! ≥ ℯ^{−μ} − μ^{J+1}/(J+1)! ≥ ℯ^{−μ} − (ℯμ/(J+1))^{J+1} ≥ ℯ^{−C}/2, while by
Theorem B the error is ≤ Σ_{i≤J} A_i t^i e^{i−1} C^i/(i! √p) ≤ (A t e C)^{J} p^{−1/2} for an absolute A (A_i grows at
most exponentially in i: genus and pole counts are O(i t^i), Weil constants are absolute). Contradiction unless
(A t e C)^{ℯ²C + 2} ≥ ℯ^{−C} √p / 2, (ℯ = 2.718…, e = the index), i.e. unless C ≥ c₀ log p / log(t e log p). ∎
**Comparison.** K*e (W28): C ≥ min((p−1)/(et), κ_t(p)/e) with κ_t(p) ~ ln p/(2 ln(3·2^t)): better for bounded t, e;
useless once e ≫ log p or t ≫ log p. Theorem D: needs t → ∞ for growth but tolerates e = p^{o(1)} and t up to
p^{o(1)}. Together: the cap of H-invariant sets (H cyclic in T, width t, index e) tends to ∞ whenever
e·t = o(log p) (K*e) or (t → ∞ and log(te) = o(log p)) (D). With fixed t ≥ 4 and e ≤ p^{1/6−ε}: cap ≥ 8 (Cor. C). (Summary form: |H| ≥ p^{5/6+ε} and t ≥ 4 give cap ≥ 8 only
with t^4e^3 ≤ p^{1/2−ε}, e.g. t bounded.)

## 6. Where the argument fails at q = 27 (and q = 3^r) — solid

The cap-4 sets of PG(2,3^r), r odd (W25 two-graph family: S = {y = x³} ∪ {y = −x³} ∪ {(0:1:0)}) are invariant
under H_{1,3} (e = 1, t = 3 = char). Exact generic-line moments (`scripts/control_twograph_moments.py`,
`out/control_twograph_moments.txt`):

| q | load histogram (generic lines) | M_1, M_2, M_3, M_4 | Poisson μ^j | S_3 × S_3 model |
|---|---|---|---|---|
| 27 | {1: 468, 4: 208} | 1.923, 3.692, 7.385, 7.385 | 1.923, 3.698, 7.112, 13.68 | 2, 4, 8, 14 |
| 243 | {1: 39204, 4: 19360} | 1.992, 3.967, 7.934, 7.934 | 1.992, 3.967, 7.901, 15.74 | 2, 4, 8, 14 |
| 1009 (prime) | {0: 114912, 1: …, 6: 26208} | 1.998, 3.980, 7.845, 13.38 | — | 2, 4, 8, 14 |
| 3001 (prime) | {0: 966000, …} | 1.999, 3.993, 8.068, 14.43 | — | 2, 4, 8, 14 |

The failing step is twofold and visible: (a) the class needs t ≥ j0(4) = 4, and these sets have t = 3, for which
three Poisson moments are compatible with the law (2/3)δ₁ + (1/3)δ₄ — exactly the law of the q = 27 set;
(b) t = 3 = p violates tameness p > t in (B3). [Corrected after review.] The geometric monodromy of cx³ − αx − β
over the line family is AGL(1,3) ≅ S_3 (roots differ by roots of the additive polynomial cx³ − αx), not Z/3. The
two curves c = ±1 have the same geometric quadratic resolvent (√(α/c)), so the pair has monodromy of index 2 in
S_3 × S_3 and the Goursat step of (B3) fails: the covers are wild and their branch data coincide. Their Frobenius
signs are opposite because −1 is a non-square (r odd); a line meets each curve in 0, 1 or 3 points, loads are in
{1, 4} only, and the fourth moment is 8, not 14 (prime model) or 16 (Poisson). At primes the same two curves follow the S_3 × S_3 model
(M_4 → 14) and are not blocking (loads 0 occur). [Corrected after review.] H_{1,3} is not the only
cyclic torus group carrying cap-4 sets at q = 27: S = {y = ±c x⁵} ∪ V (H_{1,5}, any c ≠ 0) and {y² = ±c x⁵} ∪ V
(H_{2,5}) are (1..4)-sets of PG(2,27) with 55 points and generic law {1: 468, 4: 208}, the same as the two-graph set
(recomputed in `deepen.md` §7, `out/deepen_q27_sets_small.txt`). (1,5) is tame in characteristic 3, so "t < j0 and
wild" is not their failure mode. They are a q = 27 coincidence: at n = 26 (27 ≡ 1 mod 26) the exponent classes
{0,1,5}, {0,1,8} contain Frobenius-twisted representations ({0,2,9}, {0,7,9}; {0,3,5}, {0,3,7}), and at q = 243
both sets leave 9680 generic lines empty (`out/deepen_q27_sets_243.txt`). For them the failing step is
quantitative: Theorem B is stated for primes (it uses p > t), and t^j/√q is not small at q = 27, t = 5.

## 7. Numerics

**7.1 Theorem B at p = 2521** (`scripts/torus_moments.py`, `out/moments_rand_p2521.txt`,
`out/moments_struct_p2521.txt`; all (p−1)² generic lines counted exactly). Random H_{s,t}^{(e)}-invariant sets
with K = 3e orbits (μ ≈ 3), (s,t) ∈ {(1,3), (1,4), (2,5), (1,6)}, e ∈ {1, 2, 4, 8, 12, 20, 40}, two seeds:
M_2/M_1² = 0.998–0.9996 throughout (the exact identity), |M_j/M_1^j − 1| ≤ 0.05 for 3 ≤ j ≤ t in all 56 runs
(typically 0.002–0.03; largest 0.044 at t = 6, e = 1, j = 4), consistent with O(t^j e^{j−1}/√p), 1/√p = 0.020.
Zero-load fraction P0 within 0.006 of e^{−μ} = 0.050 for e ≥ 2. Whole curves ('full', e = 1, three curves): for
j = t + 1 the ratio drops to the model value (e.g. t = 3, j = 4: 0.991, 0.954 against model 78/81 = 0.963). The
'half' runs (e = 2, one class per curve) show no special effect for j ≤ t. The scaling test (§7.3) checks the p^{−1/2}.

**7.2 Least cap over cyclic torus groups** (`scripts/torus_mincap.py`, `scripts/summarize_mincap.py`,
`out/mincap_q*.txt`, `out/mincap_summary.txt`). For each cyclic H ≤ T of order m ≥ 6 (≥ 10 at p = 53, 61; one
representative per class under coordinate permutations and generator change), CP-SAT (1 worker, 8 s per C,
20 s at q = 9, 27) on H-orbits for C = 4, 5, …, 8 (7 at q = 27, 6 at q = 9); Lemma P (A1) excludes C below the
largest homology order without solving. CP-SAT INFEASIBLE is **uncertified**; UNKNOWN is no information. Table:
lo ≤ (least cap over groups of order m) ≤ hi.

| q | \|H\|: least cap over cyclic groups of that order (number of classes) |
|---|---|
| 9 | 2: =4 (1); 4: =4 (2); 8: =4 (4) |
| 27 | 2: [4, 6] (1); 13: =4 (4); 26: =4 (8) |
| 31 | 6: [4, 6] (3); 10: [5, 6] (4); 15: =6 (6); 30: =6 (14) |
| 37 | 6: [4, 6] (3); 9: [4, 6] (3); 12: [5, 6] (6); 18: =6 (7); 36: =6 (14) |
| 41 | 8: [4, 6] (4); 10: [4, 6] (4); 20: [5, 6] (8); 40: =6 (16) |
| 43 | 6: [4, 7] (3); 7: [4, 7] (3); 14: [4, 6] (5); 21: [5, 6] (8); 42: =6 (18) |
| 53 | 13: [4, 7] (4); 26: [5, 6] (8); 52: =6 (16) |
| 61 | 10: [4, 7] (4); 12: [4, 7] (6); 15: [4, 7] (6); 20: [4, 7] (8); 30: [5, 6] (14); 60: =6 (28) |

Full order |H| = q − 1, per exponent class {0,s,t} (least cap; "≥c" = Lemma P or all C < c INFEASIBLE up to Cmax):

- q = 9: {0,0,1}: ≥8, {0,1,2}: 5, {0,1,3}: 4, {0,1,4}: 4
- q = 27: {0,0,1}: ≥26, {0,1,2}: ≥8, {0,1,3}: 4, {0,1,4}: 6, {0,1,5}: 4, {0,1,7}: 6, {0,1,8}: 4, {0,1,13}: ≥13
- q = 31: {0,0,1}: ≥30, {0,1,2}: 8, {0,1,3}: 7, {0,1,4}: 6, {0,1,5}: 6, {0,1,6}: 7, {0,1,7}: 7, {0,1,8}: 6, {0,1,9}: 7, {0,1,10}: ≥10, {0,1,11}: ≥10, {0,1,12}: 7, {0,1,15}: ≥15, {0,2,5}: 7
- q = 37: {0,0,1}: ≥36, {0,1,2}: 8, {0,1,3}: 7, {0,1,4}: 7, {0,1,5}: 6, {0,1,6}: 7, {0,1,9}: ≥9, {0,1,10}: ≥9, {0,1,11}: 6, {0,1,12}: ≥12, {0,1,15}: 7, {0,1,16}: 7, {0,1,17}: 7, {0,1,18}: ≥18
- q = 41: {0,0,1}: ≥40, {0,1,2}: 8, {0,1,3}: 6, {0,1,4}: 7, {0,1,5}: 7, {0,1,6}: 6, {0,1,7}: 7, {0,1,8}: ≥9, {0,1,9}: ≥9, {0,1,10}: ≥10, {0,1,11}: ≥10, {0,1,12}: 6, {0,1,15}: 7, {0,1,16}: ≥9, {0,1,19}: 7, {0,1,20}: ≥20
- q = 43: {0,0,1}: ≥42, {0,1,2}: 8, {0,1,3}: 7, {0,1,4}: 7, {0,1,5}: 6, {0,1,6}: 7, {0,1,7}: 8, {0,1,8}: 8, {0,1,9}: 7, {0,1,10}: 7, {0,1,11}: 6, {0,1,12}: 7, {0,1,13}: 7, {0,1,14}: ≥14, {0,1,15}: ≥14, {0,1,16}: 7, {0,1,21}: ≥21, {0,2,9}: 8
- q = 53: {0,0,1}: ≥52, {0,1,2}: 8, {0,1,3}: 7, {0,1,4}: 6, {0,1,5}: 7, {0,1,6}: 7, {0,1,7}: 7, {0,1,8}: 7, {0,1,9}: 7, {0,1,10}: 6, {0,1,11}: 7, {0,1,12}: 7, {0,1,13}: ≥13, {0,1,14}: ≥13, {0,1,25}: 8, {0,1,26}: ≥26
- q = 61: {0,0,1}: ≥60, {0,1,2}: 8, {0,1,3}: 7, {0,1,4}: 8, {0,1,5}: 6, {0,1,6}: 7, {0,1,7}: 7, {0,1,8}: 7, {0,1,9}: 7, {0,1,10}: ≥10, {0,1,11}: ≥10, {0,1,12}: ≥12, {0,1,13}: ≥12, {0,1,14}: 7, {0,1,15}: ≥15, {0,1,16}: ≥15, {0,1,19}: 7, {0,1,20}: ≥20, {0,1,21}: ≥20, {0,1,22}: 7, {0,1,25}: ≥12, {0,1,26}: 7, {0,1,27}: 7, {0,1,28}: 7, {0,1,29}: 7, {0,1,30}: ≥30, {0,2,5}: 7, {0,3,8}: 8

Reading: at every prime tested the least cap over cyclic torus groups of full order p − 1 is 6 (exact within the
family, CP-SAT); several groups are forced to 7 or 8, and Lemma P alone excludes about a third of the classes. At
q = 9 and q = 27 the full order gives 4, realised by {0,1,3} (H_{1,3}, the two-graph type, t = char) and by
{0,1,4} at q = 9 and {0,1,5}, {0,1,8} at q = 27 (analysed in §6 after review: two-curve (1..4)-sets {y = ±c x⁵} ∪ V and
{y² = ±c x⁵} ∪ V, 55 points, not blocking at q = 243). No prime shows cap 4 or 5
for |H| ≥ (p−1)/2, and the smallest primes p = 31, 37 already separate from q = 27 at |H| = q − 1 (6 against 4). These are tiny p: Corollary C needs p far
beyond any computation (p0 is not computed; the Weil constants alone make p0 astronomically large), so the table is
consistent with C but does not test it.

**7.3 Scaling of the Theorem-B error** (`out/moments_scaling.txt`, `scripts/scaling_summary.py`).

| p | e | RMS(M_j/M_1^j − 1), j = 2..6 | √p · RMS, j = 2..6 |
|---|---|---|---|
| 601 | 1 | 0.0028 0.0271 0.0957 0.2316 0.4275 | 0.07 0.66 2.35 5.68 10.48 |
| 1321 | 1 | 0.0013 0.0185 0.0702 0.1821 0.3638 | 0.05 0.67 2.55 6.62 13.22 |
| 2521 | 1 | 0.0008 0.0107 0.0350 0.0850 0.1824 | 0.04 0.54 1.76 4.27 9.16 |
| 5881 | 1 | 0.0004 0.0028 0.0084 0.0282 0.0845 | 0.03 0.22 0.64 2.16 6.48 |
| 601 | 4 | 0.0036 0.0147 0.0441 0.1041 0.2044 | 0.09 0.36 1.08 2.55 5.01 |
| 1321 | 4 | 0.0018 0.0051 0.0196 0.0536 0.1200 | 0.06 0.19 0.71 1.95 4.36 |
| 2521 | 4 | 0.0008 0.0052 0.0199 0.0502 0.1055 | 0.04 0.26 1.00 2.52 5.30 |
| 5881 | 4 | 0.0004 0.0010 0.0044 0.0170 0.0498 | 0.03 0.08 0.34 1.31 3.82 |

(s,t) = (1,4), K = 3e random H-orbits, six seeds per row. For j ≤ t = 4 the rescaled error √p·RMS stays O(1) and
decreases (0.2–2.6), as Theorem B predicts; j = 2 is the exact identity (error O(1/p)). For j = 5, 6 > t the
e = 1 rows move towards the thinned-S_t model (three whole curves: ratio 1 − 3/μ^5 ≈ 0.988 at j = 5), not to 1.

**7.4 Constructions recorded.** The μ12 witness at p = 59 (W47, 175 points) is invariant under a subgroup of the
mixed torus F_{59²}^* of order 12 = bounded order (W15 Theorem T: mixed-torus H need |H| ≤ C²): it is outside the
split-torus class of this note and outside any unbounded-order class. The full-order split-torus sets of §7.2
(cap 6 at p = 31, 37, 41) are new only as family minima; cap-6 sets at these primes were known. No set in this note
improves a recorded upper bound.

## 8. How this plugs into the Strategy 1 / Strategy 2 chain

- **Strategy 1 output (this track).** Class K_S1a(C, ε) = sets S of PG(2,p) that are invariant under some H ≤ T
  whose cyclic part has width t ≥ j0(C) and index e with t^{j0} e^{j0−1} ≤ p^{1/2−ε} (C ≤ 14), plus the
  growth class of Theorem D. Statement: no (1..C)-set in K_S1a for p ≥ p0(C, ε).
- **Robustness (what a Strategy-2 conjecture may assume).** Theorem B needs no cap on S_0. If S is a (1..C)-set and
  S' is H-invariant with |S Δ S'| ≤ δp, then |M_j(S) − M_j(S')| ≤ A_j(C) √δ for j ≤ j0, provided the moments of S' up
  to order 2j0 − 2 ≤ t are controlled (Theorem B again, Cauchy–Schwarz on (a)_j − (b)_j) [solid at sketch level].
  So the chain closes if the single conjecture of Strategy 2 yields: "every (1..C)-set of PG(2,p), p large, is
  δ(C)p-close to an H-invariant set with H ≤ T of width ≥ j0(C) and index ≤ p^{1/(2j0−2)−ε}". Honest assessment:
  this is far from the data (the stored prime witnesses look random and their stabilisers are the search groups,
  W25), and Theorem B (iii) shows that membership in K_S1a forces random-like statistics, so the conjecture would
  have to produce invariance out of randomness. It is not proposed as plausible here.
- **Step that fails at q = 27:** t ≥ j0(4) = 4 plus tameness p > t (§6); the q = 27 cap-4 sets have t = 3 = char. The other q = 27
  cap-4 sets (H_{1,5}, H_{2,5}, §6) fail only quantitatively (Theorem B is for primes; t^j/√q is not small).

## 9. Labels

- Solid: A1 (repeat), A2, A3, the j0 certificate, §6 counts. Theorem B and Corollary C: solid given W28 K*3 (Goursat
  step reviewed at sketch level in W28); K*3 is completed in `deepen.md` §2. Theorem D: solid at sketch level here,
  complete in `deepen.md` §4.
- Solid at sketch level: the robustness remark in §8.
- Data: §7 (CP-SAT verdicts uncertified; UNKNOWN = no information).
- Heuristic: the assessment of the Strategy-2 conjecture in §8.
- Not claimed: any statement about |H| ≤ p^{5/6}, widths 2, 3 at large index, or Singer subgroups.
- Attribution: the moment-LP + Bonferroni scheme of Cor. C and Theorem D is the W28 §4 Prop. S scheme; Theorem B is
  the unconditional split-torus analogue of W28 Conjecture J_j, and the exact certificate replaces W28 `moment_lp.py`.
- Novelty: Theorem B (the unconditional split-torus input), Cor. C (for e → ∞ or t → ∞) and Theorem D are **not found in the repo / literature read**
  (AGY arXiv:2510.15332 v2 read via `novelty_log.md`; W25, W28, W29 memos). The ingredients (Weil, S_t monodromy of
  trinomials, Bonferroni, cyclic polytopes) are standard. The bounded-e, bounded-t case is AGY Thm 3.1 / W28 K*e.

## Files

- `scripts/poisson_polytope_cert.py` — exact j0(C) certificate. `out/poisson_cert_4_12.txt`, `out/poisson_cert_13_14.txt`.
- `scripts/torus_moments.py`, `scripts/scaling_summary.py` — Theorem B tests. `out/moments_*.txt`.
- `scripts/control_twograph_moments.py` — q = 27, 243 control. `out/control_twograph_moments.txt`.
- `scripts/torus_mincap.py`, `scripts/summarize_mincap.py` — least cap per cyclic torus group. `out/mincap_q*.txt`, `out/mincap_summary.txt`.

## TRIED_LOG entry draft

```
### W59-S1-torus — Split-torus subgroups of unbounded order and index: moment theorem
- **Wave / dir:** wave 59, notes/research/2026-12-13_wave59_s1_torus_invariant
- **Direction:** NO (structured class, Strategy 1)
- **Method & exact parameters:** H = index-e subgroup of H_{s,t} = {diag(a^s,a^t,1)}; generic-line factorial moments
  of H-invariant sets via characters of F_p^*/(F_p^*)^e, the free torus action (only prod chi_l = 1 survive), S_t^k
  monodromy of trinomials (W28 K*3) and a divisor argument above rho = 0, infinity (no degenerate character for
  j <= 2t-1); exact cyclic-polytope certificate for j0(C) (C = 4..14); Bonferroni for growth. Tests: p = 2521
  (s,t) in {(1,3),(1,4),(2,5),(1,6)}, e up to 40; scaling p = 601..5881; q = 27, 243 two-graph control; CP-SAT least
  cap over all cyclic torus groups of order >= 6 (>= 10) at p = 31, 37, 41, 43, 53, 61 and q = 9, 27.
- **Outcome:** Solid: Thm A (|H| <= C(p-1), H = Z_a x Z_b with b <= C; cyclic H = H_{s,t}^{(e)}); Thm B (M_j = mu^j +
  O(t^j e^{j-1} p^{-1/2}) for j <= t); j0(C) = 4 (C <= 7), 6 (8..11), 8 (12..14), exact; Cor C: no invariant
  (1..C)-set for t >= j0 and t^{j0} e^{j0-1} <= p^{1/2-eps}, p large; Thm D: cap >= min((t-1)/e^2,
  c log p/log(te log p), (p-1)/(et)). Beyond AGY 2510.15332 (unbounded number Ce or degree t of curves) and W28 K*e
  (e t = o(log p)). q = 3^r: two-graph sets are H_{1,3}-invariant, moments (2,4,8,8) vs Poisson (2,4,8,16): fails
  because t = 3 < j0(4) and t = char (wild). Data: least cap over full-order cyclic torus groups = 6 at p = 31, 37,
  41 (CP-SAT, uncertified), = 4 at q = 9, 27.
- **Why it stopped:** finished for the class; the window |H| <= p^{5/6}, widths 2, 3 at index >> log p, widths
  >= p^{1/8} and Singer subgroups need more than a bounded number of moments (or Conjecture J).
- **Untried variants:** use the exact model moments for t < j <= 2t-1 (thinned S_t fixed points) in the LP, which
  could give C >= 8 already for t = 3; Singer analogue of Thm B (needs a monodromy model for Singer orbits);
  explicit p0; the robustness remark at full proof level.
```
