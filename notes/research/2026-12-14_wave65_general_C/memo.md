# Wave 65 — general C through the tangent structure: what the tangent set can and cannot carry

Date: 2026-12-14. Branch `dev`. Labels: PROVED / SKETCH / HEURISTIC / NUMERICAL / FALSE / REPEAT.
Literature anchor (cite in any write-up): Asgarli–Ghioca–Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217.
External input (read-only, used as working hypotheses where stated): the external notes (research/alteration,
bf806bc): `deficit.md` (Theorem A), `square_cost.md`, `upper_repair.md` (4), `double_defects.md`, `sts_sign.md`.
Their central-case core was re-derived in `2026-12-14_wave64_review_central`.
Repo input: W14-tangents-identity, W30-stepanov (BARRIERS row "Stepanov / Frobenius–Euler"), W33-sdp-prime-axioms,
W37-recombine, W50-heavy-pencil-lemma, W52-bounded-tangent-lemma, W54-tangent-census, wave 64 memos.

Task: a proof strategy for every fixed C built on the tangent set T (lines of load 1) and on the prime-specific
tools F2 (lacunary interpolation with squared multiplicities; character sums with q = p), instead of grids or
reciprocal pairs.

Notation. S ⊂ PG(2,q), s = |S| = αq, load y_L = |S ∩ L| ∈ [1, C]. t_j = number of lines of load j, π_j = t_j/q²
(leading order), T = set of tangents, t1 = |T|. For a point X, τ(X) = number of tangents through X; τ_P for
P ∈ S. v_x ∈ F_q³ is a fixed lift of x ∈ S, a line is a vector L with ⟨L, v_x⟩ = 0 on its points. For a tangent
L with contact point P_L: c_L = ∏_{x ≠ P_L} ⟨L, v_x⟩ ≠ 0. q = p is prime only where stated.

## 0. Verdict

1. **The strategy does not produce growth in C. The function is f(p) = 4**: the inequalities derived or
   assembled here show c(PG(2,p)) ≥ 4 for p ≥ 5, which is the second-moment bound and uses neither tangents nor
   primality. For every C ≥ 5 and every α in [3/2, α₊(C)], α₊ = (C + √(C² − 4C))/2, there is a load profile
   that satisfies the incidence moments and every instance of deficit Theorem A (§4, LP-certified for C ≤ 12).
2. **What the tangent set carries, exactly (PROVED, every field, §2).** The first-order data of the dual Rédei
   polynomial are the values on F_q³ of a polynomial vector field of degree ≤ s − q, supported on the cone over
   T with value c_L·P_L. Consequences: a moment identity for the tangent data (Prop. 2.1) and a sharp
   Reed–Muller bound (Prop. 2.3): if m is the minimum load and (m+1)q − 1 ≤ s ≤ (m+2)q − 3, the number of
   m-secants is at least (m+2)q − s. This is linear in q, holds in every field, is attained at q = 5, 7, 8, 9,
   11, and is void for s ≥ (m+2)q − 1. For m = 1: nothing at all from α ≥ 3 on.
3. **Iterating S ↔ T does not stay in the class and gives no growth (§3).** T* (tangents as points of the dual
   plane) is uncapped and dense or empty; its second moment is fixed by (t1, Σ τ_P²). Minimality is free
   (every (1..C)-set contains a minimal one) but forces only t1 ≥ s. Minimal bounded-cap blocking sets with
   2–3 tangents per point exist at every size tested (pruning data, §3.3), and all stored prime witnesses
   have mean τ_P between 1.4 and 9.
4. **The potential / increment built on robust Ball (F2(i)) has a fixed range (§4).** Theorem A at level t
   constrains a profile only if Σ_L d_L(d_L + 1) < p², d_L = (t − y_L)₊, and only by an additive p/2 in the
   size. On every stored witness with p ≥ 47 the only applicable level is t = 2 (t = 3 at p = 139, 193, 401)
   and the conclusion is empty because α ≥ 5/2. The complement ("arc side") version of the same interpolation is
   weaker than the trivial arc bound (SKETCH).
5. **No inequality is close to tight at primes while violated in the models (§5).** The sharp statement
   (Prop. 2.3) is field-independent. Theorem A is slack by a factor ≥ 2 in E_t on all prime witnesses and is
   not violated by S_A(3^r) or by the binary family (it is inapplicable there). The corank statistic of
   Prop. 2.1 is 1 on S_A(9), S_A(27) and on the prime sets alike.
6. Barrier rows reached: "Stepanov / Frobenius–Euler" (wave 30), "Moment LP/SDP augmented by prime-only
   counting axioms" (wave 33), "no primality-using tool acts at |S| ≈ 2p..Cp" (wave 30 literature row),
   W14-tangents-identity (tangent data are an affine image of the load data). Odds in §9: < 1 %.

## 1. Set-up and two free reductions

**(R) Minimality (PROVED, REPEAT of W14-tangents-identity (R)).** A (1..C)-set contains a minimal blocking set,
which is again a (1..C)-set. So one may assume τ_P ≥ 1 for all P ∈ S, hence t1 ≥ s.

**(P) Pencil counts (PROVED, standard).** Σ_{L∋X}(y_L − 1) = s − q − 1 + q·1_S(X). Hence
τ(X) ≤ q + 1 − (s − q − 1 + q·1_S(X))/(C − 1). From below the count gives only τ_P ≥ q + 2 − s;
Blokhuis–Brouwer gives τ_P ≥ 2q + 1 − s at essential points. For s ≥ 2q + 1 no pointwise lower bound on τ
survives.

**(M) Moments (PROVED, standard).** Σ_L (y_L − 1)(C − y_L) ≥ 0 reads −s² + (Cq + C + 1)s − C(q² + q + 1) ≥ 0. For
C = 3 the discriminant is −3q² + 12q + 4 < 0 for q ≥ 5: no (1..3)-set in any plane of order ≥ 5. For C ≥ 5 the
admissible sizes are α₋ ≤ α ≤ α₊ with α± the roots of α² − Cα + C. For C = 4 only α = 2 + O(q^{-1/2}).
A profile with no tangents (support in [2, C]) is moment-feasible iff α² − (C+1)α + 2C ≤ 0, i.e. iff C ≥ 6
(C = 6: 3 ≤ α ≤ 4; C = 8: 2.44 ≤ α ≤ 6.56).

## 2. First-order Rédei data on the tangent set (PROVED, every q)

Let F(L) = ∏_{x∈S} ⟨L, v_x⟩, a form of degree s on the dual space. Write U_i = L_i^q − L_i.

**Lemma 2.0 (order-m expansion with degree control).** Every polynomial F has a unique expansion
F = Σ_β U^β F_β with F_β of degree < q in each variable, and deg F_β ≤ deg F − q|β|. If F vanishes to order
≥ m at every point of F_q³, then F_β = 0 for |β| < m, and at every L ∈ F_q³ the homogeneous part of order m of
ε ↦ F(L + ε) equals (−1)^m Σ_{|β|=m} ε^β F_β(L).

*Proof.* The expansion is the base-q expansion of exponents; the leading term of U_i is L_i^q, so the change
of basis is triangular and preserves total degree. Let k be the least |β| with F_β ≠ 0 and choose L with
F_β(L) ≠ 0 for some |β| = k (a reduced nonzero polynomial is a nonzero function). Since
U_i(L + ε) = ε_i^q − ε_i, the part of order k of F(L + ε) is (−1)^k Σ_{|β|=k} ε^β F_β(L) ≠ 0. So F vanishes to
order exactly k at L, and k ≥ m. The same computation gives the last claim. ∎

Let m ≥ 0 be the minimum load of S (m = 1 for a blocking set with a tangent). F vanishes to order y_L ≥ m at
L ≠ 0 and to order s at 0. For a line L of load y the part of order y of F(L + ε) is
c_L·∏_{x∈S∩L} ⟨ε, v_x⟩ with c_L = ∏_{x∉L} ⟨L, v_x⟩ ≠ 0. So for every fixed N ∈ F_q³ the function

    g_N(L) = Σ_{|β|=m} N^β F_β(L)  =  (−1)^m c_L ∏_{x∈S∩L} ⟨N, v_x⟩  if y_L = m,   0 if y_L > m       (2.1)

is a polynomial function of degree ≤ s − mq on F_q³. For m = 1 this is ∇F = −(F_1, F_2, F_3) on rational
points, i.e. **the vector field L ↦ c_L·P_L·1_T(L) has degree ≤ s − q.**

**Proposition 2.1 (moment identity for the tangent data; PROVED).** Let S be a blocking set with
s ≤ 3q − 2 and j = 3q − 2 − s. For every form μ of degree j on the dual space

    Σ_{L∈T} μ(L)·c_L·P_L = 0   in F_q³                                                    (2.2)

(one representative L per tangent). If s ≤ 2q − 1 the same holds with j' = 2q − 1 − s. More generally, with
minimum load m: Σ_{y_L = m} μ(L) c_L ∏_{x∈S∩L}⟨N, v_x⟩ = 0 for all N and all forms μ of degree j ≡ m − s
(mod q − 1) with 0 ≤ j ≤ 3q − 4 − (s − mq).

*Proof.* A polynomial of degree < 3(q − 1) sums to zero over F_q³. Apply this to μ·g_N, of degree
≤ j + s − mq ≤ 3q − 4. On the q − 1 multiples λL of one line the summand scales by λ^{j+s−m}, and
Σ_λ λ^{j+s−m} = −1 when (q − 1) | j + s − m. ∎

Reading. (2.2) says that the t1 vectors (μ(L)(P_L)_i)_{μ,i} ∈ F_q^T, of which at most (j+1)(j+3) are independent
modulo the trivial fields h(L)·L, admit a linear dependency with all coefficients c_L nonzero. It is a
consequence of blocking alone, valid for every blocking set and every q, and it is a non-trivial condition on
(T, contact map) only when t1 ≤ (3q − s)² − 1.

NUMERICAL (`scripts/gradient_identity.py`, `out/gradient_identity.jsonl`): (2.2) holds on all stored blocking
sets tested and fails on random non-blocking sets of the same size; corank = t1 − rank of the evaluation map.

| set | q | s | min load | t1 | j | (2.2) holds | rank | corank | corank if only h·L is orthogonal |
|---|---|---|---|---|---|---|---|---|---|
| q7_cap4 | 7 | 16 | 1 | 23 | 3 | yes | 22 | 1 | 1 |
| q7_s17 | 7 | 17 | 1 | 20 | 2 | yes | 15 | 5 | 5 |
| q11_cap4 (Klein) | 11 | 21 | 1 | 84 | 10 | yes | 83 | 1 | 1 |
| q11_cap4, j' = 0 | 11 | 21 | 1 | 84 | 0 | yes | 3 | 81 | 81 |
| q13_cap5 | 13 | 29 | 1 | 71 | 8 | yes | 70 | 1 | 1 |
| q17_cap5 | 17 | 44 | 1 | 92 | 5 | yes | 48 | 44 | 44 |
| q19_cap5 | 19 | 50 | 1 | 123 | 5 | yes | 48 | 75 | 75 |
| p31_K5 | 31 | 77 | 1 | 384 | 14 | yes | 255 | 129 | 129 |
| p41_K5 (symmetric) | 41 | 99 | 1 | 672 | 22 | yes | 566 | 106 | 97 |
| p47_cap6 | 47 | 129 | 1 | 696 | 10 | yes | 143 | 553 | 553 |
| S_A, q = 9 | 9 | 18 | 1 | 50 | 7 | yes | 49 | 1 | 1 |
| S_A, q = 27 | 27 | 54 | 1 | 470 | 25 | yes | 469 | 1 | 1 |
| random 29-set | 13 | 29 | 0 | 43 | 8 | **no** | 43 | 0 | — |
| random 77-set | 31 | 77 | 0 | 198 | 14 | **no** | 198 | 0 | — |

The corank is the forced value (1, or t1 − (j+1)(j+3) when that is larger) on every set except the symmetric
witness p41_K5 (9 extra relations). It is 1 on S_A(9) and S_A(27) as well: the statistic does not separate
characteristic 3 from primes.

**Proposition 2.3 (Reed–Muller bound for minimum-load lines; PROVED, every q; sharp).** Let m be the minimum
load of S, D = s − mq = a(q − 1) + b with 0 ≤ b < q − 1 and a ≤ 2. For a line N let T_N^{(m)} be the set of
m-secants none of whose m points of S lies on N. Then for every N

    |T_N^{(m)}| = 0   or   |T_N^{(m)}| ≥ (q − b)·q^{2−a}/(q − 1).                           (2.3)

In particular t_m ≥ (q − b)q^{2−a}/(q − 1) (take N through a point of an m-secant off S). Explicitly, for a
blocking set with a tangent (m = 1):
- s ≤ 2q − 2: t1 ≥ (2q − s)q²/(q − 1);
- 2q − 1 ≤ s ≤ 3q − 3: t1 ≥ ⌈(3q − 1 − s)q/(q − 1)⌉, which is 3q − s for s ≥ 2q + 1;
- s ≥ 3q − 2: t1 ≥ 2 if s = 3q − 2, and nothing beyond t1 ≥ 1 after that.

*Proof.* g_N in (2.1) is a function of degree ≤ D with support the cone over T_N^{(m)}, of size
(q − 1)|T_N^{(m)}|. A nonzero function F_q³ → F_q of degree ≤ a(q − 1) + b has at least (q − b)q^{2−a} nonzero
values (minimum distance of generalised Reed–Muller codes, Kasami–Lin–Peterson 1968). ∎

Remarks.
- a = 0 (α < m + 1): (2.3) is asymptotically the first-moment bound t_m ≥ (m + 1)(q² + q + 1) − s(q + 1). No gain.
- a = 1 (m + 1 ≤ α < m + 2): the first moment gives nothing and (2.3) gives a linear bound. For m = 0 it is
  the classical fact that a non-blocking set of q + 1 + k points misses at least q − k − 1 lines.
- For m = 1, s < 2q, Blokhuis–Brouwer (τ_P ≥ 2q + 1 − s at essential points) is pointwise and usually stronger;
  (2.3) needs no minimality.
- For 2 ≤ α < 5/2 at a prime, deficit (2) gives the quadratic bound t1/p² ≥ (8/25)(5/2 − α)² − o(1), which
  dominates (2.3) asymptotically. (2.3) is what remains for 5/2 ≤ α < 3, and it is sharp there.

NUMERICAL (`scripts/few_tangents_search.py`, annealing over m-fold blocking s-sets minimising the number of
m-secants; `out/few_tangents_search.jsonl`): no violation in 25 runs (m = 0, 1, 2, 3; q = 5, 7, 8, 9, 11). The
off-N bound is attained in every run with s − mq ≥ q (21 runs); for m = 0, 1 the total count t_m itself
attains it.

| q | m | s | bound (2.3) | least positive off-N count seen | least t_m seen | violations |
|---|---|---|---|---|---|---|
| 7 | 1 | 10 | 33 | 35 | 41 | 0 |
| 7 | 1 | 12 | 17 | 21 | 27 | 0 |
| 7 | 1 | 13 | 9 | 14 | 20 | 0 |
| 7 | 1 | 15 | 6 | 6 | 6 | 0 |
| 7 | 1 | 17 | 4 | 4 | 4 | 0 |
| 7 | 1 | 18 | 3 | 3 | 3 | 0 |
| 7 | 1 | 19 | 2 | 2 | 2 | 0 |
| 9 | 1 | 21 | 6 | 6 | 6 | 0 |
| 9 | 1 | 22 | 5 | 5 | 5 | 0 |
| 9 | 1 | 24 | 3 | 3 | 3 | 0 |
| 11 | 1 | 20 | 25 | 33 | 43 | 0 |
| 11 | 1 | 27 | 6 | 6 | 6 | 0 |
| 11 | 1 | 29 | 4 | 4 | 4 | 0 |
| 11 | 1 | 30 | 3 | 3 | 3 | 0 |
| 8 | 1 | 20 | 4 | 4 | 4 | 0 |
| 7 | 2 | 21 | 7 | 7 | 18 | 0 |
| 7 | 2 | 23 | 5 | 5 | 12 | 0 |
| 7 | 2 | 25 | 3 | 3 | 6 | 0 |
| 7 | 2 | 26 | 2 | 2 | 3 | 0 |
| 9 | 2 | 30 | 6 | 6 | 15 | 0 |
| 5 | 2 | 16 | 4 | 4 | 9 | 0 |
| 5 | 2 | 18 | 2 | 2 | 3 | 0 |
| 5 | 3 | 22 | 3 | 3 | 7 | 0 |
| 7 | 0 | 9 | 5 | 5 | 5 | 0 |
| 7 | 0 | 12 | 2 | 2 | 2 | 0 |

**Corollary 2.4 (range of first-order data; PROVED).** For a blocking set with minimum load 1 the only
constraint that the degree of ∇F puts on the tangent data is that L ↦ c_L P_L 1_T(L) has reduced degree
≤ s − q. For s ≥ 4q − 3 every function F_q³ → F_q³ has this property; for s ≥ 3q − 1 there is no identity of
type (2.2). The same holds one level up for Hasse derivatives of order y_L on lines of load y_L > m: they are
not controlled by Lemma 2.0 (only the order-m layer is).

This is the tangent-set instance of the BARRIERS row "Stepanov / Frobenius–Euler" (order-n_L derivatives are
the only non-weight-linear data; "upper Rédei range empty in the window"). Not found in TRIED_LOG / literature
read: Prop. 2.1 in this form, Prop. 2.3 with its sharpness check, Lemma 2.0's order-m reading. All are
elementary and field-independent, so they cannot contribute to a NO proof by themselves.

## 3. The dual tangent set and the iteration S ↔ T

### 3.1 Identities (PROVED)

T* ⊂ PG(2,q)* has t1 points. Its loads on dual lines are τ(X).
- The s dual lines P* (P ∈ S) partition T*: each tangent has exactly one contact point. Σ_{P∈S} τ_P = t1.
- Σ_{X∉S} τ(X) = q·t1 and Σ_{X∉S} τ(X)(τ(X) − 1) = t1(t1 − 1) − Σ_{P∈S} τ_P(τ_P − 1).
- If S is minimal, choosing one tangent ℓ_P per point gives a strong representative system {(P, ℓ_P)} of
  size s (P ∈ ℓ_{P'} iff P = P'); the s points ℓ_P* of the dual plane have the s lines P* as tangents.

So the mean and variance of τ over exterior points are functions of (t1, Σ τ_P²): the "dispersion" column of
§5 measures only how the tangents are distributed over the points of S.

### 3.2 Why the iteration does not start

"Iterating" needs T* (or a subset) to be again a blocking set with bounded loads in the dual plane.
- **T* is not capped.** On witnesses max τ(X) is 5–50 and grows with p; on S_A(3^r) it is ≈ 2q/3 on
  almost every exterior point. A bounded cap on T* would force t1 = O(q).
- **T* may be empty or tiny.** The binary family has t1 = 2 at q = 32 and 128 (§5): it is a 2-fold blocking
  set up to two lines. For C ≥ 6 the moments allow t1 = 0 (§1 (M)).
- **T* blocks the dual plane iff no point is tangent-free.** This holds on every stored prime witness
  (z0 = 0, §5) but is not forced for s ≥ 2q + 2 (W34-c1 studies tangent-free points).
- **A sparse sub-selection (one tangent per point, §3.1) is a set of s points with s tangents**, i.e. the
  same kind of object without the blocking property: its expected number of missed dual lines is of order
  e^{−α}q². No inequality relates its cap to C.
There is no monotone quantity: t1(S) can be anything between s and (2/3 + o(1))q² for minimal sets
(§3.3 and S_A), and Prop. 2.3 is the only lower bound that survives α ≥ 5/2.

### 3.3 Minimality does not force a positive tangent density (NUMERICAL)

`scripts/prune_minimal.py` prunes a blocking set to a minimal one ("x2" = union of the set with a random
projective image of itself, i.e. a nearly 2-fold blocking set, before pruning). Output `out/prune_minimal.jsonl`.

| input | q | rule | s before | cap before | t1 before | s after | α after | cap after | t1 after | t1/q² | t1/s | τ_P range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| binary family | 32 | random | 157 | 10 | 2 | 104 | 3.25 | 9 | 232 | 0.227 | 2.23 | 1..5 |
| binary family | 32 | greedy | 157 | 10 | 2 | 105 | 3.28 | 10 | 222 | 0.217 | 2.11 | 1..4 |
| binary family | 128 | greedy | 637 | 10 | 2 | 537 | 4.20 | 10 | 1607 | 0.098 | 2.99 | 1..7 |
| p59_C7 | 59 | greedy | 208 | 7 | 522 | 203 | 3.44 | 7 | 560 | 0.161 | 2.76 | 1..7 |
| p59_C7 x2 | 59 | random | 399 | 14 | 2 | 202 | 3.42 | 10 | 515 | 0.148 | 2.55 | 1..7 |
| p59_C7 x2 | 59 | greedy | 399 | 14 | 2 | 195 | 3.31 | 10 | 474 | 0.136 | 2.43 | 1..6 |
| p103_C8 | 103 | greedy | 392 | 8 | 1166 | 384 | 3.73 | 8 | 1251 | 0.118 | 3.26 | 1..9 |
| p103_C8 x2 | 103 | greedy | 764 | 16 | 4 | 373 | 3.62 | 13 | 1077 | 0.102 | 2.89 | 1..9 |

Reading. Minimal blocking sets of bounded cap with 2–3 tangents per point, hence t1 ≈ 3s = O(q), are what
pruning produces, in characteristic 2 and at primes alike. In the regime where witnesses exist (C ≈ ln p,
α ≈ C/2) the tangent density is π_1 ≈ e^{−α}·O(α) and τ_P = O(1) (HEURISTIC, consistent with §5). A tangent-based argument for fixed C
therefore has to work with O(1) tangents per point; statements that need Θ(p²) tangents (deficit (2), the
character-sum bounds of double_defects §1 / square_cost) are confined to α < 5/2 or to the C = 4 centre.
(Side remark, YES direction, characteristic 2 only: the pruned binary set at q = 32 is a minimal (1..9)-set
with 104 points. Not pursued.)

## 4. Potential / increment arguments on robust Ball (F2(i))

### 4.1 The family NC_t and its range (PROVED given deficit Theorem A; LP NUMERICAL)

deficit Theorem A (re-derived in wave 64): for every t, with E_t² = Σ_L d_L(d_L + 1)/p², d_L = (t − y_L)₊,

    NC_t:   E_t ≥ min(1, (2t/(2t+1))(t + 1/2 − α)₊) − o(1).

At leading order a profile π on {1..C} satisfies Σπ = 1, Σ yπ_y = α, Σ y(y−1)π_y = α², and
NC_t: Σ_{y<t} π_y (t−y)(t−y+1) ≥ min(1, ·)². `scripts/profile_lp.py` (grid step 0.01 in α, HiGHS):

| C | α-range, moments | α-range, moments + NC_1..NC_{C+1} | α-range where π_1 = 0 is allowed | min π_1 (at α) |
|---|---|---|---|---|
| 4 | {2} | {2} | — | 2/3 |
| 5 | [1.39, 3.61] | [1.50, 3.61] | — | 0.25 (3.0) |
| 6 | [1.27, 4.73] | [1.50, 4.73] | [3.00, 4.00] | 0 |
| 7 | [1.21, 5.79] | [1.50, 5.79] | [2.59, 5.41] | 0 |
| 8 | [1.18, 6.82] | [1.50, 6.82] | [2.50, 6.56] | 0 |
| 9 | [1.15, 7.85] | [1.50, 7.85] | [2.50, 7.64] | 0 |
| 10 | [1.13, 8.87] | [1.50, 8.87] | [2.50, 8.70] | 0 |
| 12 | [1.11, 10.89] | [1.50, 10.89] | [2.50, 10.77] | 0 |

So the whole family NC_t removes exactly α < 3/2 (Blokhuis) from the moment range, and, for C ≥ 8, the
tangent-free profiles with α < 5/2 (the "separation from the moments" example of deficit.md). **For every
C ≥ 5 the allowed set of profiles is non-empty for every α ∈ [3/2, α₊]. Hence f(p) = 4.** The same holds on a
coarser grid (step 0.05) for C = 13, 16, …, 40, 60, 100.

Why NC_t is weak in the bulk (PROVED, one line each).
- NC_t is non-trivial only when E_t < 1, i.e. Σ_L d_L(d_L+1) < p²: the auxiliary polynomial must have degree
  < p. A Poisson-like profile of mean α has E_t ≥ 1 from t ≈ α − 1 on (table below), and the t with E_t < 1
  have t + 1/2 < α, where the right side is 0.
- When t ≥ α + 1/2, Jensen on the first moment already gives E_t² ≥ (t − α)(t − α + 1), which exceeds the
  right side of NC_t unless (t − α)(t − α + 1) < (2t + 1)/8 roughly. NC_t beats the moments only in the
  window t − 1/2 < α < t + 1/2 with almost no mass below t.
- The conclusion of NC_t is an additive p/2 (Ball) on top of the trivial tp. It never compares sizes that
  differ by a multiplicative constant, which is what a cap argument needs.

Exponentially tilted Poisson profiles fitted to both moments (`out/profile_lp.json`): left side of NC_t
(right side in brackets).

| C | α | π_1 | t = 2 | t = 3 | t = 4 | t = 5 | t = 6 |
|---|---|---|---|---|---|---|---|
| 5 | 2.5 | 0.418 | 0.84 (0) | 2.85 (0.73) | 6.25 (1) | 11.3 (1) | 18.3 (1) |
| 7 | 3.5 | 0.168 | 0.34 (0) | 1.40 (0) | 3.55 (0.79) | 7.08 (1) | 12.3 (1) |
| 9 | 4.2 | 0.084 | 0.17 (0) | 0.80 (0) | 2.24 (0.07) | 4.87 (1) | 8.98 (1) |
| 12 | 6.0 | 0.018 | 0.04 (0) | 0.21 (0) | 0.70 (0) | 1.78 (0) | 3.74 (0.21) |

### 4.2 The increment scheme and where it stalls

Scheme: S_1 = S; S_{t+1} = S_t plus a cheapest multiset Y_t raising every line to weight t + 1 (for t = 1: a
tangent cover; cost κ_t = |Y_t|). Robust Ball (upper_repair (4)) bounds the total added weight β_t·p needed to
reach weight t on all but o(p²) lines from below: β_t ≥ min(t + 1 − α, t(t + 1/2 − α)/(t − 1)) − o(1); in the
simplest form |S_t| ≥ (t + 1/2)(p + 1). A contradiction would need an *upper* bound on the repair costs from
the cap. There is none: the cap bounds how many lines a point can repair from above
(τ(X) ≤ p + 1 − (s − p − 1)/(C − 1)), which is a lower bound on κ. NUMERICAL (§5): greedy tangent covers of
the witnesses have κ_1 ≈ 0.9p..1.4p, against the counting lower bound t1/max τ ≈ 0.3p..0.8p and the Ball lower
bound 0 (α ≥ 5/2). After one step |S_2| ≈ (α + 1.1)p against 5p/2: slack ≥ 2p for the witnesses with p ≥ 59,
growing with t. The scheme proves κ-lower bounds that witnesses
satisfy with a factor to spare, and it has no mechanism that sees C beyond t ≤ C.

Limit in C: none of these statements changes between C = 8 and C = ln p. The required breakdown at C ≈ ln p is
automatic because nothing is excluded.

### 4.3 The complement (arc-side) interpolation (SKETCH; dead)

In the dual affine chart of a point Q ∉ S, R^c = ∏_{x∉S}(T + a_xM − b_x) vanishes to order p − y_L ≥ p − C on
the grid, so R^c = Q^c(T, M, U_T, U_M) with directional degree p − c₀ and base degree
k^c = c₀p − s' + e after correcting the lines of load > c₀ by an auxiliary polynomial of degree e. The
resultant step gives base degree ≥ p/2 − o(1) for each non-invariant factor (the directional degree is ≈ p, so
the deficit term e_R/(2r) is negligible); invariant factors are pencils, i.e. lines meeting S only on the line
at infinity. Outcome: s ≤ (c₀ − 1/2)p + e + O(C) unless ≈ p − c₀ tangents have their contact points on one
line through Q. With c₀ = C, e = 0 this is s ≤ (C − 1/2)p + O(C), weaker than the trivial (C − 1)(p + 1) + 1:
the chart forgets that every line through Q is blocked. Combining both sides through the product identity
G_S·G_{S^c} = norm form in (U, V) gives, on the curves aV = cU of irrational slope, only that the two
divisors add up to a constant multiple of the grid, which is the pointwise statement that the loads of S and
of its complement on a line add up to the number of points of the line.
REPEAT in substance of W30-stepanov ("upper Rédei range empty in the window").

## 5. Numbers on stored witnesses and on the models (NUMERICAL)

`scripts/tangent_stats.py`, `run_stats.sh`, output `out/tangent_stats.jsonl`. E_t and its right side are those
of NC_t; "cap bound" is the pencil bound of §1 (P) on τ(X), X ∉ S; "disp." is variance/mean of τ over X ∉ S;
cover = tangent cover (points meeting every tangent): counting lower bound ⌈t1/max τ⌉, Ball lower bound
⌈5(q+1)/2⌉ − s, greedy upper bound. Witness files: `results/`, `2026-12-10_wave4_upper_sweep`,
`2026-12-11_sweep_p41_151`, `2026-12-13_wave52_asymmetric_witnesses`, `2026-12-12_wave24_kcensus`,
`2026-12-12_wave25_structure`.

| set | q | s | α | cap | t1/q² | t1/s | τ_P min/mean/max | non-ess. pts | τ(X), X∉S: min/mean/max | z0 | cap bound | disp. | cover: count / Ball / greedy | E_2 (rhs) | E_3 (rhs) | first t with E_t ≥ 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q7_cap4 | 7 | 16 | 2.29 | 4 | 0.469 | 1.4 | 1/1.44/2 | 0 | 3/3.93/5 | 0 | 5 | 0.129 | 5 / 4 / 6 | 0.969 (0.171) | 1.784 (1.0) | 3 |
| q11_cap4 (Klein) | 11 | 21 | 1.91 | 4 | 0.694 | 4.0 | 4/4.0/4 | 0 | 8/8.25/9 | 0 | 9 | 0.023 | 10 / 9 / 15 | 1.178 (0.473) | 2.041 (1.0) | 2 |
| q13_cap5 | 13 | 29 | 2.23 | 5 | 0.420 | 2.4 | 0/2.45/5 | 1 | 2/5.99/9 | 0 | 10 | 0.242 | 8 / 6 / 14 | 0.917 (0.215) | 1.778 (1.0) | 3 |
| q17_cap5 | 17 | 44 | 2.59 | 5 | 0.318 | 2.1 | 0/2.09/5 | 4 | 2/5.95/10 | 0 | 11 | 0.299 | 10 / 1 / 17 | 0.798 (0) | 1.578 (0.782) | 3 |
| q19_cap5 | 19 | 50 | 2.63 | 5 | 0.341 | 2.5 | 1/2.46/4 | 0 | 3/7.06/11 | 0 | 12 | 0.268 | 12 / 0 / 21 | 0.825 (0) | 1.572 (0.744) | 3 |
| p31_K5 | 31 | 77 | 2.48 | 5 | 0.400 | 5.0 | 3/4.99/8 | 0 | 10/13.0/17 | 0 | 20 | 0.216 | 23 / 3 / 42 | 0.894 (0.013) | 1.657 (0.871) | 3 |
| p41_K5 | 41 | 99 | 2.41 | 5 | 0.400 | 6.8 | 6/6.79/16 | 0 | 12/16.97/21 | 0 | 27 | 0.249 | 32 / 6 / 53 | 0.894 (0.068) | 1.691 (0.93) | 3 |
| p47_cap6 | 47 | 129 | 2.74 | 6 | 0.315 | 5.4 | 2/5.4/12 | 0 | 10/15.37/23 | 0 | 31 | 0.308 | 31 / 0 / 64 | 0.794 (0) | 1.51 (0.647) | 3 |
| p59_C7 | 59 | 208 | 3.53 | 7 | 0.150 | 2.5 | 0/2.51/6 | 6 | 2/9.24/18 | 0 | 35 | 0.552 | 29 / 0 / 62 | 0.548 (0) | 1.137 (0) | 3 |
| p67_cap6 | 67 | 217 | 3.24 | 6 | 0.193 | 4.0 | 4/4.0/4 | 0 | 9/13.4/17 | 0 | 38 | 0.496 | 52 / 0 / 86 | 0.622 (0) | 1.319 (0.224) | 3 |
| p71_C7 | 71 | 249 | 3.51 | 7 | 0.154 | 3.1 | 0/3.12/7 | 8 | 2/11.34/20 | 0 | 42 | 0.548 | 39 / 0 / 81 | 0.555 (0) | 1.148 (0) | 3 |
| p79_cap6 | 79 | 301 | 3.81 | 6 | 0.193 | 4.0 | 4/4.0/4 | 0 | 9/15.8/22 | 0 | 35 | 0.39 | 55 / 0 / 98 | 0.621 (0) | 1.203 (0) | 3 |
| p103_C8 | 103 | 392 | 3.81 | 8 | 0.110 | 3.0 | 0/2.97/9 | 8 | 2/11.64/23 | 0 | 62 | 0.647 | 51 / 0 / 115 | 0.469 (0) | 1.01 (0) | 3 |
| p139_C9 | 139 | 589 | 4.24 | 9 | 0.078 | 2.6 | 0/2.56/8 | 33 | 1/11.11/23 | 0 | 83 | 0.717 | 66 / 0 / 147 | 0.395 (0) | 0.86 (0) | 4 |
| p151_K8 | 151 | 602 | 3.99 | 8 | 0.118 | 4.5 | 1/4.49/5 | 0 | 2/18.25/28 | 0 | 87 | 0.609 | 97 / 0 / 196 | 0.487 (0) | 1.0 (0) | 3 |
| p193_K8 | 193 | 770 | 3.99 | 8 | 0.095 | 4.6 | 1/4.57/65 | 0 | 2/18.54/30 | 0 | 111 | 0.682 | 55 / 0 / 252 | 0.435 (0) | 0.945 (0) | 4 |
| p401_K9 | 401 | 1603 | 4.00 | 9 | 0.091 | 9.1 | 0/9.11/200 | 2 | 25/36.68/50 | 0 | 251 | 0.697 | 73 / 0 / – | 0.426 (0) | 0.95 (0) | 4 |
| S_A, q = 9 | 9 | 18 | 2.00 | 4 | 0.617 | 2.8 | 1/2.78/3 | 0 | 2/6.16/7 | 0 | 7 | 0.067 | 8 / 7 / 11 | 1.111 (0.4) | 1.981 (1.0) | 2 |
| S_A, q = 27 | 27 | 54 | 2.00 | 4 | 0.645 | 8.7 | 1/8.7/9 | 0 | 2/18.05/19 | 0 | 19 | 0.024 | 25 / 16 / 42 | 1.136 (0.4) | 1.986 (1.0) | 2 |
| S_A, q = 81 | 81 | 162 | 2.00 | 4 | 0.659 | 26.7 | 1/26.68/27 | 0 | 2/54.02/55 | 0 | 55 | 0.008 | 79 / 43 / 82 | 1.148 (0.4) | 1.994 (1.0) | 2 |
| binary family | 32 | 157 | 4.91 | 10 | 0.002 | 0.01 | 0/0.01/1 | 155 | 0/0.07/2 | 837 | 19 | 0.96 | 1 / 0 / 1 | 0.062 (0) | 0.787 (0) | 4 |
| binary family | 128 | 637 | 4.98 | 10 | 0.0001 | 0.003 | 0/0.0/1 | 635 | 0/0.02/2 | 15621 | 72 | 0.992 | 1 / 0 / 1 | 0.016 (0) | 0.788 (0) | 4 |
| random 208-set | 59 | 208 | 3.53 | 11 | 0.097 | 1.6 | 0/1.62/5 | 45 | 0/5.95/15 | 3 | 45 | 0.704 | 23 / 0 / 48 | 0.6 (0) | 1.13 (0) | 3 |
| random 392-set | 103 | 392 | 3.81 | 13 | 0.079 | 2.1 | 0/2.13/6 | 47 | 1/8.34/19 | 0 | 80 | 0.744 | 44 / 0 / 96 | 0.541 (0) | 1.034 (0) | 3 |

Reading.
- **Theorem A.** Applicable (e < q − max(C, t)) only at t = 2 for 47 ≤ p ≤ 151 and at t = 2, 3 for p = 139,
  193, 401; never for p ≤ 41. Where applicable its right side is 0 because α ≥ 5/2 (resp. 7/2). Where its right
  side is positive (α < 5/2: Klein, q7, q13, p31, p41) the left side exceeds it by a factor 2.5–70 in E_2. On
  the applicable rows the finite form (3) holds with slack ≥ 57 (≥ 1.2p). The models do not violate it either:
  S_A has E_2 ≈ 1.14 > 1 (inapplicable), the binary family has E_2 ≈ 0 with α ≈ 4.9 (right side 0).
- **Prime witnesses are barely minimal**: mean τ_P between 1.4 and 6.8 (9.1 at p = 401, carried by two
  symmetric points with 200 tangents), 0–33 non-essential points, t1/s = O(1). S_A(3^r) has τ_P ≈ q/3. The
  binary family is 2-fold up to 2 lines (t1 = 2; 155 of 157, resp. 635 of 637, points are non-essential).
- **Every exterior point of every prime witness lies on a tangent** (z0 = 0); the binary family has 837 and
  15621 tangent-free exterior points. Max τ(X) is at the pencil bound for p ≤ 13 and falls to a fifth of it
  at p = 401.
- **Dispersion.** S_A: 0.008–0.07 (τ takes three values); Klein set: 0.023; prime witnesses: 0.13–0.72,
  increasing towards the random value (0.70–0.74) as p grows. By §3.1 this is a function of (t1, Σ τ_P²), i.e.
  of how concentrated the tangents are on the points of S. It separates S_A from the witnesses for the same
  reason the load profile does (π_1 = 2/3 at α = 2), and it does not separate witnesses from random sets.
- **Tangent covers** cost ≈ 1.0p–1.3p by greedy; the Ball bound is 0 on all witnesses with p ≥ 19.

Answer to the sanity question: no derived inequality is close to tight at primes and violated in the models.
The only sharp one (Prop. 2.3) is field-independent and concerns O(q) tangents.

## 6. Other general-C ideas examined

| idea | step that would use primality | outcome |
|---|---|---|
| Integer lift of a balanced weight (generalising sts_sign): σ: S → Z, B_σ(L) = Σ_x σ_x χ(⟨L, v_x⟩), χ quadratic, p odd. If on every line through z the weighted signs cancel, for more than (p−1)/2 centres z, then Σ_x σ_x ⟨L, v_x⟩^{(p−1)/2} ≡ 0, so p | B_σ(L) for all L, and Σ_L B_σ² = p²Σσ_x² forces B_σ(L) = 0 off ≤ Σσ_x² lines | a form of degree (p−1)/2 vanishing on > (p−1)/2 lines is 0; integer sum of ±1 determined mod p (false for q = p^r) | PROVED as stated (same proof as sts_sign §2–3). The hypothesis needs centres z with no line through z carrying a single weighted point: z ∈ S without 2-secants, or z ∉ S without tangents. On every prime witness z0 = 0 and every point of S has 2-secants. A (1..C)-set supplies no σ. Dead; not a repeat of sts_sign only in the weights. |
| Use Prop. 2.1 as a rank condition: t1 ≥ (3p − s)² unless extra tangent-orthogonal fields exist | none (field-independent) | FALSE as an inequality: the kernel is large for dimension reasons whenever t1 < (3q − s)² − 1; the identity is exactly one dependency (§2 table). |
| Tangent cover + Ball (S + Y is 2-fold) | Ball / robust Ball | REPEAT of upper_repair (4); empty for α ≥ 5/2 (§4.2). |
| Mirror Theorem A on the complement, and the product identity with the norm form | lacunary step | SKETCH, weaker than the trivial arc bound (§4.3). |
| Pass to a minimal subset and argue on τ_P ≥ 1 | — | minimal sets with τ_P = O(1) exist at primes (§3.3); only t1 ≥ s. |
| T* as a blocking set of the dual plane with the partition into s collinear classes | — | uncapped; a minimal blocking subset of T* has no relation to C (§3.2). |
| Affine version: tangent at infinity, S∖P as union of ≤ C − 1 partial graphs with all slopes surjective | Rédei / lacunary in the slope variable | degree s − 1 − p ≥ p in the window: REPEAT of W14 (Rédei with ℓ∞ tangent), W8-redei, W61-redei-bounded-loads. |

## 7. Characteristic check ("which step fails at q = 27")

No NO argument is proposed, so there is nothing that must fail. For the record:
- Lemma 2.0, Prop. 2.1, Prop. 2.3, §3.1: valid for every q; verified at q = 8, 9, 27.
- NC_t (deficit Theorem A): prime field needed ("X-degree < p dividing its X-derivative"); false over F_{p²}
  (Baer subplanes, wave 64 review). At q = 27 it is not violated by S_A because E_2 > 1.
- The integer-lift row of §6: needs q = p (integer sums of character values are determined mod p only).

## 8. What is PROVED, what failed

PROVED (elementary; numerically tested):
- Lemma 2.0; identity (2.1); Prop. 2.1; Prop. 2.3 (sharp at q = 5, 7, 8, 9, 11); Corollary 2.4.
- §3.1 identities; §1 (R), (P), (M) (standard / REPEAT).
- §4.1: for every C ≥ 5 and every α ∈ [3/2, α₊(C)] the constraints "moments + NC_t for all t" are feasible:
  NUMERICAL (LP) on the grid of step 0.01 for C ≤ 12 and of step 0.05 for C = 13, 16, …, 40, 60, 100
  (`out/profile_lp.json`, key `large_C`: no infeasible grid point). For all C it is a SKETCH: a moment-feasible
  profile with π_1·t(t − 1) ≥ 1 for all t > α − 1/2, t ≥ 3, and 2π_1 ≥ (16/25)(5/2 − α)₊² satisfies every NC_t.
- §6 row 1 (integer lift) as a conditional statement.

SKETCH: §4.3.

NUMERICAL: all tables.

FAILED:
- (1) T as a set with strong intersection constraints: T* is uncapped, possibly empty, and its second moment is
  determined by (t1, Σ τ_P²). The only constraints beyond counting are Prop. 2.1 / 2.3, linear in q and
  field-independent.
- (1) Iteration S ↔ T: does not stay in the class; no monotone quantity.
- (2) Potential / increment on F2(i): range limited to E_t < 1; conclusion additive p/2; allows every C ≥ 5.
- (3) No inequality tight at primes and violated in the models.

**f(p).** The method shows c(PG(2,p)) ≥ 4 for p ≥ 5 and nothing more; this is §1 (M) alone.

## 9. Best next step, and odds

- **Do not continue the tangent line for general C.** Its information content is now delimited: O(q)
  field-independent constraints from first-order Rédei data (sharp), plus robust Ball in the range E_t < 1.
- If a use is wanted for Prop. 2.3: it is a clean stability statement ("an m-fold blocking set of size
  < (m+2)q has no or at least (m+2)q − s lines of load m"), probably folklore; a literature check
  (Blokhuis–Brouwer, Ball's multiple blocking sets, Csajbók–Héger double blocking sets) would settle whether it
  is worth a remark in the torus note or the paper. It does not bear on #1159.
- The one structural observation with possible follow-up: **prime witnesses and pruned sets live at
  τ_P = O(1)**. A NO argument for fixed C may assume S minimal, so it may assume a strong representative system
  of size s inside (S, T). The untested question is whether bounded cap forces Σ_P τ_P = t1 ≥ ω(p) for minimal
  sets when C is fixed (for C ≤ 5 the moments force t1 ≥ p²/4; for C ≥ 6 nothing is known beyond t1 ≥ s). A
  proof of t1 = Θ(p²) for minimal (1..C)-sets would put every fixed C in the range of the character-sum tools
  of double_defects §1 / square_cost Result 2. I see no mechanism; pruning data at C ≈ ln p cannot test it.
  This is again an instance of "bounded loads ⇒ structure".
- The selected line from wave 63 (nocubic4-xprojection) is unchanged.

Odds:
- that the tangent structure plus F2(i) yields c(p) → ∞: < 1 %;
- that "minimal (1..C)-sets have t1 = Θ_C(p²)" is true: about 50 %; that it is provable with tools in the
  repo: < 3 %; that it would then close general C: < 5 % (it only opens the central-type chain, which is not
  closed for C = 4);
- that Prop. 2.3 is not already in the literature in this generality: about 40 %.

## 10. TRIED_LOG rows (proposed)

- W65-tangent-field — first-order dual Rédei data on tangents, general C — PROVED, field-independent:
  L ↦ c_L P_L 1_T(L) has degree ≤ s − q (order-m layer in general, Lemma 2.0); moment identity (2.2) for
  s ≤ 3q − 2 (exactly one full-support dependency; corank 1 on S_A(9), S_A(27) and on prime sets); sharp
  Reed–Muller bound: minimum-load lines number 0-or-≥ (m+2)q − s for (m+1)q − 1 ≤ s ≤ (m+2)q − 3, attained at
  q = 5..11; void for s ≥ (m+2)q − 1. Tangent instance of the W30-stepanov barrier. No route.
- W65-tangent-iteration — dual tangent set T* and S ↔ T iteration — NO-GO: T* uncapped, second moment fixed
  by (t1, Σ τ_P²); minimality gives only t1 ≥ s; pruned minimal bounded-cap sets have 2–3 tangents per point
  (binary family q = 32, 128; doubled prime witnesses p = 59, 103); prime witnesses have mean τ_P 1.4–9 and no
  tangent-free exterior point; binary family has t1 = 2.
- W65-deficit-profile-lp — moments + all NC_t of deficit Theorem A, C = 4..12 — BARRIER (refines
  W33-sdp-prime-axioms for the deficit-tolerant rows): feasible for every C ≥ 5 and α ∈ [3/2, α₊]; NC_t acts
  only when E_t < 1; on witnesses applicable only at t = 2 (3) with right side 0. f(p) = 4.
- W65-complement-interpolation — mirror of Theorem A on S^c and the norm-form product — SKETCH, weaker than
  the trivial arc bound; REPEAT in substance of W30-stepanov.
- W65-sign-lift — integer lift of balanced weights (generalised sts_sign) on (1..C)-sets — conditional
  statement PROVED; hypothesis (> (p−1)/2 centres without single-point lines) never met on witnesses; dead.

## 11. BARRIERS_INDEX row (proposed)

| Route | Result | Memo |
|---|---|---|
| General C through the tangent set: dual tangent set T*, iteration S ↔ T, first-order Rédei field on tangents, increment on robust Ball (deficit Theorem A at all levels) (wave 65) | NO-GO / BARRIER: first-order data = a degree-(s − q) vector field on the cone over T, giving only field-independent O(q) constraints (sharp Reed–Muller bound (m+2)q − s, void for α ≥ m + 2); T* uncapped and possibly empty; minimal bounded-cap sets with O(1) tangents per point exist; moments + all NC_t feasible for every C ≥ 5 and every α ∈ [3/2, α₊]; f(p) = 4 | 2026-12-14_wave65_general_C |

## 12. Reproduction

From `scripts/` (`python3 -B`; each script under 2 minutes, total about 3 minutes):
- `./run_stats.sh` → `out/tangent_stats.jsonl` (§5);
- `./run_identity.sh` → `out/gradient_identity.jsonl` (§2, Prop. 2.1);
- `./run_search.sh` → `out/few_tangents_search.jsonl` (§2, Prop. 2.3);
- `./run_prune.sh` → `out/prune_minimal.jsonl` (§3.3);
- `python3 -B profile_lp.py` → `out/profile_lp.json` (§4.1; needs scipy);
- `tfield.py`: field arithmetic for GF(p^r), PG(2,q) indexing, model sets (S_A, binary family).
