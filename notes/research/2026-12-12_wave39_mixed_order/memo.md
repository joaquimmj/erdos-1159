# Wave 39 (mixed order): the chain Prop 4.1 → Ball t-fold → direction rigidity, applied to the dual set U

Date: 2026-12-12. Branch dev. Lens id: W39-mixed-order.

Status: research memo, reviewed (review.md; deepening in deepen.md, reviewed in review_deepen.md); NO as a route: |U| is pinned by the moments up to t3 (W37-recombine Prop A1), Ball with the s-determined fold repeats W37 A1, Ball with the set's own fold gives only a conditional cut (k ≤ 1 is elementary in every plane of order ≥ 8; "r = 2 ⇒ k = 0" open), and LS saturation on U is generic.

*Review corrections applied (review.md E1–E7).*

**No route.** At the centre of the cap-4 window, the moment
identities alone fix |U| up to one free parameter (the number t3 of 3-secants; already explicit in W37-recombine
Prop A1). In that range, Prop 4.1 and Ball's t-fold bound with the fold ⌈T/3⌉ determined by s are strictly weaker
than this trivial pinning (a repeat of W37-recombine A1). Ball with the set's own fold gives a conditional cut (§2,
review R2; deepen.md). Direction rigidity on U carries no size information, and the
Lovász–Schrijver bound is attained on U at primes, never violated.

Read before writing: `notes/research/BARRIERS_INDEX.md` (all rows), `TRIED_LOG.md` entries W28-p6-cap4prime,
W28-p3-char0, W31-directions, W35-pseudorandom, W37-mine-blocking; memos
`2026-12-12_wave31_directions/memo.md`, `2026-12-12_wave37_mine_blocking/memo.md` (§0–2),
`2026-12-12_wave35_pseudorandom/memo.md` (Prop 4.1), `2026-12-12_wave33_type1n_primepowers/memo.md` (Theorem A).

Labels: **solid** = proved here or a cited theorem applied within its hypotheses; **data** = computed, scripts in
`scripts/`; **heuristic**; **refuted**.

## 0. Summary

Notation: S is a (1..C)-set in PG(2,q) (every line meets S in 1..C points), s = |S|, x_L = |L ∩ S|,
t_i = #{L : x_L = i}, N = q²+q+1, T = s−q−1. U = {L : x_L ≥ 2}. The tangent lines are the lines of load 1. Write
τ_P for the number of tangents through P ∈ S, and n_Q = #{L ∈ U : Q ∈ L}. For C = 4 write s = 2q+u.

1. **Pinning (solid, elementary; a restatement of W37-recombine Prop A1, spectrum form |U| = Q2 − Q3 + t4).** For C = 4, t2 + t3 = F(s) and t3 + 3t4 = D(s), where F and D depend only on s
   and q. Hence |U| = F + (D − t3)/3: |U| is an affine function of t3 alone. It lies in the interval
   I(s) = [(2F+D)/3, F + D/3], whose width is F/3 ≈ q at the centre. An inequality |U| ≥ f contradicts the moments iff
   it forces t3 < 0, and |U| ≤ g contradicts them iff it forces t2 < 0. The lens target ("|U| ≥ f(p) contradicting
   Σ C(x_L,2) = C(s,2)") is therefore the statement "t3 < 0" in disguise: circular, as in W31 Prop 2.1.
2. **Prop 4.1 and Ball with the s-determined fold ⌈T/3⌉ are dominated at the centre (solid; repeat of W37-recombine
   A1, BARRIERS rows W28-p6, W33, W37).** The lower end of I(s) exceeds Prop 4.1's bound
   s(s−1)/12 by exactly F/2. It exceeds Ball's bound (t+½)(p+1), t = ⌈T/3⌉, by at least (p − (u²−5u+11))/6. So this
   bound cuts no value of t3 when (u − 5/2)² < p − 4.75. Exhaustive check for 5 ≤ p ≤ 1009: 5,310 window sizes where
   the script's bound cuts something (5,294 with Ball's hypothesis t < p/2 enforced), **0** of them in that central
   band. With the set's own fold ⌈T/3⌉ + k, Ball does cut at the centre conditionally (§2, R2).
3. **U is above every t-fold stability range for 1 ≤ u ≤ 6 (solid).** With t = ⌈T/3⌉, |U| ≥ (t+1)p + ((7u−u²)/2 − 3)/3. That is
   ≥ (t+1)p for 1 ≤ u ≤ 6 (for other u the bound is negative, though small). Ball's dichotomy, Blokhuis–Lovász–Storme–Szőnyi and Ferret–Storme–Sziklai–Weiner all work
   below (t+1)p, or below t + c < (p+3)/2.
4. **The premise "tangent lines have bounded degree at points of S" is false for C = 4 (solid + data).**
   τ_P = (3q + 4 − s − e_P)/3, where e_P = 2n_2(P) + n_3(P) is the local defect, so τ_P ≈ q/3 at the centre. Data:
   mean τ = 8.70 at q = 27 and 26.68 at q = 81 (the S_A sets), and 4 at p = 11. What is bounded on average is the
   defect: mean e_P ∈ [3F/s, 4F/s] ≈ [4.5, 6]. The congruences e_P ≡ −(s−1) and e_Q ≡ −T (mod 3) are the known mod-3
   structure (W28-p1).
5. **Directions of U (solid + data).**
   - (a) All dual directions are determined, for a trivial reason: |U| − max_Q n_Q > q on every set tested. The only
     exception is the Baer subplane, where U has just 13 lines.
   - (b) The weighted version is uniform mod p on every parallel class (W37 Lemma W).
   - (c) Dual transversals: from U, pick through each point X of a tangent line m (except one point R) one U-line.
     Lovász–Schrijver gives at most (p−3)/2 undetermined dual directions for a non-concurrent choice. CP-SAT optimum
     over non-concurrent choices on random flags: p = 7: 2,2,2,2,2,2 (LS max 2); p = 11: 4,3,4,3,3,3 (max 4);
     p = 13: 5 ×6 (max 5); p = 17: 7 ×6 (max 7, optimal by LS). The p = 13 and 17 sets are C = 5 witnesses
     (q13_cap5, q17_cap5), not cap-4 sets; p = 31 is a C = 6 set. At q = 9 the S_A set gives 5 on 3 of 6 flags
     (5,5,3,3,3,5) and the unital gives 5 ×6, against 3 at primes of the same size class: the subfield count 9 − 4.
   - Control (review): random sets of 34 lines in PG(2,7) (same size as U, no S behind them) also reach ν = 2 =
     ceiling on 6/6 flags. Saturation is generic for dense line sets.
   - (d) So at primes, U attains the LS ceiling; by the LS equality case it contains a dual copy of the graph of
     x^{(p+1)/2}. U never violates the ceiling, and random line sets saturate it too, so the rigidity yields no
     constraint on S and the sub-configuration carries no information.
6. **No separation between primes and 3^r through |U| (data).** Write θ = t3/F ∈ [0,1] for the position of |U| in I(s).
   Prime cap-4 sets (p = 5, 7, 11 only; local search at p = 5, 7) have θ from 0.25 to 1.00 (p = 11 witness: t2 = 0, θ = 1). The q = 9 local-search sets have θ from
   0.11 to 0.89. The two-graph sets S_A(3^r) sit at θ = 0.64, 0.66, 0.66 (q = 9, 27, 81). So no inequality in (s, q, |U|)
   alone separates primes from 3^r.

**ROUTE TO PROOF: no.** |U| carries exactly one integer of information beyond s (namely t3). Both ends of the allowed
range are approached at primes and at 3^r. The prime-only tools on U (Ball, LS) are either dominated by the moment
identities at the centre (Ball with the s-determined fold), give only a conditional cut whose k = 0 branch holds for
S_A(3^r) and the prime witnesses (Ball with the set's own fold), or are saturated without contradiction (LS).

## 1. Pinning of |U| (C = 4)

**Proposition 1 (solid).** Let S be a (1..4)-set in a projective plane of order q (any plane), s = |S|. Put

- F(s) = 2s(q+1) − C(s,2) − 2N,
- D(s) = C(s,2) − s(q+1) + N.

Then t2 + t3 = F, t3 + 3t4 = D, |U| = F + t4 = F + (D − t3)/3 and t1 = N − |U|. Hence

  (2F + D)/3 ≤ |U| ≤ F + D/3, with |U| = (2F+D)/3 iff t2 = 0 and |U| = F + D/3 iff t3 = 0.

*Proof.* The three moment equations are Σt_i = N, Σ i t_i = s(q+1) and Σ C(i,2) t_i = C(s,2). Take the following linear combinations:

- t2 + t3 = −2N + 2s(q+1) − C(s,2). Check the coefficients: on t1: −2+2 = 0; on t2: −2+4−1 = 1; on t3: −2+6−3 = 1;
  on t4: −2+8−6 = 0.
- t3 + 3t4 = N − s(q+1) + C(s,2). On t1: 1−1 = 0; on t2: 1−2+1 = 0; on t3: 1−3+3 = 1; on t4: 1−4+6 = 3.

Then |U| = t2+t3+t4 = F + t4 and t4 = (D − t3)/3. The bounds follow from 0 ≤ t3 ≤ F. ∎

In s = 2q+u:

- F = (6q + 5u − 4 − u²)/2. This is the W28-p3 identity 2(t2+t3) = 5s − 4q − 4 − (s−2q)².
- D = q² + qu − 2q + (u²−3u)/2 + 1.
- Lower end L(s) = (2F+D)/3 = (q² + (u+4)q + (7u−u²)/2 − 3)/3.
- Upper end (3F+D)/3 = (q² + (u+7)q + 6u − u² − 5)/3.

Checks against the computed sets: S_A(27) has u = 0, I = [278, 304.33] and |U| = 287. The script asserts `pin_ok` on
every C = 4 set in the table.

Novelty: none. An immediate combination of two identities already in the repo (W28-p3: t2+t3; W28-p6: 3|U| = T(q+1)+q+2t2+t3),
and the consequence "|U| ⟺ t3" is already explicit in W37-recombine Prop A1 (spectrum form: |U| = Q2 − Q3 + t4).
Proposition 1 is a restatement.

**Corollary 1 (solid, logic).** For a fixed slice (q, s) in the window, the following are equivalent:

- an inequality |U| ≥ f contradicts the moment identities;
- f > F + D/3;
- the inequality forces t3 < 0.

Symmetrically, |U| ≤ g contradicts them iff it forces t2 < 0. So the lens goal is equivalent to NO on that slice, with
nothing in between. Any proof of such an f is a proof that no (1..4)-set of size s has t3 ≥ 0, i.e. that none exists.
It cannot be an intermediate step. Integrality adds only t3 ≡ D (mod 3).

## 2. Prop 4.1 and Ball's bound against the pinning

**Lemma 2 (solid; scope: Ball applied with the fold ⌈T/3⌉ determined by s; (ii) is a restatement in |U| coordinates
of W37-recombine A1, "centre untouched, slack (5/2−r)p", cf. BARRIERS rows W28-p6, W33, W37).** Let C = 4, q = p > 3 prime, s = 2p + u in the window, T = p − 1 + u ≥ 6, t = ⌈T/3⌉. Then:

- (i) L(s) − s(s−1)/12 = F/2 ≥ 0, so Prop 4.1 (W35-pseudorandom) is never better than the pinning.
- (ii) L(s) − (t+½)(p+1) ≥ (p − (u² − 5u + 11))/6. So Ball's bound restricts t3 only when (u − 5/2)² ≥ p − 4.75, i.e.
  only in the two outer bands of the window, whose half-width is about √(6p).
- (iii) L(s) − (t+1)p ≥ ((7u − u²)/2 − 3)/3, which is ≥ 0 for 1 ≤ u ≤ 6.

*Proof.*

- (i) Substitute s = 2p+u in L and in s(s−1)/12 = (4p² + (4u−2)p + u² − u)/12; the difference is
  (6p + 5u − u² − 4)/4 = F/2. (Check: q = 7, s = 16: 31 − 20 = 11 = 22/2; q = 27, s = 54: 278 − 238.5 = 39.5 = 79/2.)
- (ii) t ≤ (T+2)/3 = (p+u+1)/3, so (t+½)(p+1) ≤ (2p² + 2up + 7p + 2u + 5)/6. Also
  L = (2p² + 2(u+4)p + 7u − u² − 6)/6. Subtracting gives the claim.
- (iii) t+1 ≤ (p+u+4)/3, then subtract. ∎

Exhaustive check (`scripts/ball_vs_pin.py`, `data/ball_vs_pin.json`): all primes 5 ≤ p ≤ 1009 and every window size s,
meaning an admissible t3 ∈ [0,F] with t3 ≡ D (mod 3), t4 ≥ 0 and t1 ≥ 0 exists. The script uses
min((t+½)(p+1), (t+1)p) (Result A form), not only the (t+½)(p+1) of Lemma 2, and enforces only 2 ≤ t < p, while
(t+½)(p+1) needs t < p/2. With 2 ≤ t < p: the bound removes some admissible t3 at 5,310 (p, s) pairs and all of them
at 2,269. With t < p/2 enforced (review): 5,294 and 2,259. In both cases 0 in the central band. The fully killed pairs are window-edge sizes, largely already excluded
by W1-A05 and W28-p6/W37, and I claim nothing new. Inside the band (u − 5/2)² < p − 4.75 it removes **nothing**,
for every p.

Examples of u-values where Ball cuts: p = 13: u ∈ {−6,−5,−4,−2,7,10,11}; p = 1009: 25 values of u ≤ −32 and 25 values
of u ≥ 37 (window u ∈ [−75, 80]).

Consequence (solid): with the s-determined fold ⌈T/3⌉, the first two links of the chain (Prop 4.1 → Ball on U)
contribute nothing at the centre beyond Proposition 1 (repeat of W37-recombine A1). By (iii), U sits at or above
(t+1)p for 1 ≤ u ≤ 6. All prime-only theorems on t-fold blocking sets that
yield structure need |B| < (t+1)p (Ball 1996 dichotomy), or t + excess < (p+3)/2 (BLSS; FSSW, W37 B9–B10), or t ≤ 3p/8
with small excess (Blázsik–Héger–Szőnyi; W37 B8). Here t ≈ p/3 and the excess over tp is about 2p, so none of them
applies.

**R2 (review; reviewer-data, solid mod Ball): Ball with the set's own fold.** The actual fold of U is attained off S
and equals ⌈T/3⌉ + k exactly when min_{Q∉S} e_Q = r + 3k, r = (−T) mod 3 (k ≥ 1 occurs: ls_q5 seed0, ls_q7 seed1,
ls_q9 seeds 1, 5). Over 11 ≤ p ≤ 1009, the central band (u−5/2)² < p − 4.75, with t_S < p/2:
- k = 2: Ball removes every admissible t3 at all 6,586 central pairs (mostly already an averaging consequence);
- k = 1: Ball cuts t3 beyond the averaging bound at all 6,598 central pairs, and removes every t3 at 654 pairs (all
  r = 2, in the outer part of the central band). Examples: p = 1009, u = 2: t3 ≤ 2017 → 1510; p = 101, u = 0: 94 → 40.

So at central sizes either some Q ∉ S has e_Q = r (fold ⌈T/3⌉), or t3 is bounded well below what the moments and
averaging allow. Not a route: the fold = ⌈T/3⌉ branch is satisfied by S_A(9, 27, 81), q7_cap4 and q11_cap4, so there
is no separation and the Tarski barrier still applies. Deepening (deepen.md, review_deepen.md): k ≤ 1 is elementary in
every plane of order ≥ 8 for 1 ≤ u ≤ 6; "r = 2 ⇒ k = 0" is open and not derivable from moments + averaging + line
counts + Ball (excluded at 4 of 330 pairs with 1 ≤ u ≤ 6).

## 3. Tangent degrees and defects (C = 4)

**Lemma 3 (solid; hypothesis: S blocking, i.e. n_0(Q) = 0, used for n_Q).** For P ∈ S let n_i(P) be the number of lines through P of load i, and e_P = 2n_2(P) + n_3(P). Then

- τ_P = n_1(P) = (3(q+1) − (s−1) − e_P)/3;
- Σ_P e_P = 4t2 + 3t3 ∈ [3F, 4F];
- e_P ≡ −(s−1) (mod 3).

For Q ∉ S, with e_Q = 2n_2(Q) + n_3(Q):

- n_Q = (T + e_Q)/3;
- Σ_{Q∉S} e_Q = 2t2(q−1) + t3(q−2);
- e_Q ≡ −T (mod 3).

*Proof.* Use n_2 + 2n_3 + 3n_4 = s−1 (through P) or = T (through Q), together with Σ n_i = q+1. Then double count. ∎

So τ_P ≈ q/3 at the centre. The premise of the lens, that the complement of U has bounded degree at each point of S,
fails for C = 4. What is bounded is the mean defect, mean e_P ∈ [3F/s, 4F/s] → [4.5, 6].

The congruences are the mod-3 structure of W28-p1 ("automatic for C = 4"). Since (s−1) − T = q, both residues vanish
only when 3 | q. At primes, therefore, every point of S has e_P ≥ 1, or every point off S has e_Q ≥ 1. Summing gives
2t2 + t3 ≳ q, which Proposition 1 already implies (t2 + t3 = F ≈ 3q). This is a repeat of W28-p1 and W28-p6 case B.

Data (`data/table.txt`):

- S_A(3^r) has e_P = 4 at all but two points and τ_P = q/3 there: τ = 1/8.70/9 at q = 27 and 1/26.68/27 at q = 81
  (min/mean/max).
- The p = 11 cap-4 witness has e_P = 4 and τ_P = 4 at **every** point, the same local profile as S_A.
- For the C ≥ 5 witnesses (p = 13..101) τ_P is indeed small (means 1.3–8.9, max ≤ 16). But there the moments leave
  C − 3 ≥ 2 free parameters, and the LP range of |U| has width ≈ 0.3–0.5·|U| (table column LP).

## 4. Direction theory on U

**(a) Triviality (solid).** If Q* is chosen as the dual line at infinity, the dual affine part of U has |U| − n_Q
points. When this exceeds q, every dual direction is determined (pigeonhole on the q parallel lines). Data: true on
every set tested except Baer(9), where |U| = 13. Unweighted direction counting on U is therefore empty.

**(b) Weighted (solid, W37 Lemma W).** On a dual parallel class M (a line M through Q ∉ S), the weighted count
Σ_{L ∋ X, L ≠ M} (x_L − 1) equals s − x_M for X ∈ S ∩ M and T + 1 − x_M for X ∉ S. These differ by s − T − 1 = q, so
every class is uniform mod q. Again empty.

**(c) Dual transversals (data, with LS solid).** Take a flag (m, R): m a tangent line (so m ∉ U) and R ∈ m. A dual
transversal chooses, for each X ∈ m \ {R}, one line L_X ∈ U through X. A line M ∋ R, M ≠ m, is an *undetermined dual
direction* iff the q lines L_X meet M \ {R} in q distinct points. In dual coordinates this is exactly W31's ν with the
roles of S and U exchanged.

- If q = p is prime and the L_X are not concurrent, Lovász–Schrijver gives ν_U ≤ (p−3)/2.
- Equality holds iff the dual graph is affinely equivalent to x^{(p+1)/2}.
- Concurrent choices (through Z) exist iff ZX ∈ U for all X ∈ m \ {R}; they then give p−1 undetermined directions.

`scripts/nu_dual.py` maximises ν_U over non-concurrent transversals (CP-SAT, 1 worker, 15 s per flag, 6 random flags
per set; `data/nu_dual.txt`):

| set | q | ν_U per flag | LS max (non-linear) | concurrency points per flag |
|---|---|---|---|---|
| results/q7_cap4 | 7 | 2 2 2 2 2 2 (opt) | 2 | 1 2 0 1 0 0 |
| results/q11_cap4 | 11 | 4 3 4 3 3 3 (opt) | 4 | 0 |
| results/q13_cap5 | 13 | 5 5 5 5 5 5 (opt) | 5 | 1–2 |
| results/q17_cap5 | 17 | 7 ×6 (= LS max, hence optimal) | 7 | 4–7 |
| S_A(9) | 9 | 5 5 3 3 3 5 (opt) | (3 at primes) | 0–1 |
| unital(9) | 9 | 5 ×6 (opt) | (3) | 3 |
| Baer(9) | 9 | 0 ×6 (U too small to choose) | (3) | 0 |
| S_A(27) | 27 | not resolved (no positive solution found in 15 s or 90 s) | (12) | 0–1 |
| anneal_p31_C6 | 31 | not resolved (90 s) | 14 | 5–7 |

Readings:

- **(data)** At every tested prime the optimum equals the LS ceiling on most flags. By the LS equality case
  (solid, cited), U then contains, dually, an affine image of the graph of x^{(p+1)/2}: q lines of U, one through each
  point of m \ {R}, forming a dual projective-triangle configuration.
- **(data)** At q = 9 the ceiling is exceeded (5 > 3), reaching the F_3-linear count 9 − 4. So the dual direction
  statistic separates p from 3^r only through LS itself.
- **(solid, logic)** A contradiction from LS needs a non-concurrent transversal with ν_U ≥ (p−1)/2. That never
  exists, by LS, whatever S is. So, as in W31 Prop 2.1, the mechanism "S a (1..4)-set ⇒ such a transversal exists" is
  equivalent to NO.
- The data show the opposite tendency to W31 on S. U offers about q/3 choices per fibre, so it is maximally flexible
  (ν_U at the ceiling), whereas S is rigid (ν_S ≤ 3). Neither forces a violation.

**(d) What direction theory could give.** A size inequality on U from direction theory would be of Rédei/Blokhuis type:
a set of N_U dual points with few determined directions. U has ≈ q²/3 points, far outside the range |B| ≤ q + O(1)
(Rédei, LS; Szőnyi extension for q − ε points with ε ≲ √q/2) or |B| ≈ kq with k-fold uniform directions (BBM, W31-bbm: needs ≈ 2p/3
pure directions; on U, pure directions would mean n_X constant along a whole dual class). From Lemma 3,
n_X = (T + e_X)/3 for X ∉ S. A pure dual direction therefore means constant defect e along q − x_M points of a line.
That is a local (1,4)-type condition, which the mod-3 congruence forbids at primes only when its residue is nonzero.
This returns to W28-p1. Not pursued further.

## 5. Position of |U| inside I(s): no separation (data)

θ = t3/F (0 = top of I, |U| = F + D/3; 1 = bottom, t2 = 0):

| family | q | θ values |
|---|---|---|
| prime cap-4, repo witnesses | 7, 11 | 0.59, 1.00 |
| prime cap-4, local search (6 + 6 seeds, duplicates kept; p = 5, 7 only) | 5, 7 | 0.25, 0.44 ×4, 0.53; 0.32, 0.41, 0.43, 0.53, 0.55 ×2 |
| q = 9 local search | 9 | 0.11 ×2, 0.32, 0.36 ×2, 0.89 |
| two-graph S_A(3^r) | 9, 27, 81 | 0.64, 0.66, 0.66 (t2 = q, t3 = 2q−2, t4 = (q−1)(q−3)/3 at these q) |
| Baer, unital | 9 | F = 0 (type (1,4), I(s) is a point) |

The bottom end θ = 1 (t2 = 0) is attained at the prime p = 11. Values near both ends occur at q = 9. The 3^r
construction sits in the middle. Any inequality on |U| that holds at 3^r and fails at primes would have to cut θ in
a q-dependent way that is invisible here (heuristic; the prime cap-4 data stop at p = 11 because c(PG(2,13)) = 5).

## 6. Verdict and what would be needed

- Links 1–2 of the chain (Prop 4.1, Ball on U with the s-determined fold) are dominated by Proposition 1 at the
  centre (Lemma 2, solid, repeat of W37-recombine A1; zero gains in the central band for all p ≤ 1009). Ball with the
  set's own fold gives only the conditional cut R2, whose k = 0 branch holds S_A(3^r) and the prime witnesses.
- Link 3 (direction rigidity on U) is either trivial (a, b) or saturated (c; random line sets saturate too): LS is attained on U at primes, with the
  x^{(p+1)/2} equality configuration. A violation is impossible by the theorem itself, so any mechanism producing one
  is equivalent to NO (Corollary 1 and §4(c), solid as logic).
- The only information in |U| beyond s is t3 (Proposition 1). No inequality in t3 separates the prime data from the
  3^r data (§5).
- To make progress, the needed statement must be about the *distribution* of the defects e_P, e_Q (where they sit,
  i.e. which 2- and 3-secants occur), not about counts. That is the missing step
  "bounded loads ⇒ intermediate-scale structure" again, applied to the defect configuration
  D2 ∪ D3 (F ≈ 3q lines). It covers all points off S, or all points of S, at primes (Lemma 3), and W28-p6 already
  bounds it with Blokhuis/Ball.

ROUTE TO PROOF: **no** — |U| is pinned by the moments up to t3 (W37-recombine A1), Ball with the s-determined fold and
Prop 4.1 are weaker than that pinning at the window centre, Ball with the set's own fold gives only a conditional cut,
and Lovász–Schrijver on U is saturated rather than violated (generically), so the chain yields no inequality that a (1..4)-set
at a prime could fail.

## 7. Scripts and data (one core, nice 19; total compute about 20 CPU-minutes)

- `scripts/plane.py`: GF(q) for prime powers (irreducible polynomial found by search) and the PG(2,q) incidence matrix.
- `scripts/metrics.py`: per-set statistics (t-vector, |U|, LP range of |U| under the moments, Prop 4.1, Ball, (t+1)q,
  τ_P, e_P, n_Q, e_Q, concurrency points, triviality of dual directions, pinning check for C = 4).
- `scripts/sets.py`: S_A(3^r) (W33 Theorem A with Q = 3), Baer subplane, Hermitian unital, local search.
- `scripts/gen_ls.py`: local-search (1..C)-sets, stored in `data/ls/`. The q = 9 coordinates use the GF(9) model of
  `plane.py`: GF(3)[x]/(x² − x − 1), i.e. x² = x + 1 (checked to be a field by the review).
- `scripts/table.py` → `data/table.txt`, `data/table.json`.
- `scripts/ball_vs_pin.py` → `data/ball_vs_pin.json` (Lemma 2 check, 5 ≤ p ≤ 1009).
- `scripts/nu_dual.py`, `scripts/run_nu.py` → `data/nu_dual.txt`, `.json`; `scripts/run_nu27.py` →
  `data/nu_dual_27_31.txt`.
- Witnesses read from the repo: `results/q7_cap4.txt`, `q11_cap4.txt`, `q13_cap5*.txt`, `q17_cap5.txt`,
  `q19_cap5.txt`; wave30_incidence p31 C6; wave32 p37 cap 5 and p47 cap 6; sweep_p41_151 p41 K5, p59/p71/p101 K7.

Limitations:

- ν_U is only resolved for q ≤ 17. At q = 27, 31, CP-SAT found no positive non-concurrent solution within 90 s; this is
  not evidence either way.
- The prime cap-4 data are necessarily limited to p ≤ 11.
- Non-Desarguesian planes (GTF(27)) were not computed here, although Proposition 1 holds in every projective plane.

## 8. TRIED_LOG entry draft

### W39-mixed-order — Chain Prop 4.1 → Ball t-fold → Lovász–Schrijver/Rédei direction rigidity on the dual set U = {x_L ≥ 2}
- **Wave / dir:** wave 39, `2026-12-12_wave39_mixed_order/` (memo.md; scripts/plane.py, metrics.py, sets.py,
  gen_ls.py, table.py, ball_vs_pin.py, nu_dual.py, run_nu.py, run_nu27.py; data/table.*, ball_vs_pin.json,
  nu_dual*.txt/json, ls/)
- **Direction:** NO (lower bound): reduction analysis + data
- **Method & exact parameters:**
  - Pinning identities for C = 4 (Prop 1).
  - Comparison of Prop 4.1 and Ball (t+½)(p+1) with the pinning for all window sizes, 5 ≤ p ≤ 1009 (Lemma 2).
  - Tangent / defect identities (Lemma 3).
  - Tabulation of |U|, t-vectors, LP range of |U|, τ_P, e_P, n_Q, e_Q and concurrency points on 13 repo witnesses
    (p = 7..101, C = 4..7), 21 local-search sets (q = 5, 7, 9 cap 4; q = 13 cap 5) and S_A(9, 27, 81), Baer(9),
    unital(9).
  - Dual-transversal direction count ν_U (non-concurrent, CP-SAT 1 worker, 15–90 s per flag) at q = 7, 9, 11, 13, 17
    (6 flags each), plus unresolved attempts at q = 27, 31.
- **Outcome:**
  - |U| = F(s) + (D(s) − t3)/3 with t2+t3 = F and t3+3t4 = D. So |U| ⟺ t3, and a contradicting |U|-bound ⟺ t3 < 0
    (circular). Restatement of W37-recombine Prop A1.
  - L(s) − Prop 4.1 = F/2; L(s) − Ball(⌈T/3⌉) ≥ (p − (u²−5u+11))/6, so Ball with the s-determined fold cuts nothing for
    (u−5/2)² < p − 4.75 (repeat of W37-recombine A1). Checked for p ≤ 1009: 0 of 5,310 cuts fall in that band
    (5,294 with t < p/2 enforced); 2,269 (2,259) window-edge kills, nothing claimed new.
  - Ball with the set's own fold ⌈T/3⌉ + k (review R2): conditional cut at the centre (k = 1: t3 bounded beyond
    averaging; impossible at 654 r = 2 central pairs); k = 0 branch holds S_A(3^r), q7_cap4, q11_cap4.
  - U ≥ (t+1)p for 1 ≤ u ≤ 6, so it lies outside every t-fold stability range.
  - Premise "bounded tangent degree" false for C = 4: τ_P = (3q+4−s−e_P)/3 ≈ q/3; mean defect e_P ∈ [4.5, 6].
  - Dual directions trivial (all determined) or uniform mod p (Lemma W).
  - ν_U attains the LS ceiling (p−3)/2 at p = 7 (cap 4) and p = 13, 17 (C = 5 witnesses), and on 2/6 flags at 11,
    hence contains dual x^{(p+1)/2} graphs; at q = 9 it reaches 5 > 3 (S_A on 3 of 6 flags, unital). Saturated, never
    violated; random 34-line sets in PG(2,7) also saturate (6/6 flags), so no information.
  - θ = t3/F: prime cap-4 (p = 5, 7, 11) 0.25–1.00 (p = 11 witness has t2 = 0), q = 9 0.11–0.89, S_A(3^r) 0.64–0.66. No separation.
  - Reviewed (review.md). ROUTE TO PROOF: no.
- **Why it stopped:** finished; |U| carries one integer (t3) beyond s, the prime-only tools on U are dominated (Ball)
  or saturated (LS), and the remaining content is the distribution of the defect lines D2 ∪ D3 (W28-p1 / W28-p6
  territory).
- **Untried variants:**
  - ν_U at q = 27 with a constructive (F_3-linear) starting solution, to confirm the 3^r exceedance at a second order.
  - Pure dual directions of U (constant defect along a dual class) counted on witnesses.
  - The analogous pinning for C = 5: two free parameters, and whether a bound in (t3, t4, t5) space is more
    informative than |U|.
  - The Blokhuis–Brouwer tangent bound (minimal blocking set of size 2q−k: ≥ k+1 tangents per point) is vacuous for
    u ≥ 0; a prime-only sharpening at s ≈ 2q was not looked up.
