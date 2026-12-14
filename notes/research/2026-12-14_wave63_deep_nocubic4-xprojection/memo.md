# Wave 63 deepen — NoCubic4 through projections from points of the cubic (line `nocubic4-xprojection`)

Date: 2026-12-14. Direction: NO only (cubic sub-case of NO_4). Status: research memo, not reviewed.
Labels: **PROVED** (complete argument here, or an exact finite verification), **SKETCH**, **HEURISTIC**,
**NUMERICAL** (exact finite computation, scripts below), **FALSE**.

Literature anchor: S. Asgarli, D. Ghioca, C. H. Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217.
Their theorems: a union of a bounded number of bounded-degree curves never blocks for q large (with a
characteristic hypothesis), and about c_d log q curves of degree d can block. NoCubic4 concerns "one cubic plus an
arbitrary residual set", which is outside their bounded-union class. Nothing below contradicts or extends them.
The prime-field two-cusp control in §6 is an instance of their theorem.

Inputs:
- the external notes (research/alteration, fc1a5e3), read-only: cubic_gap.md §§1, 2, 6; cubic_joint.md;
  cusp_trace.md; cusp_modes.md;
- repo: HANDOFF.md, TRIED_LOG (W4-fp-greentao, W5-medial, W26-coding-schur, W46-prank-sg-invariant,
  W49-proportion-AGY, W63-*), 2026-12-14_wave63_judge/memo.md, 2026-12-14_wave63_grid_truth/memo.md,
  2026-12-14_wave63_qmodel_test/memo.md (Prop 1).

## 0. Verdict

**BARRIER (clean).** The x-projection pattern is correct and can be stated with explicit exceptional sets
(Steps 1–2, PROVED). It carries no constraint beyond the line-load pattern itself. Every analytic input it makes
available is satisfied exactly by the char-3 example S_A, for every q = 3^r. That includes the per-centre
identities, the first and second moments over x, and the x-centred Weil bounds for k-fold products.

Main points:
1. **Step 1 (PROVED).** With S ⊇ X minus h points (h ≤ 12 by cubic_gap §4), all but
   |E| ≤ D + T + h(p+1) + U/3 = O((1+h)p) lines satisfy:
   - (i,r) = (3,1) on 3-secants;
   - (1,0) or (1,3) on transverse 1-secants;
   - (0,1) on external lines.

   E consists of defects, non-transverse lines, lines through missing points, and external 4-lines. The constants
   are in §1.
2. **Step 2 (PROVED).** For every x ∈ X, on every line through x outside E,
   π_{x*}(1_R) = 1_split + 3·1_{A_x}. Here |A_x| = (2ρ − N + 1)/6 + O(1 + e_x) = p/6 + O(√p + e_x), and
   Σ_x e_x ≤ 3|E|. The family over all x is *equivalent* to the line pattern on lines meeting X (Prop 2.3).
3. **Step 3, the attack (BARRIER).**
   - (a) All first-order quantities are forced by point counts and agree with the Chebotarev/Weil predictions
     (Prop 3.1).
   - (b) The 0/3 choice on 1-secants is invisible mod 3. The pattern's load distribution {0: 1/3, 1: 1/2, 3: 1/6}
     has the same first three factorial moments as Poisson(1) (Prop 3.2).
   - (c) The variance of F(x) = Σ_{P∈R} χ(Δ_x(t_x(P))) is not forced small in L². A single exceptional centre
     carries Θ(p²), as happens in S_A. Even if it were small, termwise Weil bounds lose a factor √p (Prop 3.3).
   - (d) The L⁺-transversal part of the pattern is the equality case of a Cauchy–Schwarz (Hoffman-type) bound,
     attained by lines (Prop 3.4).
   - (e) **Relativisation (Theorem 3.5, PROVED + NUMERICAL).** For q = 3^r, S_A(q, ν) satisfies the pattern with
     |E| = 3q exactly, the identity at every x, F ≡ 0 off one centre, and |Σ_x Π_{j≤k} f_{P_j}(x)| ≤ (2k−2)√q + 2k
     for every k-tuple (ν primitive).

   So no argument using only these inputs, with characteristic-free combinatorics, can prove NoCubic4.
4. **The step that must spend p > 3.** Two features fail in char 3:
   - the P-pencil traces (cubic_gap §6, cusp_trace): in char 3 the families {w² = Δ_P} and {w² = Δ_x} are
     *isotrivial*. Δ_x(m) = 4m − 3u² becomes m for every x; all x see the same split slopes; n_1(P) is constant
     on the affine plane;
   - invertibility of 3 in F_p, in a polynomial (Rédei / power-sum) use of the multiplicity-3 fibres. In char 3
     the {0,3} alternative linearises.

   The x-projection line therefore reduces to the trace route of the external notes. Its open step is
   cusp_modes "Open". It does not give an independent mechanism.

Payoff check: the hoped-for "curve-rich restricted C = 4 theorem" (with cubic_gap, at most (2/3+ε)p points on any
cubic) is **not** obtained here. cubic_gap's dichotomy still leaves the h ≤ 12 branch open, and this memo shows
that the x-projection data cannot close it alone.

## 1. Step 1: the pattern with explicit exceptional sets (PROVED)

Setting:
- p > 3 prime; S ⊂ PG(2,p) with 1 ≤ |S ∩ ℓ| ≤ 4 for all ℓ;
- C an absolutely irreducible cubic over F_p, X its set of smooth F_p-points, N = |X|, u = p + 1 − N
  (|u| ≤ 2√p, and u ∈ {0, ±1} if C is singular);
- h = |X ∖ S|, R = S ∖ X, ρ = |R| (R may contain the singular point);
- for a line ℓ: i = |ℓ ∩ X|, r = |ℓ ∩ R|, y = |ℓ ∩ S|, d = |ℓ ∩ (X∖S)|.

Call ℓ **transverse** if the binary cubic cut on ℓ by C has nonzero discriminant. Non-transverse lines are:
- tangent lines at rational smooth points (each such line has i ∈ {1, 2}; i = 1 exactly for flex tangents, since
  a rational line tangent at a point has that point rational, and a cubic has no bitangent);
- lines through a rational singular point.

So T := #non-transverse lines ≤ N + (p+1)·σ, with σ = 1 if C is singular, 0 otherwise.

**Prop 1.1 (PROVED).** Put
- E_T = non-transverse lines;
- E_M = transverse lines with d > 0;
- E_D = transverse lines with d = 0 and y ∈ {2, 3} (defects);
- E_4 = lines with i = 0, r = 4.

Every line outside E = E_T ∪ E_M ∪ E_D ∪ E_4 has (i, r) ∈ {(3,1), (1,0), (1,3), (0,1)}. Moreover

    |E| ≤ D + T + h(p+1) + U/3,
    D ≤ 3p + 9/8,
    U := Σ_{i=0}(r−1) ≤ m₂ + p + 2h(p+1) + u(ρ−p−1),   m₂ ≤ N.

Proof.
- Off E_T ∪ E_M we have y = i + r.
- If y ∈ {1, 4}, the cap and i ∈ {0, 1, 3} leave exactly: i = 3 ⇒ r = 1; i = 1 ⇒ r ∈ {0, 3}; i = 0 ⇒ r ∈ {1, 4}.
  The value i = 2 occurs only on tangents.
- D bound: 2D = −s² + (4p+5)s − 4(p²+p+1) (two incidence moments), maximised over s.
- U bound:
  - Every P ∉ X sees each smooth rational point on exactly one line through it, so
    Σ_ℓ (i−1) r = ρ(N − p − 1).
  - Solve for Σ_{i=0} r. Use r ≤ 1 + d on i = 3 lines and r ≤ 2 + d on i = 2 lines.
  - Use the line moments of X (Σ i = N(p+1), Σ i(i−1) = N(N−1), Σ_ℓ 1 = p²+p+1), which give
    2m₃ − m₀ = N(p+1) − (p²+p+1) − m₂.
  - This is the computation of cubic_gap §6, re-derived. All summands of U are ≥ 0 because S blocks.
- |E_4| ≤ U/3. ∎

With h = 0 and smooth C: |E| ≤ 3p + N + (N + p)/3 + |u||ρ − p − 1|/3 + O(1) ≤ (17/3)p + O(p), where the last
O(p) is the product of two O(√p) quantities (|u| ≤ 2√p, |ρ − p − 1| ≤ √(6p) + O(1)). In every case |E| = O((1 + h)p). (Explicit, not optimised.)

**Remark 1.2 (PROVED).** E_4 lines have r = 4 ≡ 1 (mod 3). So mod 3 the pattern "y ≡ 1" holds on every line
outside E_T ∪ E_M ∪ E_D. Prop 3.2 uses this.

## 2. Step 2: the identity at each centre x ∈ X (PROVED)

Fix x ∈ X ∩ S. Projection from x, π_x : C → P¹, has degree 2 on the normalisation. Its branch points are:
- 4 for smooth C (Riemann–Hurwitz, genus 1);
- 2 for nodal or cuspidal C (genus 0; one of them is the line to the singular point when C is cuspidal).

A line ℓ ∋ x is
- **split** if it is transverse with i = 3;
- **non-split** if it is transverse with i = 1 (the two residual points are conjugate);
- otherwise non-transverse (the tangent at x, the tangents from x, the line to the singular point: O(1) lines).

Split versus non-split is decided by χ(Δ_x(t)), where Δ_x is the branch form of the residual quadratic.

Notation:
- e_x = #(E-lines through x);
- σ_x = #split lines through x;
- τ_x = #rational smooth points ≠ x on non-transverse lines through x (τ_x ≤ 6).

**Prop 2.1 (PROVED).** For every line ℓ ∋ x with ℓ ∉ E,

    r_ℓ = 1_split(ℓ) + 3·1_{A_x}(ℓ),   A_x := {non-split ℓ ∋ x, ℓ ∉ E, r_ℓ = 3}.

Also σ_x = (N − 1 − τ_x)/2 and 3|A_x| = ρ − σ_x + (#split E-lines through x) − Σ_{ℓ ∈ E, ℓ ∋ x} r_ℓ. Hence

    |A_x| = (2ρ − N + 1)/6 + O(1 + e_x) = p/6 + O(√p + e_x),   Σ_{x∈X} e_x ≤ Σ_{ℓ∈E} i_ℓ ≤ 3|E|.

Proof: Prop 1.1 restricted to the pencil at x, plus Σ_{ℓ ∋ x} r_ℓ = ρ (x ∉ R). ∎

So e_x = O(1) on average, but a single centre can carry e_x = p + 1. This happens in S_A, §5.

**Prop 2.2 (PROVED; the projected character sum).** Let f_P(x) = +1 / −1 / 0 according as xP is split /
non-split / non-transverse (this equals χ(Δ_x(t_x(P))), with the convention χ(0) = 0). Then for x ∈ X ∩ S

    F(x) := Σ_{P∈R} f_P(x) = 2σ_x − ρ + O(e_x) = (N − 1 − ρ) + O(1 + e_x),

with |error| ≤ 10 e_x + τ_x. Dually, for P ∈ R off E-lines,

    s_P := Σ_{x∈X} f_P(x) = 3n₃(P) − n₁(P) = N − 2n₁(P),   n₁(P) = (ρ − 1)/2 + O(e_P).

Together with n₁(P) = (p + 1 − z_P + b_P)/2 this is the trace concentration of cubic_gap §6 (4). There z_P is
the number of rational zeros of Δ_P and b_P the Frobenius trace of w² = Δ_P.

So the ρ × N sign matrix M = (f_P(x)) has all row sums and all column sums ≈ N − 1 − ρ =: c, up to exceptional
rows and columns.

**Prop 2.3 (PROVED; equivalence).** For a set R ⊂ PG(2,p) ∖ X, the following are equivalent:
- (a) the identities of Prop 2.1 hold for all x ∈ X, with a total of K exceptional (x, ℓ) incidences;
- (b) the pattern of Prop 1.1 holds on all lines meeting X, with ≤ K exceptional lines meeting X.

The two counts agree up to the factor 1 to 3: each line meets X in at most 3 points, and every line through x is
seen from x. The external-line condition (0,1) is extra and is not seen from any x.

So Step 2 is a reorganisation of the line pattern by pencils centred on X. It is not a strengthening.

**Consequence (PROVED, = grid_truth BUD in this language).** All but O(p) pairs of R lie on lines of type
(1,3). So R carries a near-Steiner triple system. Each block lies on a 1-secant, so the blocks are coloured by
their unique X-point. The colour class of x is A_x. From every x, R is seen in only σ_x + |A_x| ≈ 2p/3
directions.

## 3. Step 3: the simultaneous system over all x

### 3.1 First order carries nothing (PROVED)

- The value of F(x) is forced by Prop 2.2 to be c + O(1 + e_x). This is exactly 2σ_x − ρ, i.e. the Chebotarev
  count of split directions (σ_x ≈ N/2) minus |R|.
- A uniformly random R of size ρ gives E F(x) ≈ (ρ/p)·Σ_{ℓ∋x} f(ℓ) = (ρ/p)(2σ_x − p − 1 + O(1)) = −u + O(1),
  also O(√p): the mean of F is the same order under the pattern and under independence.
- P-side: Σ_x f_P(x) = O(√p) by Hasse–Weil for every P in general position (cubic_gap §1). The pattern forces
  s_P = N − ρ + 1 + O(e_P) = O(√p), which is consistent.

The Weil inputs "Σ_P χ(Δ_x(t_x(P)))" requested in the task are *not* complete character sums, because R is
arbitrary. Their size is determined by the pattern through counting alone.

### 3.2 The {0,3} alternative is invisible to counts (PROVED)

**Prop 3.2.**
- (i) Mod 3, the pattern on lines outside E_T ∪ E_M ∪ E_D says r ≡ 1 − i (mod 3) (Remark 1.2). For every point
  Q this gives Σ_{ℓ∋Q} r_ℓ ≡ Σ_{ℓ∋Q} (1 − i_ℓ) = (p+1) − N − p·1_X(Q) (mod 3), up to the e_ℓ on defect and
  missing-point lines. The right side is a function of point counts only. So the mod-3 reduction of the pattern
  is implied by the trivial identity Σ_{ℓ∋Q} r_ℓ = ρ + p·1_R(Q), and carries no information about which
  1-secants receive 3 points.
- (ii) On pattern lines the R-load distribution is {0: 1/3, 1: 1/2, 3: 1/6}, up to O(p^{−1/2}). Its first three
  factorial moments are 1, 1, 1, exactly those of Poisson(1). This is the load law of a uniformly random set of
  size ≈ p. The fourth (0 against 1) is the cap.

The extra content of the pattern, beyond counts, is therefore:
- the joint law of (r, χ(X*(ℓ))): r ≡ 1 on χ = +1, and r ∈ {0, 3} on χ = −1;
- the cap.

Both are invisible mod 3.

### 3.3 Second moments over x: two separate failures (PROVED as bookkeeping)

Σ_x F(x)² = Σ_{P,P'} C(P,P'), with C(P,P') := Σ_x f_P(x) f_{P'}(x).

- **(a) Variance is not forced small in L².** Prop 2.2 gives |F(x) − c| ≤ 10e_x + 6. This yields
  Σ_x |F(x) − c| = O(p) (L¹), but only Σ_x (F(x) − c)² ≤ O(Σ_x e_x²) ≤ O((p+1)|E|) = O(p²). That is the same
  order as the "independent" value ρN. S_A attains this: one centre (the origin O) has e_O = q + 1 and
  F(O) = −(q − 1), while F ≡ 0 on X ∖ {O} (§5, NUMERICAL and PROVED). So "variance 0 versus variance ≍ p" is not
  a valid dichotomy unless exceptional lines are proved spread out. Nothing forces that: the q + 1 lines through O
  in S_A are all defects, and D ≤ 3p allows them.
- **(b) √p loss.** Even granting Σ_x (F − c)² = O(p), the identity says
  Σ_{P≠P'} C(P,P') = N(c² − ρ) + O(p^{3/2}). That is, the average pair correlation is −(1 − c²/ρ)N/ρ = O(1).
  The x-centred Weil input (cubic_gap §2) only gives C(P,P') = O(√p) per non-interfering pair, a total budget of
  O(p^{5/2}) against the main term O(p²). Higher moments lose more:
  - the 2k-th moment differs between pattern and independence by O(p^{k+1});
  - the termwise budget is p^{2k}·√p.
- **(c) Pairs of centres.** G(x,x') := Σ_P f_P(x) f_P(x') satisfies
  Σ_{x,x'} G² = Σ_{P,P'} C(P,P')² ∈ [ρN², ρN² + 4ρ²p + O(ρ²√p)]. Both ends are ≍ p³, and the pattern does not
  fix G pointwise. No contradiction.

### 3.4 The L⁺-transversal part is a Cauchy–Schwarz equality case (PROVED)

Let L⁺ be the transverse lines with i ∈ {0, 3} (|L⁺| = p²/2 + O(p^{3/2})), and n₊(P) = #(L⁺-lines through P)
= p/2 + O(√p) for P in general position.

**Prop 3.4.** For any R ⊂ PG(2,p) ∖ X,
Σ_{L⁺} r(r − 1) ≥ (Σ_P n₊(P))²/|L⁺| − Σ_P n₊(P). The pattern forces the left side to be O(p) (only E-lines). So
ρ ≤ p + O(√p), and R is in the near-equality case: r ≈ 1 on all but O(p) L⁺-lines.

The equality case is attained without any cap: R = ℓ₀ ∖ X for a line ℓ₀ meets every other line exactly once. A
line fails only the 1-secant part (r = 1 there instead of 0/3) and the cap.

So the "every 3-secant and every external line gets exactly one point" half of the pattern is extremal but
satisfiable. The contradiction, if any, must come from the 0/3 behaviour on 1-secants together with the cap:
a nonlinear, mod-3-invisible condition (Prop 3.2).

### 3.5 Relativisation to characteristic 3 (Theorem, PROVED + NUMERICAL)

Let q = 3^r (r ≥ 3), X = smooth locus of C: YZ² = X³ (points (u, u³)), ν a non-square, and
S_A(q, ν) = {(u, u³)} ∪ {(a, νa³)} ∪ {(0:1:0)}, R = S_A ∖ X (graph 2 minus the origin, plus the cusp). Write
γ = ν^{1/3} (cubing is bijective on F_q^*), O = (0,0).

**Theorem 3.5.**
- **(I1)** S_A is a (1..4)-set. The pattern of Prop 1.1 holds on every line except exactly 3q lines:
  - the q horizontal lines (all tangent; in char 3 every point of C is a flex and C is strange with strange
    point (1:0:0));
  - the q verticals and the line at infinity (through the cusp);
  - the q − 1 lines y = mx through O, of types (3,0) or (1,2).
- **(I2)** For x = (u, u³) with u ≠ 0: e_x = 3, |A_x| = (q − 3)/6, and Prop 2.1 holds exactly on the other
  q − 2 lines. For x = O: e_O = q + 1.
- **(I3)** For P = (a, νa³) ∈ R, a ≠ 0, and every u: f_P(u) = χ((u − a)(u − γa)). Hence F(u) = 0 for all u ≠ 0
  and F(0) = −(q − 1).
- **(I4)** For distinct P₁, …, P_k ∈ R ∖ {cusp}, the polynomial Π_j (u − a_j)(u − γa_j) is a constant times a
  square only if its roots pair up. Shared roots need a_i = γ^{±1} a_j. With ν primitive, γ has order q − 1, so
  no tuple with k < q − 1 is a square, and the Weil bound gives
  |Σ_u Π_j f_{P_j}(u)| ≤ (2k − 2)√q + 2k. With ν = −1 (r odd), γ = −1 and the only "interference" is the
  perfect matching P ↔ −P (bounded degree, as for p > 3, where interfering partners lie on O(1)
  non-transverse lines).

Proof.
- (I1): qmodel_test Prop 1 (on lines y = mx + k with m ≠ 0, k ≠ 0 the pair (|ℓ∩X|, |ℓ∩graph 2|) is one of
  (1,0), (1,3), (0,1), (3,1)), plus direct inspection of the 3q listed lines (W54 Lemma T3 load counts).
- (I3): the line through (u, u³) and P has slope (νa³ − u³)/(a − u) = (γa − u)³/(a − u), whose character is
  χ((u − a)(u − γa)). It vanishes exactly on the two non-transverse lines (vertical, horizontal). For u ≠ 0,
  substituting a = us gives F(u) = Σ_{s≠0} χ((1 − s)(1 − γs)) = −χ(γ) − 1 = 0, because χ(γ) = χ(ν) = −1.
- (I4): Weil's bound for χ of a non-square polynomial of degree ≤ 2k.
- (I2): counting in the pencil at x. ∎

NUMERICAL confirmation (`scripts/xproj.py`, `scripts/relativize.py`; exact over the field):

| q | ν | E (pattern exceptions) | e_x histogram | A_x (x ≠ O) | F(u), u ≠ 0 / u = 0 | max \|C(P,P')\| (bound 2√q + 4) | k = 3, 4 tuple sums / Weil bound |
|---|---|---|---|---|---|---|---|
| 27 | −1 | 81 = 3q | {3: 26, 28: 1} | 4 | 0 / −26 | 25 (13 interfering pairs P ↔ −P), others ≤ 14 | ≤ 0.64 |
| 27 | primitive | 81 | {3: 26, 28: 1} | 4 | 0 / −26 | 9 | ≤ 0.41 |
| 81 | primitive | 243 = 3q | {3: 80, 82: 1} | 13 | 0 / −80 | 17 (bound 22) | ≤ 0.69 |
| 243 | primitive | (formula) | — | — | 0 / −242 | 29 (bound 35.2) | ≤ 0.72 |
| 729 | primitive | (formula) | — | — | 0 / −728 | 51 (bound 58) | ≤ 0.78 |

**Consequence (PROVED, as a meta-statement).** Consider any deduction of a contradiction whose inputs about R are
(I1)–(I4), i.e. the line pattern with O(q) exceptions, the per-centre identities, and x-centred Weil bounds for
products of boundedly many f_P with bounded-degree interference, together with characteristic-free combinatorics
and inequalities. Such a deduction would also exclude S_A(3^r, ν) for large r, which exists. Hence no such
argument proves NoCubic4 in the cuspidal case. Since NoCubic4 must cover cuspidal cubics, the x-projection inputs
alone cannot prove it.

### 3.6 Where p > 3 has to be spent (PROVED for the cusp; HEURISTIC as a complete list)

Characteristic-sensitive features visible in this setting:

1. **Isotriviality of the x-pencil covers.** For the cusp, from x = (u, u³) the residual quadratic is
   x² + ux + u² − m, so Δ_x(m) = 4m − 3u². Its branch point m = 3u²/4 moves with x for p > 3. In char 3 it is m
   for every x, merging with the tangent direction at x (the strange point).

   NUMERICAL: the sets of split slopes from different x coincide for all x at q = 27, 81 (Jaccard 1.0). At
   p = 29..43 the Jaccard index is 0.22–0.42 (random halves: ≈ 1/3).

   Note that this degeneration does *not* spoil the x-centred Weil sums (I4). It makes the x-covers genus 0
   instead of genus 1, which helps Weil. So it is not usable through x-sums.
2. **Isotriviality of the P-pencil covers (cubic_gap §6, cusp_trace).** Δ_P(m) = 4m³ − 27(t − m)² becomes m³ in
   char 3. n₁(P) is constant (= (q − 1)/2) on the affine plane: 3 distinct values over all P off X at q = 27, 81,
   against 8–20 distinct values (sd ≈ √p/2) at p = 29..43 (`xproj_extra.py`). Trace concentration (cubic_gap
   (4), cusp_trace (1)–(2)) is therefore vacuous in char 3. For p > 3 it is a genuine constraint, but its use
   leads to the open step of cusp_modes (fewer than √p/10 characters with small eigenvalue on each trace window).
3. **3 ∈ F_p^*.** From x, the Rédei polynomial of R factors (off E-lines) as
   R̃_x(T) = Π_{P∈R} (T − t_x(P)) = Sp_x(T)·A_x(T)³. For the cusp,
   Sp_x(T) = const·((4T − 3u²)^{(p−1)/2} − 1) explicitly.
   - In char 3, A_x³ has zero derivative, and the identity becomes linear in R:
     Sp_x·∂_T R̃_x = R̃_x·∂_T Sp_x.
   - For p > 3 the cube is a genuine multiplicity statement.
   - Obstacle (PROVED): as a polynomial in (T, u), R̃ has u-degree 3ρ > p. So the p specialisations u ∈ F_p do
     not pin R̃ down, and the identity cannot be lifted to F_p[T, u] by degree counting.
   - W26-coding-schur shows that no mod-p *linear* function of the loads sees beyond C = 2. The cube condition is
     nonlinear, so it is not covered by that barrier. It is recorded as an untried variant, with low prior.

## 4. Test on the stored p = 11 SAT example (NUMERICAL)

Data: `2026-12-14_wave63_grid_truth/out/p11_cubic_1_0.txt`, X: y² = x³ + x, N = 12, h = 0, |S| = 21, ρ = 9.
- E has 34 lines: 12 non-transverse, 15 of type (1,2), 7 of type (3,0). There are 28 defects.
- e_x ∈ {4: 6, 5: 3, 6: 3} (Σ e_x = 57 ≤ 3|E| = 102).
- The identity holds on every non-exceptional line through every x (0 failures).
- |A_x| ∈ {0, 1}, mean 0.5, against (2ρ − N + 1)/6 = 1.17: the exceptional lines eat the rest.
- F(x) = 0 on the 6 centres with e_x = 4; c = N − 1 − ρ = 2.
- Off-diagonal |C(P,P')| ≤ 6 < 2√11.

At p = 11 the error terms are as large as the main terms. This agrees with grid_truth §3.5: the asymptotic
structure is invisible at the only prime where the class is known to be non-empty. Random R of the same size has
|E| ≈ 84 and 18 load violations.

## 5. The required q = 27 check (PROVED + NUMERICAL)

S_A at q = 27 (both ν = −1 and ν primitive) realises the pattern exactly with |E| = 81 = 3q, as listed in
Theorem 3.5 (I1). In particular:
- 0 load violations, D = 79;
- 55 non-transverse lines (27 horizontal tangents, 27 verticals, the line at infinity);
- 26 lines through O of types (3,0)/(1,2);
- per-centre identity exact on all non-exceptional lines;
- |A_x| = 4 = (q − 3)/6 for x ≠ O;
- F ≡ 0 on X ∖ {O}.

The same holds at q = 81 (E = 243 = 3q, |A_x| = 13).

**Which step fails there.** None of Steps 1–2, and none of the x-centred Step-3 inputs (Theorem 3.5). The
argument stops (as a barrier) before any char-3-sensitive step is reached. The steps a proof would have to add,
and which do fail at 27, are:
- the P-pencil trace / non-isotriviality input (cubic_gap §6 proof: simple smooth tangency, tameness; cusp_trace
  §§3–5: E_t and H_t degenerate, H_t = t(z − 1)⁶, bound (8) fails with 25 > 24.39 — see qmodel_test rows 6, 11);
- the use of 3 ≠ 0 in F_p in the multiplicity-3 Rédei factorisation.

Both are characteristic-3 phenomena: strangeness of y = x³ and inseparability of the Gauss map (qmodel_test
Prop 1 mechanism), and 3 = 0. Neither is non-primality.

## 6. Prime controls (NUMERICAL)

The two-cusp analogue {y = x³} ∪ {y = νx³} ∪ {(0:1:0)} at p = 29, 31, 37, 41:
- not a (1..4)-set (130–240 load violations), as AGY predicts for a union of two cubics;
- |E| = 507–963 ≈ 0.6p², not O(p);
- it is not a counterexample model at primes.

Random R of size ρ gives |E| ≈ 0.6p² as well. The pattern is far from satisfied by anything we can write down at
primes. This repeats grid_truth Exp B (annealing E ∪ R stalls at 24–188 uncovered lines, p = 17..37).

## 7. Files

- `scripts/plane.py` — GF(p^r) tables, PG(2,q), line discriminants of a cubic.
- `scripts/xproj.py` — Steps 1–2 checks, F(x), C(P,P'), random baselines → `out/xproj.jsonl`.
- `scripts/xproj_extra.py` — exact accounting of F, split-slope isotriviality, n₁(P) spread, q = 243 closed
  formula → `out/xproj_extra.jsonl`.
- `scripts/relativize.py` — Theorem 3.5 (I3)–(I4) for q = 27..729 → `out/relativize.jsonl`.
- `out/xproj_primitive_nu.txt` — pattern check with ν primitive at q = 27, 81.

Total CPU under 15 s.

## 8. Novelty, TRIED_LOG and BARRIERS rows

Novelty:
- The x-centred reformulation, the relativisation statement (Theorem 3.5 as a barrier for x-centred Weil inputs),
  the mod-3 invisibility (Prop 3.2) and the Cauchy–Schwarz equality reading (Prop 3.4) are not found in
  TRIED_LOG / literature read.
- The trace concentration (Prop 2.2, second part) is cubic_gap §6.
- The near-STS colouring is grid_truth BUD.
- The char-3 mechanism is qmodel_test Prop 1.

TRIED_LOG row:
- W63-deep-nocubic4-xprojection — NoCubic4 via the projection pattern π_{x*}1_R = 1_split + 3·1_{A_x} from all
  x ∈ X — BARRIER:
  - pattern PROVED with explicit E (|E| = O((1+h)p)); the identity family ⇔ the line pattern;
  - first-order data forced by counts;
  - 0/3 choice mod-3-invisible (Poisson(1) moments to order 3);
  - L² variance not forced (S_A: one centre with e = q+1); termwise Weil loses √p;
  - L⁺ part is a C–S equality case attained by lines;
  - S_A(3^r) satisfies every x-centred input (k-fold Weil sums, ν primitive) ⇒ relativisation barrier;
  - p > 3 must be spent on P-pencil traces (isotrivial in char 3) or on 3 ∈ F_p^* in the Rédei cube; the first
    is the open cusp_modes step, the second is untried (u-degree 3ρ > p obstacle).

BARRIERS_INDEX row:

| Route | Result | Memo |
|---|---|---|
| NoCubic4 via projections from points of the cubic (x-centred character sums, moments over x) (wave 63) | BARRIER: equivalent to the line pattern; S_A(3^r) satisfies all x-centred inputs exactly (relativisation), so p > 3 must enter through P-pencil traces (→ cusp_modes open step) or 3 ∈ F_p^* in a nonlinear Rédei/multiplicity argument | 2026-12-14_wave63_deep_nocubic4-xprojection |

Untried variant: a mod-p Rédei argument exploiting R̃_x = Sp_x·A_x³ for p > 3 simultaneously in x, needing a way
around u-degree 3ρ > p.

## 9. Odds (French)

La ligne « projection depuis les points de la cubique » est une reformulation exacte du motif des charges. Tous
ses ingrédients analytiques côté x sont satisfaits par S_A en caractéristique 3 : c'est une barrière propre.
- Probabilité que NoCubic4 soit démontré par cette ligne seule : < 2 %.
- Avec l'entrée « traces » (cusp_modes) : inchangée, environ 5–10 %.
- Effet sur c(PG(2,p)) → ∞ : nul (< 1 %, inchangé).
