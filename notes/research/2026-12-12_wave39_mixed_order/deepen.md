# Deepening of W39-mixed-order: the conditional fold–Ball dichotomy (review R2)

Status: research memo, reviewed (review_deepen.md); NO as a route: k ≤ 1 is elementary in every plane of order ≥ 8; "r = 2 ⇒ k = 0" is open and not derivable from moments + averaging + line counts + Ball; the forced pencil carries no characteristic information and gave no q = 13 speed-up.

*Review corrections applied (review_deepen.md E1–E4).*

Date: 2026-12-13. Branch dev. Lens id: W39-mixed-order (deepening). Inputs: `memo.md`, `review.md` (R2) in this
directory; W37-recombine memo §1 (Prop A1); BARRIERS_INDEX rows W28-p6, W33-sdp-prime-axioms and W37
("Ball on U: nothing at the centre"); TRIED_LOG entries W28-p1, W28-p6-cap4prime, W32-target-cap4, W37-recombine.

Compute: about 48 CPU-minutes on one core at nice 19. Of this, 20 min went to the q = 13 RoundingSat runs, about 9 min
to the k = 1 feasibility runs and about 6 min to local search. All scripts are in `scripts/deepen_*.py` and all outputs
in `data/deepen_*`, `data/rs_deepen/`, `data/ls_deepen/`.

Labels: **solid** (proved here, or a cited theorem applied inside its hypotheses), **solid mod Ball** (uses Ball 1996
in the form W37-mine-blocking Result A), **data**, **heuristic**, **refuted**, **not derivable** (not implied by the
listed tools; statement open).

No novelty is claimed for Prop 1 of memo.md, which is a restatement of W37-recombine Prop A1 (spectrum form
|U| = Q2 − Q3 + t4), nor for Lemma 2(ii) of memo.md, which is W37-recombine A1 ("centre untouched, slack (5/2−r)p"),
also recorded in BARRIERS rows W28-p6, W33-sdp-prime-axioms and W37.

## 0. Summary

Setting: C = 4, s = 2q + u with 1 ≤ u ≤ 6, T = s − q − 1, r = (−T) mod 3. For Q ∉ S put e_Q = 2n2(Q) + n3(Q). The
fold of U = {x_L ≥ 2} is ⌈T/3⌉ + k, where min_{Q∉S} e_Q = r + 3k.

1. **The brief's lemma, part (a) (k ≥ 2 impossible), is true but elementary (solid).** It holds in every projective
   plane of order q ≥ 8, prime or not, Desarguesian or not. The proof uses global averaging, a tangent-line count, a
   2-secant count and one divisibility step. Ball is not used. Scan over p ≤ 1009 (990 pairs (p, u)): averaging
   alone kills 825 pairs, the tangent-line count kills the remaining 165, and Ball is never needed. Prime-power scan
   up to 729: every order q ≥ 8 is covered; the only survivor of the filters is q = 7, u = 3.
   **Kill criterion (a) is triggered for this part.**
2. **Part (b) (r = 2 ⇒ k = 0) is NOT DERIVABLE from moments + averaging + tangent-line + 2-secant counts + Ball
   (statement open; solid mod Ball).** With
   k = 1, Ball gives t3 ≤ (5/2 − r)p + 5u − u² − r − 17/2. This is p/2 + O(1) below the averaging bound, so it is a
   genuine Ball contribution, but for r = 2 it is ≈ p/2 > 0. Within 1 ≤ u ≤ 6 and p ≤ 1009 the branch k = 1, r = 2
   is excluded only at (p, u) = (11, 6) (elementary), (17, 6) (Result A, (t+1)p branch), (23, 6) and (29, 6) (Ball):
   4 of the 330 r = 2 pairs. The reviewer's 654 kills lie in the outer part of the central band, |u − 5/2| > √(p/2 − 4.25),
   not at 1 ≤ u ≤ 6. Whether r = 2 forces k = 0 is **open**. Heuristic evidence that it might hold in every order
   (and then carry no characteristic information): 0 of the 14 local-search sets with r = 2 have k = 1, but these
   14 sets have only 5 distinct line spectra (38 LS sets: 19 spectra; the 10 k = 1 sets: 4). r = 0 controls with
   k = 1 are found by the solver in ≤ 1 s, while r = 2 instances at q = 7, 8, 9, 11 time out; timeouts are not
   evidence of UNSAT, and (11, 25) has no known base set at all.
3. **Corrected lemma (Lemma 1 + Lemma 2 below).** Every (1..4)-set of size 2q + u, 1 ≤ u ≤ 6, in a plane of order
   q ≥ 8 has an outside point Q with e_Q ≤ r + 3. This part is solid and elementary. At a prime p ≥ 11 (solid mod
   Ball), if no outside point has e_Q = r, then t3 ≤ (5/2 − r)p + 5u − u² − r − 17/2.
4. **Forced pencil (solid, trivial).** For e_Q = r the pencil through Q is all tangents and 4-secants, plus one
   3-secant (r = 1), or plus one 2-secant or two 3-secants (r = 2). Checked on q7_cap4, q11_cap4 and S_A(9, 27, 81)
   (all outside 1 ≤ u ≤ 6: p = 7, u = −1 at p = 11, u = 0 for S_A): all have k = 0 and exactly the predicted profile. The same profile occurs in 28 of 38 local-search sets at
   q = 5, 7, 8, 9, and k ≤ 1 holds in all 38. **Kill criterion (b) is triggered**: the profile carries no
   characteristic information.
5. **SAT payoff (data): no measurable speed-up.** For q = 13, C = 4 I used the valid pencil symmetry breaking (a fixed
   Q0 ∉ S with ≥ q + 1 − (T+r+3)/3 tangents, plus a fixed 4-secant through Q0 carrying two fixed points of S):
   - s = 28: 1.58·10⁶ conflicts (pencil) vs 2.44·10⁶ (base), both at the 300 s limit;
   - s = 30: 2.25·10⁶ vs 2.55·10⁶, both at the limit.

   Neither finishes, so no speed-up can be measured. The pencil runs make fewer conflicts per second (the indicator
   rows slow propagation), with no sign of earlier termination. The W39 baseline (full instance, 1.51·10⁶ conflicts
   in 151 s, no result) is not beaten.
6. One residual datum (data): the q = 9 local-search sets of size 19 (seeds 1 and 110) have e_Q = 3 at all 72
   outside points (k = 1, r = 0) and t3 = 24. This violates the q = 9 analogue of Lemma 2 (bound 18). Their U is a
   4-fold blocking set of PG(2,9) with 43 < (4+½)·10 = 45 points. Lemma 2 is therefore prime-only in a testable way,
   but S_A(3^r) sits in the k = 0 branch, which Lemma 2 does not touch. The Tarski barrier of W19 / W33-sdp therefore
   persists.

**ROUTE TO PROOF: no.** The part of the dichotomy that is a theorem (k ≤ 1) is elementary and holds in every plane of
order ≥ 8. The part that uses Ball (Lemma 2) only bounds t3 in the k = 1 branch. The extremal k = 0 branch is
occupied by the prime witnesses, by S_A(3^r) and by most random local-search sets. The forced pencil gave no
measurable SAT speed-up at q = 13.

## 1. The dichotomy, precisely

Notation as in memo.md: x_L = |L ∩ S|, t_i = #{L : x_L = i}, N = q² + q + 1. From memo Prop 1 (= W37-recombine Prop
A1, spectrum form):

- F = t2 + t3 = (6q + 5u − 4 − u²)/2;
- D = t3 + 3t4;
- 3|U| = 3F + D − t3 = q² + (u+7)q + 6u − u² − 5 − t3.

For P ∈ S, e_P := 2n2(P) + n3(P). Memo Lemma 3 (S blocking, so n0 = 0) gives:

- τ_P = (3q + 4 − s − e_P)/3, so e_P ≤ H := q + 4 − u, with equality iff P is on no tangent ("heavy" point);
- e_P ≡ −(s−1) (mod 3);
- Σ_P e_P = 4F − t3;
- Σ_{Q∉S} e_Q = 2F(q−1) − q·t3;
- e_Q ≡ −T (mod 3), so e_Q ∈ {r, r+3, ...}.

The fold of U (the minimum number of U-lines through a point) is attained off S and equals ⌈T/3⌉ + k with
min e_Q = r + 3k (review R2).

Two line-local counts are used below (**solid**, elementary). A defect line is a line of load 2 or 3; its weight
w_L is 2 or 1 respectively.

- **(TL) Tangent line ℓ, ℓ ∩ S = {P}.** Every defect line other than those through P meets ℓ in a point of ℓ \ {P},
  all of which lie outside S. Hence Σ_{Q ∈ ℓ \ P} e_Q = (2t2 + t3) − e_P = 2F − t3 − e_P.
- **(SEC) 2-secant M, M ∩ S = {P1, P2}.** Similarly Σ_{Q ∈ M \ S} e_Q = 2t2 + t3 + 2 − e_{P1} − e_{P2}, summed over
  q − 1 points.

If every Q ∉ S has e_Q ≥ r + 3k, these give:

- (TL') a point P with a tangent has e_P ≤ 2F − t3 − (r+3k)q = (6 − r − 3k)q + 5u − 4 − u² − t3;
- (SEC') e_{P1} + e_{P2} ≤ 2t2 + t3 + 2 − (r+3k)(q−1);
- (AV) q·t3 ≤ 2F(q−1) − (r+3k)(N − s).

## 2. Lemma 1 (k ≥ 2 is impossible): solid, elementary, any plane of order q ≥ 8

**Lemma 1.** Let Π be a projective plane of order q ≥ 8 and S a (1..4)-set of Π with |S| = 2q + u, 1 ≤ u ≤ 6. Then
some Q ∉ S has e_Q ≤ r + 3. Equivalently, U is not (⌈T/3⌉ + 2)-fold.

*Proof.* Suppose e_Q ≥ r + 6 for all Q ∉ S (this covers every k ≥ 2). Tangents exist, since
t1 = N − |U| ≥ N − F − D/3 > 0, so at least one point of S is light (lies on a tangent).

- **r ∈ {1, 2}.** (TL') gives, for a light P, e_P ≤ −rq + 5u − 4 − u² − t3 ≤ −q + 2 < 0. This is impossible.
  (AV) also fails on its own: in closed form it reads
  t3 ≤ −rq + (5u − u² − 4 + r) + (u² + (r+1)u − r − 2)/q, which is < 0 for q ≥ 8 and 1 ≤ u ≤ 6.
- **r = 0.** The congruence gives ρ := (−(s−1)) mod 3 = u − 1 (mod 3). (AV) reads t3 ≤ (5u − u² − 4) + (u² + u − 2)/q.
  - u = 5, 6: the bound is −4 + 28/q, resp. −10 + 40/q, which is < 0.
  - u = 1, 4: (AV) gives t3 ≤ 2 (for u = 1 in fact t3 ≤ 0). (TL') gives e_P ≤ −t3 for light P, so t3 = 0 and every light point has e_P = 0. A
    point on a 2-secant has e_P ≥ 2, so both ends of every 2-secant are heavy (e = q + 4 − u). There are t2 = F = 3q
    2-secants. (SEC') gives 2(q + 4 − u) ≤ 5u − u² + 4, i.e. 2q ≤ 2 (u = 1), resp. 2q ≤ 8 (u = 4). Both are false.
  - u = 2: (AV) gives t3 ≤ 2. (TL') gives e_P ≤ 2 − t3 with e_P ≡ 1, so light points have e_P = 1 and t3 ≤ 1. Such
    points lie on no 2-secant, so the ends of each 2-secant are heavy (e = q + 2). (SEC') gives 2q + 4 ≤ 10 − t3,
    which is false.
  - u = 3: (AV) gives t3 ≤ 3. (TL') gives e_P ≤ 2 − t3 with e_P ≡ 2, and a light point exists, so t3 = 0 and every
    light point has e_P = 2. Let m be the number of heavy points (e = q + 1). Then Σ e_P = 4F = 12q + 4 gives
    m(q+1) + 2(2q + 3 − m) = 12q + 4, i.e. m(q − 1) = 8q − 2, so (q − 1) | 6, i.e. q ≤ 7.

So no case survives for q ≥ 8. ∎

Remarks.

- Primality, the field and the Desarguesian property are not used. The scan `scripts/deepen_fold_pp.py` confirms this
  for q ∈ {5, 7, 8, 9, 11, 13, 16, 25, 27, 32, 49, 64, 81, 121, 125, 128, 243, 256, 343, 729}. Before the 2-secant
  count, (AV) and (TL) leave t3 = 0 at q = 9 (u = 1, 4), q = 27, 81, 243, 729 (u = 4), q = 8 (u = 2, t3 = 1) and
  q = 7 (u = 3). After it, only q = 7, u = 3 survives.
- The prime scan `scripts/deepen_fold_lemma.py` (11 ≤ p ≤ 1009, 1 ≤ u ≤ 6, 990 pairs; `data/deepen_fold_lemma.json`)
  shows that k = 2 is killed by (AV) at 825 pairs and by the tangent-line count plus the point-defect bookkeeping at
  165 pairs (all r = 0, u ∈ {2, 3}). Ball is not needed at any pair, even where it applies (970 pairs).
- So the brief's "(a) k ≥ 2: no t3 survives" is correct, but it is **an averaging consequence (kill criterion (a))**.
  It also holds in characteristic 3: S_A and all q = 9 sets have k ≤ 1.

## 3. Lemma 2 (the Ball part, k = 1): solid mod Ball; part (b) not derivable (open)

Ball 1996 (in the W37-mine-blocking Result A form): if B is a t-fold blocking set of PG(2,p), p > 3 prime and
2 ≤ t < p, then |B| ≥ min((t+½)(p+1), (t+1)p). For t < p/2 the minimum is (t+½)(p+1). U is t-fold with
t = ⌈T/3⌉ + k = (p + u − 1 + r)/3 + k. Inserting 3|U| from §1:

  **(B_k)** t3 ≤ (11/2 − r − 3k)p + 5u − u² − r − 3k − 11/2 (whenever t < p/2).

For k ≥ 2 the right side is < 0. This re-proves Lemma 1 at primes p > 2u + 2r + 10, but Lemma 1 does not need it.

**Lemma 2 (solid mod Ball).** Let p ≥ 11 be prime, 1 ≤ u ≤ 6, p > 2u + 2r + 4, and let S be a (1..4)-set of size
2p + u with e_Q ≥ r + 3 for every Q ∉ S. Then

  t3 ≤ (5/2 − r)p + 5u − u² − r − 17/2,

while (AV) gives only t3 ≤ (3 − r)p + 5u − u² + r − 7 + (u² − 5u + 4 − (r+3)(1−u))/p. The Ball gain is p/2 + O(1) in
t3, i.e. p/6 in |U|. Relative to F ≈ 3p this is θ = t3/F ≤ (5 − 2r)/6 + o(1): 5/6, 1/2 and 1/6 for r = 0, 1, 2.

Examples (`data/deepen_fold_lemma.json`; max t3 after (AV)+(TL) → after Ball):

| p | u | r | F | AV+TL | Ball |
|---|---|---|---|---|---|
| 101 | 1 | 1 | 303 | 197 | 146 |
| 101 | 3 | 2 | 304 | 100 | 46 |
| 101 | 6 | 2 | 298 | 88 | 34 |
| 1009 | 1 | 2 | 3027 | 1005 | 498 |
| 1009 | 2 | 1 | 3028 | 2017 | 1510 |
| 1009 | 3 | 0 | 3028 | 3024 | 2520 |
| 13 | 2 | 1 | 40 | 25 | 16 |
| 13 | 1 | 2 | 39 | 9 | 0 |

**Part (b) of the brief, "r = 2 ⇒ k = 0" (not derivable from these tools; statement open).** For r = 2, (B_1) reads
t3 ≤ (p + 10u − 2u² − 21)/2. This is negative only for p < 2u² − 10u + 21, i.e. p < 13, 9, 9, 13, 21, 33 for
u = 1..6. Moreover r = 2 needs p ≡ 1 (mod 3) for u = 1, 4, p ≡ 2 (mod 3) for u = 3, 6, and never occurs at
u = 2, 5. In the scan the r = 2, k = 1 branch is removed only at:

- (11, 6) by the tangent-line count;
- (17, 6) by the (t+1)p branch of Result A, since t = 9 > p/2 there;
- (23, 6) and (29, 6) by Ball.

It survives at the other 326 r = 2 pairs. With t < p/2 enforced, Ball removes r = 2 at 2 pairs here. The reviewer's
654 central-band kills are all outside 1 ≤ u ≤ 6.

So the requested statement "every prime (1..4)-set in the central band has an outside Q with e_Q ≤ r+3, or with
e_Q = r when r = 2" splits into two parts:

- **first half: true, and elementary (Lemma 1)**;
- **second half: not implied** by moments + (AV) + (TL) + (SEC) + Ball for p ≥ 37.

Its truth is open. Evidence on it (heuristic / data):

- local search: 14 sets with r = 2 (q = 5, 7, 8, 9), all with k = 0, but only 5 distinct line spectra ((5,13),
  (7,18), (8,19), (9,20), (9,23); the 7 q = 9, s = 23 sets share t = (31,16,9,35));
- exact solvers on "r = 2 and every e_Q ≥ 5" (`scripts/deepen_mkopb_k1.py`, `deepen_cpsat_k1.py`,
  `data/deepen_k1_sat.txt`): TIMELIMIT/UNKNOWN at (q, s) = (7, 18), (8, 19), (9, 20), (9, 23) (RoundingSat 60 s,
  CP-SAT 120 s) and at (11, 25) (RoundingSat 240 s, 2.4·10⁶ conflicts);
- the r = 0, k = 1 controls (q = 9, s = 19 and 22) are SAT in 1.06 s and 0.04 s.
- Timeouts do not separate UNSAT from hard SAT. (11, 25) is uninformative: no (1..4)-set of any size in the band is
  known at p = 11. Review rerun with a different encoding (exact load-2/load-3 indicators, CP-SAT 3 workers, 300 s):
  (7, 15) and (7, 18) with k ≥ 1 are both UNKNOWN, while the base instances at the same (q, s) are SAT in 0.8 s and
  0.7 s. So even N = 57 is not decided.
- Review test: an exact second-moment identity Σ_{Q∉S} e_Q² = (3q+3−T)E1 − 3(2F−t3)t1 + Σ_P (H−e_P)e_P (verified on
  6 q = 9 sets), with Cauchy, integrality and concavity bounds, kills 0 of the 144 r = 2, k = 1 pairs (p < 400) that
  survive Ball. The obvious next count does not help.

If "r = 2 ⇒ k = 0" is true, the data suggest it is true at q = 8, 9 as well, and then it is not characteristic.

## 4. The extremal branch: forced pencil (solid; data)

For Q ∉ S: n1 + n2 + n3 + n4 = q + 1, n2 + 2n3 + 3n4 = T, 2n2 + n3 = e_Q. So the pencil is determined by e_Q up to
the split of e_Q into 2n2 + n3:

| e_Q | (n2, n3) | n4 | n1 |
|---|---|---|---|
| r = 0 | (0,0) | T/3 | q+1−T/3 |
| r = 1 | (0,1) | (T−2)/3 | q+1−(T+1)/3 |
| r = 2 | (1,0) or (0,2) | (T−1)/3 or (T−4)/3 | q+1−(T+2)/3 |
| r+3, r = 0 | (1,1) or (0,3) | (T−3)/3 or (T−6)/3 | q+1−(T+3)/3 |
| r+3, r = 1 | (2,0), (1,2), (0,4) | | q+1−(T+4)/3 |
| r+3, r = 2 | (2,1), (1,3), (0,5) | | q+1−(T+5)/3 |

Each row is "tangents and 4-secants plus at most r+3 defect units". By Lemma 1, some Q has one of these profiles
(q ≥ 8, 1 ≤ u ≤ 6).

Data (`scripts/deepen_profiles.py`, `data/deepen_profiles.json`):

| set | q | s | u | r | min e_Q | k | #Q at min / #Q∉S | profile(s) (n1,n2,n3,n4) at min |
|---|---|---|---|---|---|---|---|---|
| results/q7_cap4 | 7 | 16 | 2 | 1 | 1 | 0 | 9 / 41 | (5,0,1,2) |
| results/q11_cap4 | 11 | 21 | −1 | 0 | 0 | 0 | 28 / 112 | (9,0,0,3) |
| S_A(9) | 9 | 18 | 0 | 1 | 1 | 0 | 16 / 73 | (7,0,1,2) |
| S_A(27) | 27 | 54 | 0 | 1 | 1 | 0 | 52 / 703 | (19,0,1,8) |
| S_A(81) | 81 | 162 | 0 | 1 | 1 | 0 | 160 / 6481 | (55,0,1,26) |
| LS q = 9, s = 19 (seeds 1, 110) | 9 | 19 | 1 | 0 | 3 | 1 | 72 / 72 | (6,1,1,2) ×24, (6,0,3,1) ×48 |
| LS q = 9, s = 22 (5 seeds) | 9 | 22 | 4 | 0 | 3 | 1 | 15 / 69 | (5,1,1,3) |
| LS q = 9, s = 23 (7 seeds) | 9 | 23 | 5 | 2 | 2 | 0 | 15 / 68 | (5,1,0,4) ×10, (5,0,2,3) ×5 |
| LS q = 8, s = 19 (2 seeds) | 8 | 19 | 3 | 2 | 2 | 0 | 23 / 54 | (5,0,2,2) ×17, (5,1,0,3) ×6 |

- All five reference sets have k = 0 and exactly the predicted profile. All five lie outside 1 ≤ u ≤ 6 (S_A(3^r) has
  u = 0; see the next item for the prime witnesses). For S_A(3^r) the number of points at the
  minimum equals t3 = 2q − 2; for q11_cap4 it equals t3 = 28.
- The two repo prime witnesses lie outside the lemma's range (p = 7 < 11; q11_cap4 has u = −1). No prime (1..4)-set
  with 1 ≤ u ≤ 6 and p ≥ 11 is available: local search found none at p = 11 in 60 s, and none exists at p = 13.
- Over 38 local-search sets (q = 5, 7, 8, 9), k = 0 in 28 and k = 1 in 10. All 10 with k = 1 have r = 0, and none
  has k ≥ 2.

**Kill criterion (b): triggered.** The profile forced by the lemma ("some Q with e_Q ≤ r+3") holds on every set
tested, random or structured, in characteristics 2, 3, 5 and 7. The extremal profile (k = 0) holds on S_A(3^r) and on
most local-search sets. It carries no characteristic information.

## 5. SAT payoff at q = 13, C = 4 (data)

Symmetry breaking (`scripts/deepen_mkopb.py`, mode `pen`). Its validity at 1 ≤ u ≤ 6 rests on Lemma 1, which covers
q = 13, and on the transitivity of PGL(3,q) on triples (Q0, line ℓ0 ∋ Q0, ordered pair of points of ℓ0 \ Q0). The
constraints are:

- Q0 ∉ S;
- at least q + 1 − (T+r+3)/3 tangents through Q0, via indicator rows Σ_{P∈L} x_P + 3y_L ≤ 4;
- ℓ0 is a 4-secant through Q0 containing two fixed points P0, P1 ∈ S.

Base (mode `base`): the W39-cuttingplanes `aggsb` rows plus |S| = s. Sanity checks:

- the pencil model is SAT at q = 9, s = 22 (0.66 s) and q = 7, s = 16;
- the k = 1 model is SAT at the r = 0 controls.

RoundingSat 2 (d4edbf7), one thread, 300 s (`data/rs_deepen/`):

| s (u, r) | base: conflicts / result | pencil: conflicts / result |
|---|---|---|
| 28 (2, 1) | 2,440,200 / TIMELIMIT | 1,583,599 / TIMELIMIT |
| 30 (4, 2) | 2,552,011 / TIMELIMIT | 2,247,432 / TIMELIMIT |

W39 baseline: the full instance (all sizes) took 1.51·10⁶ conflicts in 151 s and gave no result. Neither the slice nor
the pencil variant terminates, so **no speed-up was measured**. The pencil rows reduce the throughput (conflicts per
second) by 12–35 %. The data show no sign that the pencil breaking changes the refutation length class. This is not evidence
for or against feasibility: c(PG(2,13)) = 5 is known (paper/pg13), so all of these instances are UNSAT.

## 6. Verdict on the kill criteria

- **(a) "the lemma is only an averaging consequence": TRIGGERED.** k ≤ 1 follows from averaging plus the tangent-line
  and 2-secant counts in every plane of order ≥ 8. The Ball-dependent half (r = 2 ⇒ k = 0) is not a consequence of
  Ball and is open.
- **(b) "the forced pencil is satisfied by random/local-search q = 9 sets": TRIGGERED.** It holds in 20/20 q = 9
  sets (k = 0 in 13, k = 1 in 7), and the k = 0 profile is that of S_A(9). Three of the 20 have u = 0 (s = 18,
  S_A(9)'s spectrum) and lie outside 1 ≤ u ≤ 6; the criterion still fires on the 17 in-band sets.
- What survives is Lemma 2: a p/2 Ball gain in t3 inside the k = 1 branch. It is violated by a q = 9 local-search
  set (§0 item 6), so it is genuinely prime-only. But it leaves the k = 0 branch untouched, and S_A(3^r) and the prime
  witnesses live there (Tarski barrier, W19 / W33-sdp; BARRIERS rows W28-p6, W33, W37).

ROUTE TO PROOF: **no** — k ≤ 1 is elementary in every plane of order ≥ 8. Ball only bounds t3 in the k = 1 branch
and cannot force k = 0 at r = 2 (excluded at 4 of 330 pairs). The extremal pencil is the S_A / local-search profile,
and as symmetry breaking it gives no measurable q = 13 speed-up.

## 7. Scripts and data

- `scripts/deepen_fold_lemma.py` → `data/deepen_fold_lemma.json`: filters M, AV, TL, Ball (t < p/2), Result A
  (t < p), for p ≤ 1009, u = 1..6, k = 0, 1, 2.
- `scripts/deepen_fold_pp.py`: elementary filters plus the 2-secant count for prime-power orders up to 729 (stdout,
  quoted in §2).
- `scripts/deepen_profiles.py` → `data/deepen_profiles.json`: pencil profiles. Inputs: results/q7_cap4, q11_cap4;
  S_A via `sets.py`; `data/ls/` and `data/ls_deepen/`.
- `scripts/deepen_gen_ls.py` → `data/ls_deepen/` (q = 9: 14 sets, q = 8: 6 sets; q = 11: 0 found in 60 s), log in
  `data/ls_deepen_gen.log`. The GF(9) model is that of `plane.py`: GF(3)[x]/(x² − x − 1), i.e. x² = x + 1 (the
  first reduction found by its search; checked to be a field).
- `scripts/deepen_mkopb.py` (q = 13 slices, base/pen), `scripts/deepen_mkopb_k1.py` and
  `scripts/deepen_cpsat_k1.py` (branch k = 1) → `data/rs_deepen/*.log`, `data/deepen_k1_sat.txt`. The OPB files are
  regenerated by the scripts and not stored.

## 8. TRIED_LOG entry draft

### W39-mixed-order-deepen — Conditional fold–Ball dichotomy on U (C = 4, central band 1 ≤ u ≤ 6), forced pencil, q = 13 symmetry breaking
- **Wave / dir:** wave 39, `2026-12-12_wave39_mixed_order/` (deepen.md; scripts/deepen_*.py; data/deepen_*,
  rs_deepen/, ls_deepen/)
- **Direction:** NO (lower bound): lemma + data + solver test
- **Method & exact parameters:**
  - The fold of U is ⌈T/3⌉ + k with min_{Q∉S} e_Q = r + 3k.
  - Filters, exact integers, 11 ≤ p ≤ 1009 and 1 ≤ u ≤ 6: global averaging, tangent-line count
    Σ_{Q∈ℓ\P} e_Q = 2F − t3 − e_P, 2-secant count, point-defect bookkeeping, Ball (t < p/2) and Result A (t < p).
    Elementary filters also for prime powers ≤ 729.
  - Pencil profiles on q7_cap4, q11_cap4, S_A(9, 27, 81) and 38 local-search sets (q = 5, 7, 8, 9).
  - RoundingSat (300 s) at q = 13, s = 28, 30, base vs pencil symmetry breaking.
  - Branch "r = 2, k = 1" by RoundingSat / CP-SAT at q = 7, 8, 9, 11.
  - About 48 CPU-min.
- **Outcome:**
  - SOLID: k ≥ 2 is impossible for every plane of order q ≥ 8 at 1 ≤ u ≤ 6 (Lemma 1), by averaging + tangent-line +
    2-secant counts + (q−1) | 6. No Ball and no primality are used. In the scan, averaging kills 825/990 pairs and
    the tangent-line count kills 165.
  - SOLID mod Ball: in the k = 1 branch, t3 ≤ (5/2 − r)p + 5u − u² − r − 17/2, which is p/2 below averaging
    (Lemma 2).
  - NOT DERIVABLE from moments + AV + TL + SEC + Ball (statement open): "r = 2 ⇒ k = 0". It is excluded only at
    (p, u) = (11, 6), (17, 6), (23, 6), (29, 6) and survives at 326/330 r = 2 pairs; a second-moment count (review)
    adds 0 kills. Heuristically it may hold in all orders (0/14 local-search r = 2 sets have k = 1, but only 5
    distinct spectra; solver timeouts on r = 2 are not evidence of UNSAT, (11, 25) has no known base set, and the
    review's (7, 15), (7, 18) runs are UNKNOWN at 300 s while base instances are SAT in < 1 s).
  - DATA: the forced pencil holds on S_A(3^r) (k = 0, 2q − 2 points at the minimum) and on the prime witnesses
    (all outside the band: u = 0 for S_A; p = 7; u = −1 at p = 11). In local search, k = 0 in 28/38 and k = 1 in 10/38 (all
    r = 0). The q = 9, s = 19 sets with e_Q ≡ 3 violate the q = 9 analogue of Lemma 2 (t3 = 24 > 18; U is a 4-fold
    blocking set of PG(2,9) with 43 < 45 points).
  - DATA: q = 13 SAT, all TIMELIMIT at 300 s. s = 28: 2.44·10⁶ (base) vs 1.58·10⁶ (pencil) conflicts; s = 30:
    2.55·10⁶ vs 2.25·10⁶. No measurable speed-up over the W39 baseline (1.51·10⁶ conflicts, full instance).
  - No novelty claimed for memo Prop 1 (= W37-recombine Prop A1) or memo Lemma 2(ii) (= W37-recombine A1;
    BARRIERS W28-p6, W33-sdp-prime-axioms, W37). Lemma 1's line-local counts were not found in the repo or the
    literature read.
  - Reviewed (review_deepen.md). ROUTE TO PROOF: no.
- **Why it stopped:** both kill criteria fired. (a) k ≤ 1 is elementary in every plane of order ≥ 8. (b) The forced
  pencil is the S_A / local-search profile. The Ball part bounds t3 only inside the k = 1 branch and does not
  reach k = 0, where the char-3 sets sit (Tarski barrier).
- **Untried variants:**
  - Decide "r = 2 ⇒ k = 0" at q = 7, 8, 9 with longer exact runs. If it is true at q = 8, 9 it is not characteristic.
  - Second-moment (Σ e_Q²) or 3-secant-line counts in the k = 1 branch.
  - Pencil symmetry breaking combined with the W32/paper level-1 type LP rather than with plain PB search.
