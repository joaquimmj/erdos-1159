# Wave 54: tangent-degree growth census at primes (classes W52-U2/U3) and exact free sets

Status: research memo, reviewed (review.md); DATA / NO — Lemma V is the classical standard-equation identity (C = 4, 5 cases already in W16/W28), Corollary V+O holds only for large p, "W52-U2 is generic" is false as written (15/52 primes ≥ 100 have k_max ≥ 0.1p), and no fixed-K Prop F_K covers any stored witness at p ≥ 400. Review edits 1–9 applied.

**Lens.** Wave 52 (W52-bounded-tangent-lemma) left three classes unreduced (written W52-U1/U2/U3 here, to avoid a clash with the pencil-profile "U2" of W43/W48/W51 in BARRIERS_INDEX):
- W52-U1: tangent-heavy with q ≢ 2 mod 3 (at q ≡ 2 mod 3 tangent-heavy sets are in the Prop O class);
- W52-U2: all tangent degrees k_t → ∞ with k_max = o(p);
- W52-U3: bounded k with no linear free set.

Its census (§7 there) used 2 sets per prime and greedy free sets. Here:
1. every distinct stored prime witness is used;
2. the min, 10th percentile and median of k_t are fitted against const, log p and √p, with leave-one-out and a selection rule fixed in advance;
3. the largest K-free sets (K = 3..8) are computed by a 0/1 program;
4. q = 9 and 27 serve as controls.

The questions are whether W52-U2 is the generic case at primes, and whether Prop F / F_K would cover the witnesses.

## Verdict (short)

1. **Lemma V (solid, elementary; the classical standard-equation identity; its C = 4, 5 cases are already in the repo: W16-cap5data (I2), W28-p1-mod3stab / W3-supersat4, method of paper.tex Prop. quad (Béres–Illés / Boros)).** Every (1..C)-set S of size s in a projective plane of order q has
   n_1 ≥ [s(q+s) − (C+2)s(q+1) + 2C(q²+q+1)]/(C−1)
   tangent lines, with equality iff every load lies in {1, 2, C}.
   - For C ≤ 5 the right side is ≥ c_C q² at every size. So the mean tangent degree is ≥ 0.219q (C = 4) or ≥ 0.081q (C = 5), up to O(1).
   - For C ≥ 6 the bound is vacuous for s/q in [((C+1) − √(C²−6C+1))/2, ((C+1) + √(C²−6C+1))/2]. That is [3, 4] for C = 6, [2.59, 5.41] for C = 7 and [2.44, 6.56] for C = 8.
   - So hypothetical cap-4 and cap-5 families are never W52-U2 or W52-U3 on average: they are tangent-heavy (Prop O class at q ≡ 2 mod 3; W52-U1 otherwise). Bounded or slowly growing tangent degrees are possible only from C = 6 on, and only at the centre of the size window.
   - The bound holds on all 265 stored sets (0 violations), and is near-tight on the q = 27 two-graph: 470 tangents against a bound of 452.7.
   - Only the general-C form, the σ-optimised mean-degree constants 0.219 and 0.081, and the C ≥ 6 vacuity window are not already in the repo.
2. **Corollary V+O (solid, for large p only).** For q ≡ 2 mod 3 and C ∈ {4, 5}, combine Lemma V with W52 Prop O. Every (1..C)-set gives a minimal (1..C+3)-set with ≥ 0.219q − O(1) (C = 4) or ≥ 0.081q − O(1) (C = 5) points of the Fermat cubic, each on exactly one tangent.
   - So smooth Ess_1(7, 0.21) on the Fermat cubic implies c(PG(2,p)) ≥ 5, and Ess_1(8, 0.08) implies c ≥ 6, for all sufficiently large primes p ≡ 2 mod 3 (p ≥ max(q0, p1), with p1 ≈ 230 for C = 4 and ≈ 1600 for C = 5 at the stated constants; or use φ_C − ε), for all sizes. The small-p restriction is not cosmetic: p = 11 ≡ 2 mod 3 has c = 4 (Klein).
   - New only as a combination: W52 did not combine Prop O with the W16/W28 tangent counts.
   - W52 Corollary BB reached only sizes < (2−δ)q.
   - This is a reduction, not progress on NO: Ess is open and NO-equivalent in strength. Theorem 5 of W52 (q = 5^odd, C = 9) does not contradict it, since C + 3 ≤ 8.
3. **Census, pre-registered (data).** The data are 290 valid stored files, which collapse to 265 distinct sets at 72 primes (7..1229). The task brief said 264; one set was added after W52.
   - Primary response: the per-prime minimum over witnesses of the 10th percentile y_10 of k_t, on minimal subsets.
   - It selects **M2: y_10 ≈ −4.9 + 0.74√p**. LOO-RMSE is 5.82 / 4.54 / 3.60 for const / log / √. The slope CI is [0.48, 0.95].
   - The same selection holds for p ≥ 50, for p ≤ 700, and without the Singer and krmu sets (−1.1 + 0.37√p, CI [0.30, 0.43]).
   - The median behaves the same way (M2).
   - The per-prime **minimum** k selects **M0** (constant 2.85; LOO 3.23 vs 3.12 vs 3.19, no 10% gain). This is because the K_r/krmu sets keep 1–2 exceptional points with k ≤ 3 at every p.
   - Singer sets alone: growth, rate undetermined (log and √ within 5%).
   - The pre-registered mapping does **not** give "W52-U2 is generic": W52-U2 requires k_max = o(p), which the fits do not test. Reported k_max: 17 of 74 sets at p ≥ 100 (15 of 52 primes) have k_max ≥ 0.1p (torus, kr3 and sweep sets, up to kr3 at p = 397 with k = 133 = 0.34p, and krmu at p = 401 with k = 201 = 0.50p). These are in the Prop O class (Fermat at p ≡ 2 mod 3, cuspidal at any p), not W52-U2.
   - Correct reading: the stored witnesses at p ≥ 461 are W52-U2 (orbit-constant k between 9 and 33) up to 2 points with k = 1; at p ≤ 401 a sizable minority is tangent-heavy. The exceptional points are of two kinds, k ≤ 3 and k ≈ p/3 to p/2.
   - This is a statement about the stored population, which is a mix of search families that changes with p (§4); it is not a theorem about primes. Caveats: C confound (C = 4–5 dominate p < 50, C = 8–9 dominate p ≥ 200; a regression over all sets gives p10 ≈ 4.66 − 1.07C + 0.69√p, so the √p effect is not explained by C) and sets-per-prime aggregation bias (about 13.6 sets per prime at p < 50 against 1.1 at p ≥ 400; the per-prime median also selects M2).
4. **Free sets (data).** Exact or bounded maximum K-free sets, CP-SAT plus greedy lower bounds:
   - **Prop F (K = 3) does not cover** the witnesses under the pre-registered rule (≥ p/20 at a majority of primes p ≥ 100): 19/52 primes.
   - K = 4, 5 also fail (21/52, 26/52). K = 6, 7, 8 "cover" formally (32, 35, 40/52), but only through primes below 400. Coverage counts at p < 400 depend on the pruning order (example: p = 19 hesse, s = 48 gives a 3-free maximum of 0 or 8 for two pruning orders), so they are lower bounds for "the best minimal subset", not intrinsic to the witness. By range, K = 8 covers 16/18 primes in [100,200), 14/16 in [200,300), 10/10 in [300,400) and **0/8 at p ≥ 400**.
   - At every prime p ≥ 400 (401, 461, 499, 631, 677, 733, 797, 1229) the maximum K-free set is **exactly ≤ 1 for all K ≤ 8**. These cases are trivial: no constraint, or optimal.
   - So Prop F_K with a fixed K does not reach the large-p witnesses; K must be at least the ≈ 1/80-quantile of k on M, which on the p ≥ 400 orbit sets equals the common orbit value 9–33 (grows ~ √p on these data).
5. **q = 9, 27 controls.**
   - The char-3 two-graph has k ≈ q/3 (tangent-heavy). Its K-free maximum is 9 at q = 9 and **1** at q = 27 (K ≤ 8).
   - CP-SAT (1..6)-sets at q = 27 have median k = 3 and K-free sets of 17–22 points at K = 3 and 25–26 at K = 8.
   - At q = 9 the (1..4)/(1..5)-sets tested have free sets of 5–16 points, except one 0 (K = 3, (1..5), s = 16). Several q = 9 test sets collapse to the same minimal subset (s = 19/21 → 19; s = 22/23 → 22; (1..5) s = 20/22 and 24/26), so there are fewer distinct test sets than listed.
   - At small q the free-set picture is "linear" whatever the field. It separates nothing between primes and q = 9, 27.

ROUTE TO PROOF: no. Lemma V shows that cap ≤ 5 forces Θ(q²) tangents, which moves C ≤ 5 into the Prop O class (at q ≡ 2 mod 3, for large p), but Ess stays open. For C ≥ 6 the stored witnesses at p ≥ 461 are W52-U2 up to 2 points with k = 1 (at p ≤ 401 a sizable minority is tangent-heavy), with tangent percentiles growing like √p or log p, and their free sets vanish at p ≥ 400. So Prop F/F_K covers no large-p witness, and the gap is again "bounded loads ⇒ structure".

## 0. Definitions and conventions

- Notation follows W52. A (1..C)-set S meets every line in 1..C points, n_j is the number of lines of load j, and k_t is the number of tangents (load-1 lines) through t ∈ S.
- Given a set X, I ⊆ X is **K-free** if every t ∈ I has 1 ≤ k_t ≤ K, and no line L with |L ∩ X| ≥ 2 has L ∩ X ⊆ I.
- W52-U2 and W52-U3 are as in W52 §4.
- "Minimal subset" M means pruning S in one fixed random order (seed 5454), deleting a point whenever all its lines keep load ≥ 2. Every point of M is essential (k_t ≥ 1).

## 1. Lemma V: tangents from the two standard equations (solid)

**Lemma V.** Let S be a (1..C)-set, C ≥ 3, |S| = s, in a projective plane of order q, with N = q²+q+1 lines. Then

  (C−1)·n_1 = Σ_{3≤j≤C−1} (j−2)(C−j)·n_j + s(q+s) − (C+2)s(q+1) + 2CN,

so n_1 ≥ [s(q+s) − (C+2)s(q+1) + 2CN]/(C−1), with equality iff n_j = 0 for 3 ≤ j ≤ C−1.

*Proof.*
- Σ_L x_L = s(q+1) and Σ_L x_L(x_L − 1) = s(s−1) (count incident point-line pairs and ordered point pairs), so Σ_L x_L² = s(q+s).
- Then Σ_L (x_L − 2)(C − x_L) = −s(q+s) + (C+2)s(q+1) − 2CN.
- The summand is −(C−1) at x = 1, 0 at x ∈ {2, C}, and (j−2)(C−j) > 0 for 3 ≤ j ≤ C−1. ∎

**Asymptotics.** Write s = σq. The bound is n_1 ≥ q²·g_C(σ)/(C−1) + O(q), with g_C(σ) = σ² − (C+1)σ + 2C. The discriminant is C² − 6C + 1.
- C = 4, 5: g_C > 0 for all σ. The minimum of g_C(σ)/((C−1)σ) is 0.2190 (σ = 2√2) for C = 4 and 0.0811 (σ = √10) for C = 5. Hence the mean tangent degree n_1/s is ≥ 0.219q and ≥ 0.081q respectively, up to O(1).
- C ≥ 6: g_C ≤ 0 exactly on the window given in the verdict, so there is no tangent lower bound there.

Further consequences:
- Each point satisfies k_t ≤ q + 1 − (s−1)/(C−1) (W38). So for C ≤ 5 a positive fraction of points have k_t ≥ c'_C·q (Markov from above).
- (HEURISTIC, no argument or example given.) No lower bound on min k_t or on percentiles follows from the two moments. Any such bound needs Σ x³ (collinear triples), which is not determined by s.

**Check** (`fit.py`, last block): 0 violations on 265 sets. The bound is positive on 136 sets.
- Ratios n_1/bound: 1.12 at the p = 19 icosahedral set (s < 2p), and up to 38 at the C = 6 sets with σ near the window edge.
- q = 27 two-graph (C = 4, s = 54): 470 vs 452.7. q = 9: 50 vs 44.7. Loads there are almost all in {1, 2, 4}.

**Corollary V+O (solid; the Ess conclusion only for p ≥ max(q0, p1), p1 ≈ 230 for C = 4 and ≈ 1600 for C = 5).** Let q ≡ 2 mod 3 and C ∈ {4, 5}. By Lemma V, some t ∈ S has k_t ≥ n_1/s ≥ φ_C·q − O(1), with φ_4 = 0.219 and φ_5 = 0.081. W52 Prop O applied to t gives a minimal (1..C+3)-set with ≥ k_t Fermat-cubic points, each on exactly one tangent. ∎

Remarks:
- This extends W52 Corollary BB (sizes ≤ (2−δ)q) to all sizes, for C ≤ 5 only.
- The slack is small: 0.219q − 2 ≥ 0.21q needs q ≳ 230, and 0.0811q − 1.75 ≥ 0.08q needs q ≳ 1600. So the reduction holds only for p ≥ max(q0, p1); p = 11 (Klein, c = 4) shows the small-p restriction matters.
- The hypothesis needed, smooth Ess_1(C+3, φ_C) on the Fermat cubic, is weaker than NO_{C+3} but open. The q = 5^odd counterexamples to Ess_1 need C ≥ 9 (W52 Theorem 5), so C + 3 ∈ {7, 8} is not touched.
- In char 2, any (1..4)- or (1..5)-family at q = 2^odd (Fermat = Hermitian, 4 bijective centres) would refute Ess_1(7 or 8) there. Whether c(PG(2,2^odd)) ≤ 5 is not known here (the known bound is ≤ 6, W33).

**Lemma FB (solid, trivial).** If I ≠ ∅ is K-free in X, then |I| ≤ |X| − (q+1−K).
*Proof.* Fix t ∈ I. Its ≥ q+1−K non-tangent lines each contain a point of X \ I, and these points are distinct. ∎

The lemma is used only as an upper bound in `greedy_bounds.py`.

## 2. Census and pre-registered fits

The rule was written to `out/PREREGISTRATION.txt` before any statistic was computed.
- Responses: y_min, y_10, y_med of k_t on the minimal subset M. These are aggregated per prime by the minimum over the stored sets (the most favourable witness), with the per-prime median as secondary.
- Models: M0 const, M1 a + b log p, M2 a + b√p.
- Winner: the smallest leave-one-prime-out RMSE. A growth model is accepted only if its LOO-RMSE is ≥ 10% below M0's and its bootstrap 95% slope CI (2000 resamples) excludes 0.
- M1 vs M2 counts as distinguished only if their LOO-RMSEs differ by ≥ 5%.

Results (`out/fit.txt`):

| response (per-prime min over sets, on M) | LOO M0 / M1 / M2 | selected | fit |
|---|---|---|---|
| y_min, all p (n = 72) | 3.23 / 3.12 / 3.19 | M0 | 2.85 |
| y_min, p ≥ 50 | 3.42 / 3.43 / 3.47 | M0 | 3.22 |
| y_min, p ≤ 700 | 3.28 / 3.09 / 3.09 | M0 | 2.93 |
| **y_10, all p** | 5.82 / 4.54 / 3.60 | **M2** | −4.94 + 0.744√p, CI [0.48, 0.95] |
| y_10, p ≥ 50 | 6.05 / 4.31 / 3.62 | M2 | −8.15 + 0.92√p |
| y_10, p ≤ 700 | 3.39 / 2.45 / 2.17 | M2 | −1.96 + 0.48√p |
| y_med, all p | 5.47 / 4.08 / 3.30 | M2 | −3.13 + 0.71√p |
| y_10, non-Singer/krmu (n = 50) | 2.34 / 1.74 / 1.55 | M2 | −1.13 + 0.37√p, CI [0.30, 0.43] |
| y_10, Singer only (n = 24 sets) | 3.66 / 2.94 / 2.84 | growth, rate undetermined | — |
| essential points of stored T, y_10 | 5.92 / 4.50 / 3.54 | M2 | — |

Reading:
- The bulk of the tangent-degree distribution of the best witness grows with p, and √p fits better than log p.
- k_max was not part of the pre-registered fits. 17 of 74 sets at p ≥ 100 (15 of 52 primes) have k_max ≥ 0.1p (p = 397: k = 133; p = 401: k = 201); these are tangent-heavy (Prop O class), not W52-U2.
- At the largest primes the orbit values are not monotone (Singer min k = 14, 12, 10 at p = 461, 499, 631; krmu k = 12, 9, 18, 30, 33 at 461..1229). "Grows like √p" rests on 3 krmu primes.
- The minimum does not grow. The exceptional points are 1–2 per set: m_3 = 1–2 in every kr3/krmu set at p ≥ 251 (`out/khist.tsv`).
- At p ≥ 401, per-prime y_10 values are 9, 12, 12, 10, 9, 18, 30, 33.
- Log vs √ is decided mainly by the four krmu primes 677..1229. Without them (p ≤ 700) M2 still wins, by 11%. Nothing beyond "grows" should be read into the rate (heuristic).

**Population caveat (heuristic).** The stored sets come from different search programs in different ranges of p. Sweep and asymmetric sets dominate p ≤ 151, K_r/kr3 sets 151–397, and Singer and krmu orbit sets dominate p ≥ 401. Orbit sets have k_t constant on orbits, and these orbits are large. So the growth law describes the witnesses we have, not (1..C)-sets at primes in general. A low-tangent prime family at large p is not excluded by these data. Two further confounds: C (C = 4–5 dominate p < 50, C = 8–9 dominate p ≥ 200) and the sets-per-prime aggregation bias (about 13.6 sets per prime at p < 50 against 1.1 at p ≥ 400, which pushes the per-prime minimum down at small p; the per-prime median also selects M2).

**Null comparison (heuristic).** The zero-truncated Poisson with the same mean k is a crude random-load model. It predicts m_8 = 52–1237 low-tangent points at p ≥ 401, where the data show m_8 ≤ 2. Orbit sets are therefore far more tangent-uniform than random (computed from `out/khist.tsv`: zero-truncated Poisson matched to the mean k of M). At p ≤ 400 the K_r sets have m_8 ≈ 2–4p, which is more than the null.

## 3. Exact free sets (Prop F, Prop F_K)

The program is: max Σx_t subject to x_t = 0 unless 1 ≤ k_t ≤ K, and Σ_{t∈L∩X} x_t ≤ |L∩X| − 1 for every line with |L ∩ X| ≥ 2 inside the candidate set.
- Solver: CP-SAT, 1 worker. The time limit was 8 s per instance for p ≤ 41, 3 s for 41 ≤ p ≤ 73 and 1 s from there on (three restarts, logged).
- Time-limited entries are repaired by `greedy_bounds.py`: the best of 30 randomised greedy lower bounds, monotonicity in K, and upper bound min(m_K, |M| − (p+1−K), CP-SAT bound).
- At every p ≥ 400, and at most Singer sets, the instances are trivial or optimal, so the values there are exact.

Coverage under the pre-registered rule (best witness ≥ p/20 at a majority of the 52 primes p ≥ 100), on M:

| K | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| primes covered | 19 | 21 | 26 | 32 | 35 | 40 |
| verdict | no | no | no | formally yes | formally yes | formally yes |

By range (K = 3 / 6 / 8):

| range of p | K = 3 | K = 6 | K = 8 |
|---|---|---|---|
| [100, 200) | 15/18 | 15/18 | 16/18 |
| [200, 300) | 4/16 | 12/16 | 14/16 |
| [300, 400) | 0/10 | 5/10 | 10/10 |
| ≥ 400 | 0/8 | 0/8 | 0/8 |

- The formal coverage for K ≥ 6 comes entirely from p < 400, and those counts depend on the pruning order (p = 19 hesse s = 48: 3-free maximum 0 or 8), so they are lower bounds for the best minimal subset.
- Exact values at p ≥ 400: maximum K-free set ≤ 1 for all K ≤ 8 (Singer sets: 0, since min k = 10–14; krmu sets: the 1–2 exceptional points).
- Singer sets at 163, 269, 281, 359, 461, 499, 631: 0 for K ≤ 7.
- The solid Prop F (K ≤ 3) is the case that matters, since F_K for K > 3 is conditional on H_K. It covers 19/52 primes, none above 263.

**Conclusion (data).** Prop F_K with fixed K does not cover the large-p witnesses. A version with K = K(p) would need K at least the ≈ 1/80-quantile of k on M (a free set of size p/20 inside |M| ≈ 4p), which on the p ≥ 400 orbit sets is the common orbit value ≈ 9–33 at p = 401..1229. The W52 measured yield factor is ≈ (2/3)^K per point, so even K ≈ c·log p gives p^{1−c log(3/2)} essential points, not Θ(p) (heuristic).

## 4. q = 9, 27 controls (`out/q9_q27.txt`)

| q | set | \|M\| | k: min / p10 / med / max | max K-free, K = 3..8 |
|---|---|---|---|---|
| 9 | two-graph (C = 4) | 18 | 1 / 1 / 3 / 3 | 9 (all K) |
| 9 | (1..4), s = 19, 21, 22, 23, 28 | 19–28 | med 1–2 | 9–16 |
| 9 | (1..5), s = 16..26 | 15–20 | med 2–4 | 0 (K = 3, the s = 16 set), else 5–10 |
| 27 | two-graph (C = 4) | 54 | 1 / 9 / 9 / 9 | **1** (all K ≤ 8) |
| 27 | four CP-SAT (1..6)-sets | 70–75 | 1 / 1–2 / 3 / 6–7 | 17–22 (K = 3), 25–26 (K = 8; one set only 26..58 bounded) |

(A CP-SAT (1..5)-set at q = 27 was not found in 2 × 60 s; the q = 9 size-13 and size-20 (1..4) requests timed out at 30 s. These are not evidence.)

- In characteristic 3 the cap-4 two-graph is tangent-heavy (k ≈ q/3) and has no free set at q = 27. This matches Lemma V: C = 4 forces mean k ≥ 0.219q.
- Generic small-q (1..6)-sets are low-tangent with linear free sets, like the primes ≤ 200.
- Nothing here separates primes from q = 9, 27. The tangent and free-set picture tracks C, the family and the size of q, not primality.

## 5. Status summary

- **SOLID:** Lemma V (the classical standard-equation identity; C = 4, 5 cases already in W16/W28); Corollary V+O (asymptotic reduction of NO_4, NO_5 at large p ≡ 2 mod 3, p ≥ max(q0, p1), to smooth Ess_1(7, 0.21), Ess_1(8, 0.08) on the Fermat cubic, all sizes); Lemma FB.
- **DATA:**
  - pre-registered fits (y_10, y_med grow, √p preferred; y_min constant);
  - exact or bounded free sets, with K-free ≤ 1 for all K ≤ 8 at every p ≥ 400;
  - Prop F (K = 3) covers 19/52 primes ≥ 100 and none above 263;
  - q = 9, 27 controls.
- **HEURISTIC:** the population caveat (family mix, C confound, sets-per-prime bias); the Poisson-null comparison; the claim that a growing K(p) cannot give Θ(p) yields; "no percentile bound from two moments, needs Σx³".
- **REFUTED (on the stored data):** "Θ(p) points with O(1) tangents at every prime" (W52 §7 had noted the failure at krmu p ≥ 733; here it holds at all 8 primes ≥ 400, Singer included); "Prop F covers the witnesses".
- **REFUTED (wording):** "W52-U2 is the generic case among the stored witnesses" as written: 15/52 primes ≥ 100 have a witness with k_max ≥ 0.1p.
- **Not settled:** whether W52-U2 is generic for (1..C)-sets at primes in general (only the stored population was tested); W52-U3 (bounded k, dense secant graph) is not observed at p ≥ 400 at all.

**Novelty** (not found in the repo / literature read): only the general-C form of Lemma V, the σ-optimised mean-degree constants 0.219 and 0.081, and the C ≥ 6 vacuity window; Corollary V+O as a combination; the exact free-set census. The C = 4 and C = 5 cases of Lemma V are already in the repo: W16-cap5data (I2), t1 ≥ (4q² − 44q − 9)/16, which equals Lemma V's minimum at C = 5; the W28-p1-mod3stab / W3-supersat4 cap-4 identities; and the method of paper.tex Prop. quad (Béres–Illés / Boros). Lemma V itself is the classical standard-equation identity.

## 6. Files and compute

`scripts/` (run from `scripts/`; Python 3, numpy, OR-Tools; repo read-only):

| script | output | content |
|---|---|---|
| `pgs.py`, `gfq.py` | – | copied from W52 (PG(2,p) and PG(2,q) toolkits) |
| `inventory_all.py` | `out/inventory_all.txt` | all 290 valid files, content hash, family |
| `census_ilp.py` | `out/census_ilp.tsv`, `.log` | tangent statistics on T and M; CP-SAT K-free sets |
| `greedy_bounds.py` | `out/free_bounds.tsv` | repaired lower and upper bounds for time-limited entries |
| `khist.py` | `out/khist.tsv` | m_K = #{1 ≤ k ≤ K} on M |
| `fit.py` | `out/fit.txt` | pre-registered selection, coverage, per-prime table, Lemma V check |
| `q9_q27.py` | `out/q9_q27.txt` | char-3 controls |

`out/PREREGISTRATION.txt` holds the selection rule (timestamped before the runs). Compute was about 55 CPU-min on 1 core at nice 19, including about 5 min of aborted runs with longer time limits. Outputs total 180 KB.

## 7. TRIED_LOG entry draft

### W54-tangent-census — Tangent-degree growth census at primes (W52-U2/U3), pre-registered fits, exact K-free sets, Lemma V
- **Wave / dir:** wave 54, `2026-12-13_wave54_tangent_census/` (memo.md; scripts/inventory_all.py, census_ilp.py, greedy_bounds.py, khist.py, fit.py, q9_q27.py, pgs.py, gfq.py; out/*)
- **Direction:** NO-lens audit of W52's unreduced classes W52-U2/U3 and of the reach of Prop F / F_K.
- **Method & exact parameters:**
  - Data: 290 valid stored prime witnesses, 265 distinct sets, 72 primes 7..1229 (C ≤ 12); minimal subsets by seeded pruning.
  - Statistics: min, 10th percentile and median of k_t.
  - Fits: pre-registered const / log p / √p, leave-one-prime-out RMSE, 10% gain plus bootstrap-CI rule.
  - Free sets: maximum K-free sets K = 3..8 by CP-SAT (1 worker, 8/3/1 s limits), repaired by greedy lower bounds and Lemma FB upper bounds.
  - Controls: q = 9, 27 (two-graph, CP-SAT (1..4)/(1..5)/(1..6)-sets).
  - Compute: about 55 CPU-min.
- **Outcome:**
  - SOLID: Lemma V. (C−1)n_1 = Σ_{3≤j≤C−1}(j−2)(C−j)n_j + s(q+s) − (C+2)s(q+1) + 2C(q²+q+1). For C ≤ 5 the mean tangent degree is ≥ 0.219q (C = 4) or ≥ 0.081q (C = 5); for C ≥ 6 the bound is vacuous on σ ∈ [((C+1) ∓ √(C²−6C+1))/2]. Classical standard-equation identity; the C = 4, 5 cases are already in W16-cap5data (I2) and W28-p1-mod3stab / W3-supersat4; only the general-C form, the constants and the window are not found in the repo.
  - SOLID: Corollary V+O. For sufficiently large p ≡ 2 mod 3 (p ≥ max(q0, p1), p1 ≈ 230 for C = 4, ≈ 1600 for C = 5), NO_4 ⇐ smooth Ess_1(7, 0.21) and NO_5 ⇐ Ess_1(8, 0.08) on the Fermat cubic, for all sizes (W52 Corollary BB had sizes < 2q only). p = 11 (c = 4) shows the restriction matters.
  - DATA:
    - y_10 per-prime min selects √p (−4.9 + 0.74√p; LOO 5.82 / 4.54 / 3.60), robust to p ≥ 50, p ≤ 700 and to excluding Singer/krmu;
    - y_min stays constant (2.85; 1–2 exceptional points per K_r/krmu set);
    - k_max ≥ 0.1p for 17 of 74 sets at p ≥ 100 (15 of 52 primes; p = 397: k = 133, p = 401: k = 201), so "W52-U2 generic" is false as written; the stored witnesses at p ≥ 461 are W52-U2 (orbit-constant k 9–33) up to 2 points with k = 1;
    - Prop F (K = 3) covers 19/52 primes ≥ 100 (none > 263); K = 6–8 cover formally only through p < 400 (counts depend on the pruning order; lower bounds);
    - the maximum K-free set is ≤ 1 for all K ≤ 8 at every p ≥ 400 (exact);
    - q = 27 two-graph has a K-free maximum of 1; generic q = 27 (1..6)-sets have 17–22 (K = 3) and 25–26 (K = 8).
  - HEURISTIC: the population mix, C confound and sets-per-prime bias confound the rate; a growing K(p) gives only p^{1−ε} yields.
- **Why it stopped:**
  - The stored witnesses at p ≥ 461 are W52-U2 up to 2 points with k = 1; at p ≤ 401 a sizable minority is tangent-heavy (Prop O class). No fixed-K Prop F_K covers any stored witness at p ≥ 400.
  - Lemma V moves C ≤ 5 into the Prop O class at large p ≡ 2 mod 3, but Ess itself is open.
  - Nothing in the tangent or free-set data separates primes from q = 9, 27. The remaining gap is "bounded loads ⇒ structure".
- **Untried variants:**
  - A third-moment (collinear-triple) version of Lemma V giving percentile or minimum bounds on k_t for C ≥ 6 at the window centre.
  - A Prop O analogue for p ≡ 1 mod 3 using the Lemma V tangent-heavy point (W54-propO-char3 Prop O_gen with conic repair now gives this at cost ≤ +5; not combined here).
  - A census of non-orbit (asymmetric) witnesses at p ≥ 400 to separate the family effect from p.
  - Prop F_{K(p)} with K ≈ the 1/80-quantile of k under H_K: compute the yield exponent.
  - A k_max census (max over 3 pruning orders per set, per prime), controlling for C and the sets-per-prime bias.
