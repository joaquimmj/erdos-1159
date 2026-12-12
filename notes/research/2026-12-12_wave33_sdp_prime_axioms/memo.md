# Wave 33: moment LP/SDP plus prime-only axioms (Blokhuis, Ball, Rédei–Szőnyi, Cauchy–Davenport, incidence bounds)

Status: research memo, reviewed (review.md); barrier: the char-3 two-graph sets S_q satisfy every counting-level prime axiom tested, so the W19 Tarski–Seidenberg barrier persists (a corollary of W19 Thm 1); Theorem 2 holds only asymptotically and conditionally. Corrections from the review are applied below.

Lens. The Tarski–Seidenberg barrier (BARRIERS_INDEX, W19-charfilter-barrier) says that a polynomial-in-q LP/SDP on
bounded types that is satisfied at q = 3^r is feasible for all large real q. The idea tested here: add inequalities that
are theorems only over prime fields, applied to derived sub-configurations whose sizes are LP variables, and see
whether the augmented system becomes infeasible for some C as p → ∞.

Notation. S is a blocking set of PG(2,p) with line loads x_L ∈ [1, C], s = |S|, N = p²+p+1, t_j = #{L : x_L = j},
T = s − p − 1. For a point P, ν_j(P) = number of lines of load j through P (b_j off S, a_j on S). By passing to a
minimal blocking subset we may assume S minimal (every point of S lies on a tangent); its size is still in the
moment window. For W ⊂ {1..C}, U_W = {L : x_L ∈ W}, viewed as a point set of the dual plane.
Labels: SOLID (proved here or exact computation), DATA (finite computation), HEURISTIC.

## 0. Summary

- The two-graph sets S_q (q = 3^r, r odd) have the closed-form type s = 2q, t = (2q(q−1)/3 + 2, q, 2(q−1),
  (q−1)(q−3)/3). They satisfy every counting-level prime-only axiom available: Blokhuis (margin q/2 − 3/2), Ball on
  U_{≥2} with floor fold (margin (5q−9)/6) and with the true fold q/3, and every Ball row of the augmented LP for
  C = 4..8 (checked for r = 3..15; the reviewer also checked all rows with the dual-line applicability test switched
  off, with unchanged minimum margin). By Tarski–Seidenberg, the augmented system stays feasible for all large real
  q, and so at all large primes (Theorem 1, SOLID; a corollary of W19-charfilter-barrier Thm 1).
- For C ≥ 5, the applicable Ball rows at the window centre have excess 0.10p² (C = 5, W = {3,4,5}) and
  0.07p² (C = 7, W = {4..7}); at the C = 6 and C = 8 centres no row is applicable at all. (The figures 0.104p²,
  0.18p², 0.23p², 0.27p² in the §2 table are the excess of U_{≥2}, which is inapplicable at those centres.) Over all
  sampled sizes the minimum excess of an applicable row is 0.015p² (C = 7, s ≈ 2.38p, p = 101). Line-free t-fold
  blocking sets with excess o(p²) exist at primes: random sets give O(p^{3/2}√log p). So asymptotically even the
  best possible prime-plane theorem of the form "fold t ⇒ size ≥ g(t,p)" cannot cut the window interior, provided
  the Θ(p²) slack persists (Theorem 2: asymptotic and conditional only). At finite p this is not shown: at p = 101
  random+greedy t-fold sets have excess 5.8p (t = 8) and 6.2p (t = 10), more than the LP slack 1.49p and 2.94p of the
  low-fold lower-window rows (review).
- Exact LP scan for C = 4..8 and p = 101, 1009, 10007. Blokhuis removes s < 3(p+1)/2, which is 5–6% of the C ≥ 5
  window. Ball rows remove only 4/10/1 sizes at the lower end of the C = 4 window, relative to the bare moment LP;
  relative to W1-A05 Thm 1 the gain is zero at p = 101 (W28-p6), and has not been shown positive at p = 1009. Nothing
  is removed for C ≥ 5. The centre of the C = 4 window, s ≥ 2p+2, has no applicable row. Best obtainable bound:
  c ≥ 4, as before.
- The structural prime-only axioms are the only ones that S_q violates: Rédei/Lovász–Schrijver/Szőnyi on the
  q-point transversal graph(x³), which determines (q−1)/2 < (q+3)/2 directions, and Cauchy–Davenport/Vosper on its
  subgroup level sets. None of them has a linear shadow in bounded-type counts (§5, HEURISTIC, with the W30/W31/W32
  evidence). For these axioms to act, the LP would have to force a structured sub-configuration of size about p.
  That is again the missing step "bounded loads ⇒ intermediate-scale structure".
- ROUTE TO PROOF: no.

## 1. The augmented system

Base system (valid in every projective plane of order q, so field-agnostic):
(M) Σ t_j = N, Σ j t_j = s(q+1), Σ j(j−1) t_j = s(s−1). Optional extras: point-profile variables, pair rows
Σ_X ν_j(X)ν_k(X) = t_j t_k + δ_{jk} q t_j, level-2 Lasserre/SA blocks on ≤ 6-point types. These are the systems of
W1-A03-T2, DS2-a03lp, W5-sdp, W6-arith and W8-flag.

Prime-only axioms. Type A acts on numbers the LP already has:
- (B) Blokhuis: a blocking set of PG(2,p) without a line has ≥ 3(p+1)/2 points. Applied to S: s ≥ 3(p+1)/2.
- (Ball_W) Ball 1996: a t-fold blocking set of PG(2,p) (p > 3, t < p/2) without a line has ≥ (t+½)(p+1) points.
  It is applied to U_W in the dual plane. The fold t_W is certified from the pencil identities: off S,
  Σ_L x_L = s; on S, Σ_L x_L = s + p with a tangent. The fold is the ceiling of the LP minimum of
  Σ_{k∈W} ν_k (`moment_lp.py::fold_lb`). "No dual line" is certified when no point can have all p+1 loads in W
  (`full_possible`, conservative). The row is Σ_{k∈W} t_k ≥ (t_W + ½)(p+1).
- (Ball_true) the same with the true fold min_P |U_W ∩ P*|. For W = {2..C} this is equivalent to a one-point
  statement (SOLID, two lines of algebra; |U| = N − t_1 and fold = p+1 − max_P ν_1(P), the max taken over all points
  P, on or off S):
  Ball_true(U_{≥2}) ⇔ max_P ν_1(P) ≥ (t_1 + (3p+1)/2)/(p+1) = mean_{Q∉S} b_1(Q) + 3/2 − 1/(p+1) − t_1(s−1)/((p+1)(N−s)).
  (Corrected in review: the −1/(p+1) term was missing; exact check at q = 27. Restricting the max to off-S points is
  valid for S_q, where a_1 ≤ 9 < 19, but not in general.)

Type B is structural (universally quantified over sub-configurations):
- Rédei/Lovász–Schrijver and Szőnyi (k ≤ p non-collinear points of AG(2,p) determine ≥ (k+3)/2 directions).
- Cauchy–Davenport/Vosper on load-level sets of parallel classes.
- Stevens–de Zeeuw/Rudnev/BKT incidence bounds on derived point–line or point–plane configurations.

## 2. The exact moment LP with all Ball rows (SOLID: exact rational simplex, `exactlp.py`, `moment_lp.py`)

For each (C, p, s) we solve (M) + (B) + all applicable (Ball_W), W ranging over the subsets of {1..C}.
"Infeasible" is an exact certificate. `out/moment_lp.out` (stride > 1 at p = 10007):

| C | p | window (×p) | sizes | cut by (B) | cut by Ball rows (vs bare moment LP) | centre: min_t E_{U≥2} (row inapplicable at the C ≥ 5 centres) |
|---|---|---|---|---|---|---|
| 4 | 101 | 1.782–2.267 | 50 | 0 | 4 (180–182, 184) | 1.34p (row inapplicable, s = 2p+2) |
| 4 | 1009 | 1.926–2.079 | 156 | 0 | 10 (1943–1959, lower end) | 1.00p (inapplicable) |
| 4 | 10007 | 1.976–2.025 | 12 (stride 48) | 0 | 1 (lowest) | 1.33p (inapplicable) |
| 5 | 101 / 1009 / 10007 | 1.38–3.62 | 234 / 2266 / 300 | 14 / 122 / 16 | 0 / 0 / 0 | 0.107p² / 0.105p² / 0.104p² |
| 6 | 101 / 1009 / 10007 | 1.27–4.73 | 358 / 3504 / 323 | 25 / 236 / 22 | 0 / 0 / 0 | 0.194p² / 0.185p² / 0.183p² |
| 7 | 101 / 1009 / 10007 | 1.21–5.79 | 472 / 4632 / 314 | 31 / 295 / 20 | 0 / 0 / 0 | 0.238p² / 0.230p² / 0.229p² |
| 8 | 101 / 1009 | 1.17–6.84 | 582 / 5718 | 35 / 333 | 0 / 0 | 0.281p² / 0.273p² |

The C = 8, p = 10007 run was stopped deliberately (compute budget).

E_{U≥2} = |U_{≥2}| − t_{{2..C}}(p+1) is minimised over all moment-feasible t. Ball asks only for (p+1)/2. Note
(review): at every C ≥ 5 centre the U_{≥2} row is inapplicable (a dual line is possible; `moment_lp.out` lists no
U_{≥2} row there), so the last column is not the slack of any Ball row actually used. The applicable centre rows are
W = {3,4,5} at C = 5 (0.10p²) and W = {4..7} at C = 7 (0.069–0.072p²); at the C = 6 and C = 8 centres no row applies.
`out/centre_rows.out` lists every applicable row at three sizes per (C, p). For C ≥ 5 all rows have minimum excess
between 0.015p² and 0.69p². For C = 4 the only applicable row below the centre, W = {2,3,4}, has minimum excess
1.08p. The C = 4 removals are measured against the bare moment LP; against W1-A05 Thm 1, W28-p6 found that Ball
removes nothing at p = 101. This agrees with W28-p6, whose identity is 3|U| = T(p+1) + p + 2t2 + t3.

Reading.
- For C = 4 the window has width O(√p), and the moment equations leave D = t2+t3 ≈ 3p at the centre. Ball needs
  2t2 + t3 ≳ p/2, so it acts only within O(1)·√p of the lower end (W28-p6, Prop. 3). Sizes s ≥ 2p+2 have no
  applicable row, because U may contain a dual line.
- For C ≥ 5 the window has width Θ(p). F(s) = Σ(x−1)(C−x)t_x is Θ(p²) in the interior. Every derived load set then
  has LP slack Θ(p²) over its fold, against a prime-only gain of p/2. Only Blokhuis cuts, and only below 1.5p.

## 3. Theorem 1: augmented Tarski barrier (SOLID; a corollary of W19-charfilter-barrier Thm 1)

Theorem 1 is W19-charfilter-barrier Theorem 1 applied to the augmented system. The new input is Lemma 3.2 and the
row margins. The S_q mechanism is already in W25-nondesarguesian §3, W30-sumproduct and W32-vosper-critical Prop. K;
only the closed-form type vector is new here.

Lemma 3.1 (type of S_q). Let q = 3^r with r odd, and S_q = {(x,x³)} ∪ {(x,−x³)} ∪ {(0:1:0)}. Then s = 2q and
t1 = 2q(q−1)/3 + 2, t2 = q, t3 = 2(q−1), t4 = (q−1)(q−3)/3.

Proof. The map x ↦ x³ ∓ mx is F_3-linear. Its kernel is {0, ±√(±m)} or {0}, and since −1 is a non-square for odd
r, exactly one of the two signs has kernel of size 3 when m ≠ 0.
- Line y = mx + c, m ≠ 0: one curve contributes 1 point; the other contributes 3 points for the q/3 values of c in
  its image and 0 otherwise. The point (0,0) is shared when c = 0. This gives load 3 (c = 0), load 4 (q/3 − 1
  values of c) and load 1 (the remaining 2q/3 values).
- m = 0: load 2 for c ≠ 0, load 1 for c = 0.
- Vertical lines x = a: load 3 for a ≠ 0 (including (0:1:0)), load 2 for a = 0.
- The line at infinity: load 1.

The counts follow. `twograph_symbolic.py` checks them by full incidence computation at q = 27 and 243, and
symbolically against the three moment identities. ∎

Lemma 3.2 (S_q satisfies the type-A axioms).
- S_q is minimal.
- Blokhuis margin: 2q − 3(q+1)/2 = q/2 − 3/2.
- U_{≥2}: the fold floor is ⌈T/3⌉ = q/3, and the true fold is also q/3. It is attained at the off points (a, 0),
  a ≠ 0: their lines have loads 3 (vertical), 1 (y = 0), and 1 or 4 otherwise, so ν_2 = 0, ν_3 = 1 and
  |U ∩ P*| = (T + 1)/3.
- U_{≥2} contains no dual line, and |U| − (q/3 + ½)(q+1) = (5q−9)/6 > 0.
- U_{23}: fold 1, margin 3q/2 − 7/2.

For C = 4..8 every Ball row of the LP at s = 2q holds at the S_q type, with minimum margin +0.75(q+1) (C = 4,
q = 27) up to more than +2.7(q+1) (C ≥ 5). This was checked for r = 3, 5, ..., 15 (`out/twograph_rows.out`). The
margins are quadratics in q with positive leading coefficient, or the constant (5q−9)/6 per (q+1) at C = 4. With the
true fold, every W ⊂ {1..4} has margin ≥ +0.75(q+1) at q = 27 and ≥ +0.82(q+1) at q = 243 (`out/axioms_on_sets.out`).

Theorem 1. Let Σ be any finite first-order system over the reals: a fixed number of count variables, polynomial
(in)equalities in q and these variables, satisfied by the counts of every (1..C)-set in every plane of order q, for
some C ≥ 4. Add any of the type-A axioms (B), (Ball_W) for every W ⊂ {1..C} unconditionally (the congruence-based dual-line
applicability test `full_possible` is dropped, since gcd and congruence conditions are not semialgebraic in real q),
and (Ball_true for U_{≥2}). Replace each fold ceiling by its exact LP value, which gives a weaker but semialgebraic
row. (Review check: with all rows included unconditionally, the S_q margins are unchanged, minimum +0.75(q+1).) Then the augmented system is feasible for all
sufficiently large real q, and in particular at every large prime p (at s = 2p).

Proof. By Lemmas 3.1–3.2 the counts of S_q satisfy the system at every q = 3^r with r odd. The S_q-margins hold
with the ceilings, hence also without them. The set of real q for which the system is feasible is semialgebraic
(Tarski–Seidenberg), so it is a finite union of points and intervals. It contains the unbounded sequence 3^r, so
it contains a ray [q0, ∞). ∎

Remarks.
(i) S_q is a (1..C)-set for every C ≥ 4, and 2q lies in every C-window. So the theorem blocks the augmented route for
every cap C, not only C = 4.
(ii) Systems whose variable set grows with q (full point-profile LPs) are outside the first-order form. W19 Cor. 1
covers their type-aggregated versions.
(iii) Theorem 1 does not cover Ball_true for other W, or any axiom whose input is a min/max over points, unless the
system carries an extremal variable. With such a variable, the one-point identity of §1 shows the axiom is again
satisfied by S_q: max b_1 − mean b_1 = 0.95 and 0.99 at q = 27 and 243.

What a successful axiom must do. It must be false on S_{3^r} for infinitely many r. Among counting-level
statements this needs, for example:
- a Ball-type excess κ > (4q/3 − 1)/(q+1) ≈ 4/3 at fold t ≈ q/3 (E_U of S_q is 4q/3 − 1), so that S_q violates it;
- for the C = 4 lower half at primes, κ > ~2.4 (W28-p6: 3.3–4.7 times Ball);
- κ = Θ(p) for C ≥ 5. Theorem 2 shows this is false.

## 4. Theorem 2: the best possible fold–size theorem cannot cut the C ≥ 5 interior

Lemma 4.1 (SOLID, standard). Fix α ∈ (0,1). For p large there is a line-free t-fold blocking set B of PG(2,p) with
t ≥ αp and |B| ≤ t(p+1) + O(p^{3/2}(log p)^{1/2}).

Proof. Take B random with density ρ = α + 3√(log p / p). By Chernoff and a union bound over the N lines, every line
has (p+1)ρ ± 2√((p+1) log N) points. So t ≥ αp, no line is full, and |B| = ρN + O(p√log p). The bound is uniform in
t ≤ (1−δ)p by monotonicity: a t′-fold set with t′ ≥ t is also t-fold. ∎

Explicit sets (DATA, `tfold_constructions.py`). Random sets followed by greedy deletion (fold kept and line-free)
reach these excesses. Caution (review): these folds 0.375–0.417p are the folds of the inapplicable U_{≥2} rows, not of
the rows that actually apply in the lower window, which have small folds:

| p | t ≈ 0.375p | t ≈ 0.40p | t ≈ 0.417p |
|---|---|---|---|
| 101 | 0.084p² | 0.085p² | 0.085p² |
| 151 | 0.075p² | 0.075p² | 0.075p² |
| 211 | 0.068p² | 0.068p² | 0.068p² |

The external points of a conic give a line-free ((p−1)/2)-fold set of size exactly ((p−1)/2 + ½)(p+1) (checked at
p = 11, 13, 31, 61, 101). So Ball's bound is attained at t = (p−1)/2 (classical).

Theorem 2. Let g*(t,p) be the minimum size of a line-free t-fold blocking set of PG(2,p). Let C ≥ 5, ε > 0 and s in
the window with F(s) ≥ εp². If every applicable row W has min_t |U_W| − t_W(p+1) ≥ c p² with c = c(C, ε) > 0 (this
is a hypothesis; DATA: the minimum over `centre_rows.out` is 0.015p²), then adding |U_W| ≥ g*(t_W, p) for every W,
which is the strongest true statement of this shape, does not make the LP infeasible at s once p ≥ p0. This is an
asymptotic and conditional statement only.

Proof. By Lemma 4.1, g*(t,p) − t(p+1) = o(p²) uniformly for t ≤ (1−δ)p. ∎

Finite p (corrected in review). At p = 101 and the C = 5 centre (s = 255), the moment LP forces E ≥ 1095.8 for
U_{≥2}, and a 39-fold line-free set with excess 971 exists; but the U_{≥2} row is inapplicable at s > 2p+1, so this
comparison says nothing. For the low-fold rows that do apply in the lower window, the reviewer's random+greedy sets at
p = 101 reach excess 5.8p (t = 8) and 6.2p (t = 10), more than the LP slack 1.49p (C = 7, s = 240, W = {3..7}) and
2.94p (C = 8, s = 263, W = {3..8}). So a finite-p optimal fold–size theorem is not excluded; with c ≈ 0.015 the
crossover cp² > p^{3/2}√log p is astronomically large.

Asymptotic scaling (HEURISTIC-strong). In u = t/p², σ = s/p the moment LP converges to a fixed limit LP. The p²
coefficients in the table are stable over p = 101 → 10007 (0.107 → 0.104 for C = 5, U_{≥2} excess).

## 5. Type B (structural) axioms

What S_q violates (SOLID).
- graph(x³) ⊂ S_q is a q-point transversal determining {u² : u ≠ 0}, that is (q−1)/2 directions. At primes,
  Lovász–Schrijver (Rédei) gives ≥ (p+3)/2 for non-linear graphs.
- The load-4 level sets of S_q in a parallel class are cosets of the index-3 subgroups Im(x³ ∓ mx) (W32-vosper
  Prop. K). They have |A + A| = |A|, against Cauchy–Davenport.
- S_q does not violate Stevens–de Zeeuw on any S-anchored configuration (W30-incidence Lemma G: bounded line degree
  never violates SdZ), nor on load-level classes (W30 Prop. 5: max SdZ ratio 0.62).

Why these axioms do not enter a bounded-type LP (HEURISTIC, three mechanisms; each one is a finished lead elsewhere).
1. Rédei/Szőnyi. Their conclusion is a lower bound on the directions of a chosen sub-configuration. The LP would
   have to force the existence of a ≈ p-point transversal with few directions. In actual prime sets the maximum
   number of undetermined directions over all transversals is ≤ 3 (W31-directions, about 3,300 flags), so the
   bound is satisfied with slack ≈ p/2. The inequality points the wrong way, and no count of bounded type equals
   "number of directions of the best transversal".
2. Cauchy–Davenport/Vosper. CD bounds the support |A+B| of the grid-to-third-class map from below. Counts give
   Σ r_N = |A||B| and the energy Σ r_N², which gives only support ≥ |A|²|B|²/E. A contradiction would need a forced
   upper bound on the support, i.e. forced super-random energy. The moment identities force only the random-level
   lower bound on energy (W30-sumproduct, "Additive energy as a NO lever").
3. SdZ/Rudnev/BKT. Every load class forced by the window is dense: t_j ≍ p² in the interior, outside the SdZ range
   m^{−2}n^{13} ≪ p^{15}. Dense classes are governed by Vinh = expander mixing, which holds in every plane. Sparse
   classes defined by extreme profiles can be emptied by the LP, and S-anchored ones obey SdZ automatically
   (W30-incidence, Lemma G).

One-point absorption (the common feature). Ball_true, Rédei and CD all conclude that some local object is extreme:
a point with many tangents, a transversal with many directions, a large sumset. Added to an aggregated LP such an
axiom is a disjunction over extreme local types with total weight ≥ 1. Feasible aggregated solutions spread their
mass over Θ(p²) local types with Θ(√p) fluctuations. Actual sets show this too: (max − mean) b_1 / √p ranges
0.23–1.04 over prime witnesses p = 7..151, against the 3/2 − τλ that Ball_true needs. Only exactly regular
configurations (two-character sets, Baer, unital: max − mean = 0) are excluded. These are precisely the
subfield objects that primality already forbids. (DATA in `out/axioms_on_sets.out`. The absorption claim for the
full profile LP was not run here; see W1-A03-T2 and DS2-a03lp for the base feasibility.)

## 6. Tests on actual sets (DATA, `axioms_on_sets.py`, `out/axioms_on_sets.out`)

Min Ball margin is min over all W ⊂ {1..C} with true fold in [1, q/2) and no dual line, of |U_W|/(q+1) − fold − ½.

| set | s/q | C | Blokhuis margin/(q+1) | min Ball margin (true fold) | (max − mean) b_1 |
|---|---|---|---|---|---|
| q = 9 Baer | 1.44 | 4 | −0.20 | −0.20 (W = {4}) | 0 |
| q = 9 Hermitian | 3.11 | 4 | +1.30 | +1.30 | 0 |
| q = 27 two-graph | 2.00 | 4 | +0.43 | +0.75 (W = {2,3,4}) | 0.95 |
| q = 243 two-graph | 2.00 | 4 | +0.49 | +0.82 | 0.99 |
| p = 7 cap 4 | 2.29 | 4 | +0.50 | +0.63 | 1.07 |
| p = 11 cap 4 | 1.91 | 4 | +0.25 | +0.25 (W = {4}) | 0.75 |
| p = 13 cap 5 | 2.23 | 5 | +0.57 | +0.93 | 3.01 |
| p = 17, 19 cap 5 | 2.6 | 5 | +0.94, +1.00 | +2.33, +2.55 | 4.05, 3.94 |
| p = 41 K5 | 2.41 | 5 | +0.86 | +2.93 | 4.03 |
| p = 59, 89, 139 K7 | 3.2–3.3 | 7 | +1.7 | +4.25, +5.23, +6.10 | 5.3, 8.4, 12.3 |
| p = 151 K8 | 3.99 | 8 | +2.46 | +10.54 | 9.75 |

Only the q = 9 Baer subplane violates a type-A axiom; the q = 9 Hermitian unital passes (+1.30). The p = 13 and
p = 17 cap-5 sets used here are not minimal. The q = 27 and 243 two-graph sets satisfy all of them
with margins of the same size as the prime cap-4 sets. At primes the margins grow with p (from 0.25 to 10.5), and
at the window interior they are Θ(p²) in the LP. Tangent regularity, (max − mean) b_1, does not separate char 3
from primes (corrected in review): in raw units p = 11 cap 4 has 0.75 and p = 7 has 1.07, which bracket S_q (0.95,
0.99); normalised by √q, S_27 has 0.18 against 0.23 for p = 11. Growth with √p is visible only for the C ≥ 5
witnesses. In any case it points the wrong way for a NO proof: one would need "cap C ⇒ regular tangent counts",
which the prime witnesses at small p contradict.

## 7. Which inequality would need to be stronger

1. Type A. Any counting-level inequality must fail on S_{3^r} (Theorem 1). Ball would need excess κ > 4/3 at fold
   ≈ q/3 to fail there, and κ ≳ 2.4 to close the C = 4 lower half at primes. W28-p6 found line-free t-fold sets
   with excess ≈ p (κ ≈ 1) at p = 13, so these are plausible-false. For C ≥ 5, κ would have to be Θ(p), which
   Lemma 4.1 shows is false. Blokhuis would have to be raised from 1.5p to (C + √(C² − 4C))p/2, the upper end of the
   window, for blocking sets with ≤ C points per line; that is the NO statement itself.
2. Type B. One needs a theorem that forces, from bounded loads alone, a sub-configuration of size about p on which a
   prime bound bites. Examples: a transversal with ≤ (p+1)/2 directions, a level set A with |A + A| < 2|A| − 1, or a
   point–line configuration in the SdZ range with super-random incidences. That is the missing step "bounded loads ⇒
   intermediate-scale structure", which waves 30–32 also reached.

Best obtainable bound from this LP: no improvement on c ≥ 4 for large p. At finite p it removes s < 3(p+1)/2
(5–6% of the C ≥ 5 window) and O(√p) lower-end sizes of the C = 4 window relative to the bare moment LP (4/50 at
p = 101, 10/156 at p = 1009); relative to W1-A05 Thm 1 the gain is zero at p = 101 (W28-p6).

## 8. Files and compute

- `scripts/plane.py`: PG(2,q) for q prime and q = 3^r (copied from wave30_incidence).
- `scripts/exactlp.py`: exact rational two-phase simplex, Bland's rule.
- `scripts/moment_lp.py`: augmented LP, window scan, centre statistics → `out/moment_lp.out`.
- `scripts/centre_rows.py`: every applicable row at three sizes per (C, p) → `out/centre_rows.out`.
- `scripts/twograph_symbolic.py`: Lemma 3.1–3.2 symbolic and incidence checks → `out/twograph_symbolic.out`.
- `scripts/twograph_rows.py`: S_q against every LP row, C = 4..8, r = 3..15 → `out/twograph_rows.out`.
- `scripts/axioms_on_sets.py`: type-A axioms with true folds on 14 sets → `out/axioms_on_sets.out`.
- `scripts/tfold_constructions.py`: conic exterior and random/greedy t-fold sets → `out/tfold_constructions.out`.

Compute: 1 core, nice 19, about 25 CPU-minutes in total. Most of it is the exact scan at p = 1009 for C = 7, 8 (cap 600 s per (C, p)); C = 8 at p = 10007 was stopped.

Citations. Blokhuis, "On the size of a blocking set in PG(2,p)", Combinatorica 14 (1994). Ball, "Multiple blocking
sets and arcs in finite planes", J. London Math. Soc. (2) 54 (1996) 581–593; primary unread, statement as in W28-p6
via arXiv 2512.24689. Lovász–Schrijver 1981; Szőnyi, "On the number of directions determined by a set of points in an
affine Galois plane", JCTA 74 (1996), cited from memory. Stevens–de Zeeuw 2017. Bruen–Fisher 1974 for S_q.

Novelty: the closed-form type of S_q is presumably in Bruen–Fisher (not checked); its mechanism is in W25 §3,
W30-sumproduct and W32 Prop. K. Theorem 1 is a corollary of W19-charfilter-barrier Thm 1 (new input: the S_q
margins). Theorem 2 (asymptotic, conditional) and the one-point identity for Ball_true were not found in the repo or
the literature read. The C = 4 numbers repeat W28-p6 in another form.

## 9. TRIED_LOG entry draft

### W33-sdp-prime-axioms — Moment LP/SDP augmented by prime-only axioms (Blokhuis, Ball t-fold, Rédei–Szőnyi, CD, SdZ) on derived configurations
- **Wave / dir:** wave 33, 2026-12-12_wave33_sdp_prime_axioms (memo.md; scripts/exactlp.py, moment_lp.py,
  centre_rows.py, twograph_symbolic.py, twograph_rows.py, axioms_on_sets.py, tfold_constructions.py; out/)
- **Direction:** NO (lower bound): attempted escape from W19-charfilter-barrier → barrier
- **Method & exact parameters:**
  - Exact rational LP: moment identities, plus Blokhuis s ≥ 3(p+1)/2, plus Ball rows Σ_{k∈W} t_k ≥ (t_W+½)(p+1)
    for every W ⊂ {1..C}. Folds are certified from the pencil identities with minimality; dual-line-freeness is
    certified conservatively.
  - Scan of all window sizes for C = 4..8 at p = 101 and 1009, strided at p = 10007. Centre excess of every
    applicable row.
  - Two-graph S_q: closed-form type (proof via F_3-linearity), margins for every axiom and row for r = 3..15, full
    incidence check at q = 27 and 243.
  - True-fold Ball for all W on 14 sets: q = 9 Baer and Hermitian, q = 27 and 243 two-graph, primes 7..151.
  - Random/greedy line-free t-fold sets at p = 101, 151, 211; conic exterior.
  - Under 30 CPU-min.
- **Outcome:**
  - SOLID: Theorem 1, a corollary of W19-charfilter-barrier Thm 1. S_q satisfies all type-A axioms: Blokhuis
    (q/2 − 3/2), Ball on U_{≥2} with floor and true fold q/3 ((5q−9)/6), all LP rows for C = 4..8, also with the
    applicability test dropped (review). So the augmented first-order system is feasible for all large real q, hence
    at large primes, for every C ≥ 4.
  - Theorem 2, asymptotic and conditional only. Applicable centre rows have slack 0.10p² (C = 5) and 0.07p² (C = 7);
    no applicable row at the C = 6, 8 centres; overall minimum 0.015p² (the 0.104/0.18/0.23/0.27p² figures are the
    inapplicable U_{≥2} row). Random line-free t-fold sets have excess O(p^{3/2}√log p), so asymptotically any true
    fold–size theorem is inert for C ≥ 5. The finite-p claim is refuted as stated: at p = 101 random+greedy sets
    reach excess 5.8p–6.2p (t = 8, 10), above the LP slack 1.49p–2.94p of the applicable low-fold rows.
  - Exact scan: Blokhuis removes s < 1.5p (5–6% of the C ≥ 5 windows). For C = 4, Ball rows remove only lower-end
    sizes relative to the bare moment LP, and nothing relative to W1-A05 Thm 1 at p = 101 (W28-p6); nothing for
    C ≥ 5. The C = 4 centre s ≥ 2p+2 has no applicable row.
  - One-point identity: Ball_true(U_{≥2}) ⇔ max_P ν_1(P) ≥ (t_1 + (3p+1)/2)/(p+1) (with the −1/(p+1) term in the
    mean form, corrected in review).
  - Data: tangent regularity does not separate char 3 from primes (raw p = 7, 11 values 1.07, 0.75 bracket S_q's
    0.95, 0.99). Only Baer violates a type-A axiom; the Hermitian unital passes (+1.30). The p = 13 and 17 sets used
    are non-minimal. S_q violates only the structural axioms: Rédei on graph(x³) with (q−1)/2 directions, and CD on
    its subgroup level sets.
  - ROUTE TO PROOF: no.
- **Why it stopped:** barrier. Counting-level prime axioms are satisfied by the char-3 two-graph family, so
  Tarski–Seidenberg still applies. For C ≥ 5 they are also Θ(p) too weak against Θ(p²) slack, and asymptotically any
  true version is too weak because of random t-fold sets. Structural axioms (directions, sumsets, incidences) have no bounded-type
  linear shadow: they need a forced ≈ p-size structured sub-configuration, which is the same missing step.
- **Untried variants:**
  - An LP with an explicit extremal variable (max tangent number) together with a stability theorem of the form
    "t-fold blocking set with near-regular pencil counts ⇒ subfield structure" at primes. It must fail on S_q, which
    has max − mean b_1 ≈ 1.
  - The exact profile LP (with pair rows) plus Ball_true as a disjunction, at p = 13..31, to measure absorption
    directly.
  - A literature check of Szőnyi's k < p direction theorem and of multiset versions of Ball's bound.
