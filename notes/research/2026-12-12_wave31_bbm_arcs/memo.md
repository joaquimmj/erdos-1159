# Wave 31 — Ball–Blokhuis–Mazzocca machinery for (1..C)-sets (W31-bbm-arcs)

Status: research memo, reviewed (review.md); NO ROUTE — heuristic barrier B-BBM with solid components (Lemmas 1, 2, R, Theorems P, Q); Lemma 1 is a repo repeat.

**Lens.** Ball–Blokhuis–Mazzocca (BBM, 1997) and Ball–Blokhuis (1998) prove that PG(2,q), q odd, has no
maximal arcs (loads in {0,n}). They use the Rédei polynomial, the fact that on every parallel class
F_m(T) is an n-th power, and, for n | q, the Frobenius. This memo asks which load sets L ⊂ {0..C} this
machinery can rule out in PG(2,p), p prime. In particular: can it reach L = {1..C} directly, or through a
derived, weighted or dual set?

**Short answer.** At a prime p the machinery reduces to three statements, all proved and tested below:

* Lemma 1 (counting). For d ∤ p, global mod-d structures do not exist.
* Theorems P and Q (BBM propagation). These control only sets of "pure" directions on one line, and they
  bite only once that set has size about Cp/(C+1) (≥ 2p/3; 4p/5 to 6p/7 for the census sets).
* Lemma R (Fourier, ridge functions). Purity in almost every direction is impossible.

None of these produces a contradiction for an actual (1..C)-set. In every set we tested at p ≥ 13 the
number of pure directions is 0 or 1. BBM needs about p/d of them (Lemma 2) or about Cp/(C+1) (Theorems P
and Q). **Status: route closed (heuristic barrier; its components are solid). No NO proof comes out of it.**

Labels: **solid** = proved here, and every checkable step was also tested numerically. **heuristic** =
argued but not proved. **refuted** = shown false. BBM and Ball–Blokhuis were not re-read in full. The
outline in §1 comes from the standard account and agrees with the repo's notes (PRIOR_ART, L12/L23).

Scripts are in `scripts/` and outputs in `data/`. Total compute was about 6 CPU-minutes, at nice 19 on 1 core.

---

## 0. Notation

* p is a prime and q = p^h. A (1..C)-set S is a set in which every line ℓ has load k(ℓ) = |ℓ ∩ S| ∈ {1..C}.
  We always take C < p.
* Fix a line ℓ_∞. Write S_∞ = S ∩ ℓ_∞ (1 ≤ |S_∞| ≤ C), S_aff = S \ ℓ_∞ and N = |S_aff|.
* For a direction m ∈ ℓ_∞ \ S_∞, the p affine lines through m have loads k_m(c), c ∈ F_q. These are their
  full loads, because m ∉ S.
* Rédei polynomial: R(T,X) = ∏_{(a,b)∈S_aff} (T − (b − Xa)). Then R(T,m) = F_m(T) = ∏_c (T − c)^{k_m(c)}.
  We write R = Σ_j σ_j(X) T^{N−j}, where deg_X σ_j ≤ j.
* Power sums: P_k(m) = Σ_{x∈S_aff} (b_x − m a_x)^k = Σ_c k_m(c) c^k (computed in F_p).
* Purity. A direction m is **(d,r)-pure** if every affine line through m has load ≡ r (mod d). It is
  **constant-load** if all p of those loads are equal. D always denotes a set of (d,r)-pure directions on
  one ℓ_∞, all with the same r. We set M = (N − r q)/d.

## 1. The BBM mechanism (outline, not re-read)

For a maximal arc of degree n, every F_m is G_m^n. The argument then runs in three steps:

1. If n | q, the n-th power is lacunary: G^n(T) = G^{(n)}(T^n). So σ_j(m) = 0 for every j ≢ 0 (mod n)
   below the relevant degree.
2. deg σ_j ≤ j < (number of directions). So σ_j ≡ 0 as a polynomial in X, and the structure spreads to the
   whole Rédei polynomial.
3. A parity computation (q odd) gives the contradiction.

Step 1 needs a p-power structure, which means a load set inside r + pZ. At prime p and C < p that would
force constant loads. This is the known observation that "the BBM Frobenius step fails at prime p"
(W12-radon P5). What is left at a prime is step 2 with n coprime to p: formal n-th roots, using Newton's
identities in degrees below p. §§3–5 work out exactly what that gives.

## 2. Global congruences: counting alone (solid)

Lemma 1 is not new: it is the same as W28-p1-mod3stab Prop 1 / W1-A05 Lemma 0 / W12-radon P3 (repo), and is
the classical Tallini Scafati counting.

**Lemma 1.** Let w be an integer weighting of the points of PG(2,q), and let d ≥ 2 satisfy gcd(d,q) = 1.
Suppose every line has weighted load ≡ λ (mod d). Then w is constant mod d.

*Proof.* Let W = Σ w. For any point x, summing the loads of the q+1 lines through x gives
W + q·w(x) ≡ (q+1)λ (mod d). Since q is a unit mod d, w(x) ≡ q^{-1}((q+1)λ − W) for every x. ∎

**Corollary 1 (load-set classification at prime p).**

* Let L ⊂ {0..C} with |L| ≥ 2 and g = gcd(L − L) ≥ 2, so that L ⊂ r + gZ. Then no set of type L exists in
  PG(2,p): Lemma 1 with w = 1_S would make 1_S constant mod g, but g ≤ C < p and S is a non-trivial set.
  For two-valued L this is Tallini Scafati (n − m | q).
* So the BBM n-th-power structure can only exist when g | q, which at prime p means g = p. BBM's entire
  content therefore sits in the case d | q, which does not occur at primes.
* For gcd(L − L) = 1, for example L = {1..C} with C ≥ 2, and also L = {0,1,4}, no global n-th-power
  structure exists for any n. That includes weighted multisets of S, since Lemma 1 forces the weights to be
  constant on all points, so the support is the whole plane.
* Derived dual sets are covered too. PG(2,p) is self-dual, so Lemma 1 applies to any set of lines: for
  example the lines of load ≥ 2, or the lines of load ≡ 0 mod r. None of these has pencil counts constant
  mod d with d ∤ p.

**Numerical check** (`lemma1_rank.py`, `data/lemma1_rank.txt`). This is dim{(w,λ) : Aw ≡ λ·1 mod d} over
F_d for d ∈ {2,3,5,7}:

| q | d ∤ q | d = p |
|---|---|---|
| 5, 7, 11, 13 | 1 (constants only) | 16 (q=5), 29 (q=7) |
| 9 | 1 | **55** (d = 3) |
| 25 | 1 | **426** (d = 5) |
| 27 | 1 | **541** (d = 3) |

The extra solutions at d | q include the Baer subplanes, whose loads lie in {1,4} ≡ 1 mod 3 at q = 9 and
in {1,6} ≡ 1 mod 5 at q = 25. Lemma 1 correctly fails exactly where d | q.

## 3. Partial structure: the BBM propagation lemma at prime p (solid)

**Lemma 2 (formal-root propagation).** Let q = p be prime, and let D be a set of (d,r)-pure directions
with gcd(d,p) = 1 and M = (N − rp)/d ∈ Z_{≥0}. For each m define the virtual power sums s_k(m) = P_k(m)/d
(1 ≤ k ≤ p−2), and let e_j(m) be the elementary symmetric functions obtained from them by Newton's
identities (valid for j ≤ p−1). Let J = min(|D|, p−1). Then

  e_j(X) ≡ 0 as polynomials, for every M < j < J.

The vertical direction counts in D. It corresponds to the leading coefficient after homogenising.

*Proof.* Take m ∈ D. Then F_m = (T^p − T)^r · G_m^d with deg G_m = M. For 1 ≤ k ≤ p−2 we have
Σ_{c∈F_p} c^k = 0, so the s_k(m) are exactly the power sums of the roots of G_m. Hence e_j(m) = 0 for
j > M. Each e_j is a polynomial in X of degree ≤ j, and it vanishes at |D| > j points, so e_j ≡ 0. ∎

The lemma is non-vacuous only if **|D| ≥ M + 2 = (N − rp)/d + 2**. At the centre of the window
(N ≈ 2p..Cp, r = 1) that means |D| ≳ p/d.

*Refinement.* r need not be the least residue: any r' ≡ r (mod d) with r' ≤ the minimum load through every
m ∈ D works, and gives M' = (N − r'p)/d. If no line of load < r' passes through any m ∈ D, M' is smaller by a
multiple of p/d. So the order-p requirement holds unless the directions are near-constant-load, a case
Theorem Q covers (J ≳ Cp/(C+1)). This changes no census row, since |D| ≤ 1 for p ≥ 13.

**Tests.**

* `formal_root.py`, on the p = 11, C = 4 set with |S| = 21. Take ℓ_∞ = line 10, d = 3, r = 1. Then
  N = 17, D = {2, 6, 9, 10} and M = 2. The prediction "e_3 ≡ 0" holds at **12/12** points of ℓ_∞ (11/11 off S_∞). For j ≥ 4,
  e_j vanishes only on D (4/11, and one extra zero at j = 6). The propagation stops exactly at |D|.
* `redei_graph.py`: the graph of x^{(p+1)/2} at p = 13 and p = 17. It has (p−1)/2 constant-load-1
  directions, the extremal case of Rédei/Lovász–Schrijver. As predicted, P_k(m) = 0 for all m and all
  k < (p−1)/2.

## 4. Theorem P: constant-load directions (solid; uses only char p > C, not primality)

**Theorem P.** Let S be a (1..C)-set in PG(2,q), q = p^h, p > C. Let D ⊆ ℓ_∞ \ S_∞ be a set of
constant-load directions. (All of them then have the same load r = N/q.) If |D| > q − 1 − q/C, then
**every** direction in ℓ_∞ \ S_∞ is constant-load.

*Proof.* For m ∈ D, F_m = (T^q − T)^r = T^{rq} − rT^{rq−q+1} + …, so σ_j(m) = 0 for 1 ≤ j ≤ q−2. Since
deg σ_j ≤ j, σ_j ≡ 0 for j < J = min(|D|, q−1). Newton's identities in the direction
"σ ↦ power sums" need no division, so P_k(m) = 0 for 1 ≤ k < J and every m. In addition
Σ_c k_m(c) = N ≡ 0 (mod p).

Now fix m ∉ S_∞ and write the load function as a polynomial g(c) = Σ_t a_t c^t of degree ≤ q−1. Then
Σ_c g(c) c^k = −a_{q−1−k}. So deg g ≤ q − 1 − J. But g takes values in {1..C}, and these are distinct in
F_p because p > C. A non-constant g therefore has q ≤ C·deg g. Hence g is constant whenever
q − 1 − J < q/C. ∎

**Tests.** The Baer subplanes at q = 9 (p = 3, C = 4) and q = 25 (p = 5, C = 6) have p ≤ C, so they lie
outside the hypothesis p > C and are **not** tests of Theorem P (`census_np.py` finds all their directions
outside S_∞ constant-load, but this is irrelevant to the theorem). The core degree step (deg of the load
interpolant ≤ q − 1 − J for every direction) was checked independently in review on graphs of x^e at
p = 11, 13, 17, 19 with e = (p+1)/2 and e = 3: it holds in all 8 cases and is attained for e = (p+1)/2.
Theorem P is not a contradiction tool by itself.
* The Rédei graph shows that at prime p the true bound for r = 1 is (p−1)/2 (Rédei/Lovász–Schrijver),
  which is much stronger than Theorem P. Theorem P does not use primality. A Rédei-type, prime-specific
  sharpening for sets of size rp is an open variant; see §9.

## 5. Theorem Q: (d,r)-pure directions, prime p (solid)

**Theorem Q.** Let p be prime, D a set of (d,r)-pure directions, J = min(|D|, p−1) and M as above with
M < J. For every m ∉ S_∞, let g = k_m − r (taking at most C values) and let Ψ_m be the monic degree-M
polynomial with the e_j of Lemma 2. Define A(T) = Σ_c g(c) ∏_{c'≠c} (T − c') and

  Q_m = A·Ψ_m − d·Ψ_m'·(T^p − T).

Then deg Q_m ≤ p + M − J − 1, and Q_m(c) = −g(c)Ψ_m(c) on F_p. Consequently, if

  p − M > (C+1)·max(p + M − J − 1, M),

the load function of **every** direction m ∉ S_∞ is constant outside the at most M zeros of Ψ_m. For
M = 0 this recovers Theorem P. (Convention: m ∉ S_∞ throughout, so g takes at most C values; the
constant C+1 above is a harmless overestimate. Allowing S_∞-directions with affine loads would need C+1.)

*Proof.* A/(T^p − T) = Σ_{k≥0} (Σ_c g(c)c^k) T^{−k−1}. Its coefficients agree with those of dΨ'/Ψ for
k = 0 (both equal N − rp = dM) and for 1 ≤ k < J (Lemma 2, plus Σ c^k = 0). Multiplying the difference,
which is O(T^{−J−1}), by (T^p − T)Ψ (degree p + M) gives the degree bound. Evaluating at c ∈ F_p:
A(c) = −g(c), because ∏_{c'≠c}(c − c') = (T^p − T)'(c) = −1. Off the zeros of Ψ, g = −Q/Ψ is a rational
function of degree δ = max(deg Q, M). If it is non-constant it takes each value at most δ times, so
p − M ≤ (C+1)δ. ∎

**Test** (`thmQ_check.py`, the p = 11 set above). Q_m = 0 exactly for m ∈ D. For every other m,
deg Q_m = 8, which equals the bound p + M − J − 1 = 8, so the bound is attained. The identity
Q(c) = −g(c)Ψ(c) holds at all 11·11 pairs (m, c).

**Thresholds.** The conclusion of Theorem Q needs J ≳ p(1 − 1/(C+1)) + M(1 + 1/(C+1)). At the centre of
the window, with d < C, M is of order p/d, so the condition cannot even be met with J = p − 1 unless
M < p/(C+2). In effect only near-constant-load directions (d > (N/p − r)(C+1)) carry usable information.
**The formal-root machinery adds nothing for small moduli d.** This is solid as an inequality. The claim
that it is the *only* consequence is heuristic.

## 6. Lemma R: purity cannot hold in almost all directions (solid; needs gcd(d,q) = 1, not primality)

**Lemma R.** Let A be Z/d with gcd(d,q) = 1, or Z. Let w : AG(2,q) → A be non-zero with constant
projections in all directions except k ≥ 1 of them, and with supp w ⊆ S, where |S ∩ ℓ| ≤ C for every
line ℓ. Then

  (q−1)² ≤ k(C−1)(q−1) + (2^k − k − 1)|S|.

So for |S| ≤ Cq, the number of directions in which 1_S is (d,·)-pure is at most q + 1 − k_0, with
k_0 ≈ log₂(q/C).

*Proof.* q is a unit in A[ζ_p], so Fourier inversion holds. Constant projection along v is equivalent to
ŵ vanishing on v^⊥ \ {0}. So ŵ is supported on {0} together with the k dual lines of the missing
directions v_1..v_k. The operator ∏_i (τ_{λ_i v_i} − 1) kills every such frequency. For every x and every
λ ∈ (F_q^*)^k this gives

  Σ_{I⊆[k]} (−1)^{k−|I|} w(x + Σ_{i∈I} λ_i v_i) = 0.

Take x_0 ∈ supp w. Then for each λ, some vertex with I ≠ ∅ lies in S. Vertices with |I| = 1 account for at
most k(C−1)(q−1)^{k−1} choices of λ. For |I| ≥ 2, two of the λ_i are determined by the point, giving at
most (2^k − k − 1)|S|(q−1)^{k−2}. ∎

**Tests** (`ridge.py`, `data/ridge.txt`).

* (a) On AG(2,p) the kernel dimension is 1 + k(p−1) in all 12 cases (p = 5, 7; d = 2, 3; k = 1..3).
* (b) For the sets at p = 11, 13 and 17 we tried k = 1..7 random missing directions, 30 trials each, with
  d = 2 and d = 3. No non-zero w supported on S_aff was found in any trial. This is consistent with
  Lemma R, which covers k ≤ 2, and suggests the lemma is far from sharp.
* **It must fail when d | q, and it does.** The Baer subplane at q = 9 with d = 3 has 9 of 10 directions
  pure (k = 1), against the bound 64 > 24. The Baer subplane at q = 25 with d = 5 has 25 of 26.

## 7. Census: do actual (1..C)-sets have pure directions? (data)

We report max |D| over all ℓ_∞ (`census_np.py`, `data/census_small.txt`, `data/census_more.txt`). The
column "BBM needs" is M + 2 for the best-scoring line. Convention: D ⊆ ℓ_∞ \ S_∞. If S_∞-directions are
counted with affine loads (as Theorem Q could allow), p = 13 has one (2,0)-pure direction and q = 27 has 2.

| plane | set | constant-load | best (d,r)-pure | BBM needs |
|---|---|---|---|---|
| q=9 | Baer (13, type (1,4)) | 6 = all | (3,1): **9** | 3 |
| q=25 | Baer (31, type (1,6)) | 20 = all | (5,1): **25** | 3 |
| q=9 | cap-4, 18 pts (repo data) | 0 | (3,1): 1 | 4 |
| q=27 | cap-4, 54 pts (W19 set) | 0 | (3,1): 1 | 10 |
| p=11 | cap-4, 21 pts | 0 | (2,1): 4, (3,1): 4 | 5, **4** |
| p=13 | cap-5, 32 pts | 0 | all 0 | — |
| p=17 | cap-5, 45 pts | 0 | (2,1): 1 | 14 |
| p=19 | cap-5, 48 pts | 0 | (2,1): 1 | 16 |
| p=29 | cap-6, 84 pts | 0 | all 0 | — |
| p=31 | cap-6, 88 pts | 0 | all 0 | — |
| p=37 | cap-6, 110 pts (d ≤ 3) | 0 | all 0 | — |
| p=41 | cap-5, 99 pts (sweep witness) | 0 | all 0 | — |

Only p = 11 reaches the Lemma 2 threshold, giving a single identity (e_3 ≡ 0) with no contradiction, and
the set exists. From p = 13 on, the hypothesis fails by a factor that grows like p.

Derived dual sets (`dual_census.py`, `data/dual_census.txt`): lines of load ≥ t, and lines of load ≡ 0 mod
2 or mod 3.

* At primes, purity reaches at most 4–6 directions. Part of it is mod-2 parity (the pencil identity
  Σ_{ℓ∋x} k(ℓ) = |S| + p·[x∈S] makes the number of odd-load lines through x ≡ |S| + [x∈S]), but not all:
  at p = 11, lines of load ≥ 4 (|T| = 21) give (3,1)-purity in 4 directions, and lines of load ≡ 0 mod 3
  (|T| = 28) give (3,0)-purity in 4.
* At q = 27, the same derived sets reach 19, 26 and 27 pure directions. For example the dual set of lines
  with load ≡ 0 mod 3 (|T| = 52) is (2,0)-pure in 26 dual directions through one point, with d = 2 coprime
  to 27. So purity at prime-power q is not only a d | q / Frobenius phenomenon.
* Size: Lemma 2 needs |T| < rp + d(p−1). The low-threshold dual sets (lines of load ≥ 2 or 3) have size
  Θ(p²) and are out of BBM range by size alone. The dual sets of load ≥ C or ≥ C−1 have size O(p)
  (|T| = 20 at p = 13, 21 at p = 11, 52–53 at p = 17, 19), and for them Lemma 2 is within range by size;
  there the reason for no contradiction is the small number (≤ 5) of pure directions.

## 8. The untried W6-arith-014 variant: "BBM formal roots on F_m = A_m B_m⁴" (solid reduction)

For a (0,1,4)-set, F_m = A·B⁴ where A covers the load-1 lines and B the load-4 lines. Mod 3 this is
F_m = (AB)·B³. Here AB = gcd(F_m, T^p − T) is the product over the lines of direction m that meet S. Its
cofactor E^c = ∏_{0-lines}(T − c) has no polynomial dependence on m, so step 2 of §1 cannot be applied
across directions.

Step 2 survives only on directions without 0-lines. There E^c = 1, F_m = (T^p − T)·B³, and these are
exactly the (3,1)-pure directions of §3. So the variant is Lemma 2 / Theorem Q with d = 3, r = 1,
M = (N − p)/3. It needs ≳ (N − p)/3 + 2 directions on one line that lie on no external line.

In characteristic 3 the cube is Frobenius-lacunary. This is why (1,4)- and (0,1,4)-structures live at
q = 3^h (W4-steiner T2, W7-014gen). At p ≠ 3 nothing forces such directions. No (0,1,4)-set exists at
p = 5, 7, 11 (W6-014), so there was nothing to test numerically.

## 9. Barrier statement and why the route stops

**B-BBM (heuristic barrier, at prime p, C < p; its components — Lemmas 1, 2, R and Theorems P, Q — are
solid).** Every identity produced by the
"Rédei + n-th power + degree-in-X" machinery is one of the following:

* (i) a global congruence, impossible by counting (Lemma 1), whatever the weights or derived (dual) set;
* (ii) an identity of degree < p in X about the power sums of order < p of the projections. These are the
  low moments Σ a^i b^j with i + j < p, and they are non-trivial only on a pure-direction set D with
  |D| ≥ M + 2 (Lemma 2). A contradiction-type conclusion (Theorems P and Q) needs
  |D| ≳ Cp/(C+1) + M. (By the r' refinement of §3, M can drop when no low-load line passes through D; the
  order-p requirement then still holds unless the directions are near-constant-load, a case Theorem Q
  covers.)

Lemma R caps |D| from above at p + 1 − Θ(log(p/C)). Nothing pushes it from below. On every set we tested,
|D| ≤ 4 at p = 11 and ≤ 1 for p ≥ 13 (0 for p ≥ 29), while the thresholds grow linearly in p.

* **Heuristic:** for a "random-like" cap-C set, a direction is pure with probability about
  (max_r Pr[load ≡ r mod d])^p, which is exponentially small. So E|D| → 0, which matches the data.
* **Use of primality:** at a prime the Frobenius step (the only mechanism *known to force* purity of the
  original set, as for the Baer subplanes at q = 9 and 25) is absent. At primes no purity beyond ≤ 5
  directions was observed. (Purity at prime powers is not only Frobenius: the q = 27 dual sets are pure
  with d = 2 ∤ 27.) Primality enters this route only negatively.
* **Centre of the window:** the large-N and small-N Rédei regimes (cofactor degree Cp − N < p or N − p < p)
  are the known 2/3-type barriers (BARRIERS_INDEX row 1, the 2/3 barrier; see also rows 3 and 6). At N ≈ 2p..(C−1)p both cofactors have
  degree ≥ p, and the formal-root identities exist only through purity.

**ROUTE TO PROOF: no.** BBM needs many pure directions, i.e. projections that are constant mod d on a
positive fraction of directions. At prime p, global purity is impossible by counting. Partial purity is
neither forced nor observed (0–1 directions for p ≥ 13 against a threshold of order p). Its consequences
(Theorems P and Q) only say that constant-load directions are rare, which holds for every known set.

**Novelty.** Lemma 2 (prime-p specialisation), Theorem P, Theorem Q, the Lemma R counting bound and the
purity census were not found in the repo or in the literature read (the ridge-sum decomposition itself is
classical). Lemma 1 is the classical Tallini Scafati counting and is the same as W28-p1-mod3stab Prop 1 /
W1-A05 Lemma 0 / W12-radon P3 (repo). Lemma 2 is the standard BBM
formal-root step, specialised to n coprime to p.

**Untried variants (cheapest first).**

1. A prime-specific (Rédei lacunary) sharpening of Theorem P for sets of size rp with constant-load
   directions, analogous to Lovász–Schrijver's (p+3)/2. It would only matter if constant-load directions
   were forced, and they are not.
2. Signed or rational weightings w supported on S with constant projections on |D| ≈ p/2 directions, using
   the Padé version of Lemma 2. Lemma R and the random-K data (0/1260 trials) suggest the space is {0}.
3. A sharp form of Lemma R, i.e. the minimum support of k-ridge sums with line-cap C. Random trials suggest
   the true threshold is |D| ≈ C rather than p − log p.

## 10. Reproduction

From this directory:

```
cd scripts
python3 lemma1_rank.py                              # §2 table (~1 min)
python3 formal_root.py 11 4 ../data/cap_q11_C4.txt 3 1 # §3
python3 redei_graph.py 13 ../data/redei_graph_p13.txt   # §3 control
python3 thmQ_check.py 11 4 ../data/cap_q11_C4.txt 3 1 10   # §5
python3 ridge.py                                    # §6 (~2 min)
python3 census_np.py 9 4 ../data/baer_q9.txt        # §7, likewise for the other sets
python3 dual_census.py 13 5 ../data/cap_q13_C5.txt  # §7 dual
./gen_sets.sh                                       # regenerates the local-search sets into data/regen/ (q=23, 25, 27 searches failed in 600 s)
```

* `plane.py` and `capsearch.py` are copies of the wave-31 directions helpers. They use the same point
  ordering as the W19 `gf.py`.
* The data come from several places:
  * `cap_q9_C4`, `cap_q11_C4`, `cap_q29_C6` and `cap_q31_C6` are from `2026-12-12_wave31_directions/data`.
  * `cap_q27_C4` is the W19 54-point set.
  * The p = 41 witness is read from `2026-12-11_sweep_p41_151/witnesses/p41_K5.txt` (`--coords`).
  * The remaining sets were generated here.

---

## TRIED_LOG entry draft

### W31-bbm-arcs — Ball–Blokhuis–Mazzocca formal roots / n-th powers for (1..C)-sets
- **Wave / dir:** wave 31, `2026-12-12_wave31_bbm_arcs/`
- **Direction:** NO (method obstruction)
- **Method & exact parameters:**
  - L1 (counting; repeat of W28-p1-mod3stab Prop 1 / W1-A05 Lemma 0 / W12-radon P3, classical Tallini Scafati): for gcd(d,q) = 1, weighted loads constant mod d force constant weights. So no load set with gcd(L−L) ≥ 2 exists at prime p. The same holds for weighted multisets and for derived dual line-sets (self-duality). Checked by rank mod d for q = 5, 7, 9, 11, 13, 25, 27 and d = 2, 3, 5, 7: dim 1 when d ∤ q; 55, 426, 541 when d | q.
  - L2: BBM formal-root propagation with n coprime to p. On a (d,r)-pure direction set D, e_j(X) ≡ 0 for M < j < min(|D|, p−1), M = (N−rp)/d. Verified at p = 11 (e_3 ≡ 0 at 12/12 points of ℓ∞, 11/11 off S∞) and on Rédei graphs at p = 13, 17.
  - Thm P (char p > C): if more than q−1−q/C directions are constant-load, then all are. (The Baer subplanes at q = 9, 25 have p ≤ C and are not tests; the degree step was checked on graphs of x^e at p = 11..19.)
  - Thm Q (prime p): Q_m = AΨ − dΨ'(T^p−T) has deg ≤ p+M−J−1 (bound attained at p = 11) and Q = −gΨ on F_p, which gives near-constancy only when J ≳ Cp/(C+1) + M.
  - Lemma R (Fourier ridge, gcd(d,q) = 1): at most p+1−Θ(log(p/C)) pure directions. Random-K test p = 11..17: 0/1260. Fails at q = 9 and 25 for d | q, as it must.
  - Purity census of cap-C sets: p = 11, 13, 17, 19, 29, 31, 37, 41 and q = 9, 25, 27, including dual sets.
- **Outcome:**
  - L1, L2, P, Q and R are solid (L1 not new).
  - Max pure directions: 4 at p = 11, ≤ 1 at p = 13..19, 0 at p = 29..41. BBM needs M+2 ≈ p/d (L2) or ≈ Cp/(C+1) (P, Q; ≥ 2p/3, 4p/5 to 6p/7 for the census sets).
  - The Baer subplanes at q = 9, 25 reach 9/10 and 25/26 directions through the Frobenius.
  - The W6-arith variant F_m = A B⁴ reduces exactly to L2 with d = 3, r = 1 (directions on no external line).
  - ROUTE: no.
- **Why it stopped:** heuristic barrier B-BBM (components solid). At prime p the n-th-power structure is either global, and killed by counting, or partial, and then needs order-p pure directions, which are neither forced nor observed (≤ 5 at primes, incl. dual sets). The Frobenius is the only mechanism known to force purity of the original set, and it needs d | q (purity at prime powers also occurs otherwise: q = 27 dual set, d = 2, 26 directions).
- **Untried variants:**
  - A Rédei-lacunary sharpening of Thm P for sets of size rp (analogue of Lovász–Schrijver (p+3)/2).
  - Padé (signed-weight) version of L2.
  - A sharp minimum support for k-ridge sums under a line-cap C (the data suggest a threshold near |D| ≈ C).
