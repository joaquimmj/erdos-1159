# Wave 38: which sets are the extremal near-misses at primes? Thinned curve unions vs. local search vs. max-entropy

Status: research memo, reviewed (review.md); heuristic data only, NO-GO as a route: compares one local-search floor (reached in ≤ 1.6 s, flat under 4× budget) with Chebotarev unions and the uncalibrated W15 first-moment model; true minimisers at (307, 8) and (401, 10) are structured sets that no search here found. Review edits 1–10 applied.

Data + heuristics; one standard (Chebotarev-level) upper bound. No route to proof.

## 0. Question and notation

PG(2,p), N = p²+p+1 lines. For a point set S, x_L = |S ∩ L| and u(S) = #{L : x_L = 0}/N (missed fraction).
For a cap K, e_K(p) = min{u(S)·N : max_L x_L ≤ K}. W2-amplif: NO ⇔ e_K(p) ≥ p^{2−o(1)} for every fixed K.
W33-synthesis (review) found that unions of 7 cubic graphs, thinned to loads ≤ 12 at p = 307, have u = 0.0007 < m₁₂ = 0.0016,
and concluded that "no extremal principle forces S\*" is refuted for subsets. The lens here: for p ∈ {307, 401, 503} and
K ∈ {5, 6, 8, 10, 12}, compare the smallest u found for

- (a) curve classes: full unions Γ of k random graphs y = f_i(x) (deg f_i ∈ {2,3}), and subsets of Γ obtained by greedy
  thinning to loads ≤ K followed by local search restricted to Γ (mode C); hybrids: Γ as seed, then unrestricted local
  search (mode CF);
- (b) unconstrained hard-cap local search from a random greedy start (mode R). After review, class R is labelled
  "this LS (tl.c)": in every u > 0 R run the best value is reached in ≤ 1.6 s and never improves (review reruns at
  60 s gave identical floors at (503, 5) and (503, 8)), so R is close to greedy plus a short descent, and statements
  about R are statements about this algorithm, not about random-like sets (barrier "LS floor is algorithmic",
  W28-p4 / W29);
- (c) the max-entropy reference m_K (static) and a finite-p first-moment version m_K(p) (§2; this is the
  W15-growth-firstmoment model extended to u > 0).

## 1. Code and checks

- `scripts/tl.c`: one program for all three modes; field tables for any prime power q (q = 9, 27 tested); hard-cap weighted
  tabu search with the move of W28-p4 `hk.c` (add a point on a random uncovered line, for each line through it at load K remove
  the S-point whose removal uncovers least weight), rewritten with an `allow` mask (mode C searches only inside Γ; lines
  missing Γ are counted as "dead"). Every reported best set is re-verified from scratch (missed count and max load) with the same incidence code;
  the review checked three sets ((503, 12), (401, 12), (307, 10), all mode R) with independent code: all blocking.
- Correctness check at q = 27: two monomial graphs y = c₁x³, y = c₂x³ (x³ additive in char 3) give, for c₁/c₂ a non-square,
  exactly the known two-graph cap-4 set (53 affine points, only the line at infinity missed; 54 points with one point at
  infinity): seeds 2 and 4 in `out/smallq.txt`, missGamma = 1. For square ratio the union misses 157 lines (and has max load 6, so it is not a
  cap-4 set at all; review), as the kernel argument predicts (a line y = mx+b misses c x³ iff m/c is a nonzero square and b ∉ image).
- `scripts/run_grid.sh` → `out/grid_p{307,401,503}.txt` (compile first: `gcc -O2 -o tl tl.c -lm`; R: 15 s/run; C, CF:
  6 s/run; seeds 1, 2). Deviation from W33 untried variant (4), which asked for 10× the W28-p4 budget (60 s): 15 s (R)
  and 6 s (C/CF) were used; the review rerun shows that the budget does not matter for R.
- `scripts/gibbs.py` → `out/gibbs.txt` (m_K, σ(K), m_K(p)); `out/smallq.txt` (q = 9, 27, 29, 31 at K = 4; a hand summary of
  RESULT lines, not raw output; the commands had the form `./tl <q> 4 <T> <seed> <mode> <spec>` with the fields shown
  in each line, but the time limit T was not recorded).
- Compute: about 50 core-minutes at nice 19, one core (grid ≈ 33 min, gibbs.py ≈ 15 min, killed by its 900 s limit
  before K = 10, 12 of the finite-p table).

## 2. References: derivations

**(c1) Static max-entropy m_K** (heuristic; reproduces W33). For |S| = s = μ(N/(q+1)) the identities Σx_L = s(q+1),
Σx_L(x_L−1) = s(s−1) fix E x = μ, E x(x−1) = μ² (q → ∞). Treat the N loads as independent with reference law Poisson(μ)
(the load law of a random s-set). By Sanov, the probability that the load histogram is h is exp(−N·D(h‖Pois_μ)+o(N)); on the
moment manifold the exact moments are typical, so conditioning on them costs nothing exponential. The most probable
histogram supported on {0..K} minimises D subject to the two moments: h_k ∝ e^{ak+b k(k−1)}/k! (exponential family; KKT).
m_K := min_μ h₀ of this law: 0.184, 0.109, 0.063, 0.036, 0.020, 0.0058, 0.0016 for K = 4, 5, 6, 7, 8, 10, 12.

**(c2) Finite-p first-moment version m_K(p)** (heuristic; this is the **W15-growth-firstmoment** model — binomial
base, exact moments, exact ln binom(N,s), KL dual — at h₀ = 0, extended here to h₀ > 0. W15's review found the model
uncalibrated: known witnesses beat it by about e^33 to e^220. W15's thresholds (p_8 = 373, p_10 = 1361) agree with
m_8(307) = 0, m_8(401) > 0, and imply heuristically m_10(p) = m_12(p) = 0 at p ≤ 503). (c1) ignores the price of the truncation.
The expected number of s-sets with histogram h is binom(N,s)·exp(−N D(h‖B)), B = Bin(q+1, s/N). So random-like sets with
histogram h are expected iff N·D(h‖B) ≤ log binom(N,s) ≈ s log(eN/s), i.e. D ≤ E(s) ≈ μ log(eq/μ)/q. Define
m_K(p) = min_s min{h₀ : supp h ⊆ {0..K}, exact moments, D(h‖B) ≤ E(s)}. KKT gives h_k ∝ B_k e^{ak+bk(k−1)−c[k=0]}; `gibbs.py`
bisects on c. Asymptotics: the truncation alone costs D ≈ P(Pois(μ) > K) ≈ μ^{K+1}/(K+1)!, so feasibility forces
μ ≲ ((K+1)! ln p / p)^{1/K} → 0, hence **m_K(p) → 1 as p → ∞ for every fixed K**, with 1 − m_K(p) ≍ ((K+1)! ln p/p)^{1/K}. (Consistency check from review: this rate matches the Bennett–Bohman
random-greedy independent-set bound for the (K+1)-uniform hypergraph of collinear (K+1)-sets, size ≈ p^{1−1/K}(log p)^{1/K}.)
Values (`out/gibbs.txt`):

| K | 307 | 401 | 503 | 1009 | 10007 | 10⁶+3 |
|---|---|---|---|---|---|---|
| 4 | 0.240 | 0.259 | 0.275 | 0.326 | 0.517 | 0.835 |
| 5 | 0.118 | 0.132 | 0.143 | 0.181 | 0.334 | 0.657 |
| 6 | 0.047 | 0.057 | 0.066 | 0.093 | 0.205 | 0.496 |
| 7 | 0.011 | 0.017 | 0.023 | 0.042 | 0.116 | 0.347 |
| 8 | 0.000 | 0.0005 | 0.0034 | 0.015 | 0.064 | 0.241 |

(K = 10, 12 not computed: budget; by W15's thresholds they are model-zero at p ≤ 503, so LS falls short of the model at
(401/503, 10).) m_K(p) is the first-moment "random-like" reference (uncalibrated, W15); m_K is the value obtained with
the entropy budget dropped (m_K(p) → 1, not m_K; corrected in review). In the W33 comparison "thinned cubics beat
m₁₂", the reference was this static constant.

**(a') Algebraic reference σ(K)** (solid modulo the standard Chebotarev density theorem for the family f(x) − mx − b,
whose Galois group over F_p(m,b) is S_d for generic f and p > d; "generic" means f_i outside a proper Zariski-closed set
of coefficient tuples, with the Goursat condition: the joint group is S_{d_1}×…×S_{d_k} unless quadratic resolvents
coincide or two covers are isomorphic). For a full union Γ of generic graphs of degrees d_i,
a non-vertical line meets graph i in r_i points with the law of fixed points of a random element of S_{d_i}, independently in
the limit (generic coefficients: the joint group is the product). So max load = max(Σd_i, k) (vertical lines have load k,
the line at infinity load 0), and u(Γ) = ∏ der(d_i)/d_i! + O_k(p^{−1/2}). Hence for every fixed K and p large,
**e_K(p)/N ≤ σ(K) + O_K(p^{−1/2})**, σ(K) = min over Σd_i ≤ K: 0.25, 1/6, 1/9, 1/12, 1/18, 1/36, 1/81 for K = 4, 5, 6, 7, 8, 10, 12
(cubics, plus two conics when K ≡ 1 mod 3: K = 4 is 2+2, K = 7 is 3+2+2, K = 10 is 3+3+2+2; corrected in review).
(This is W25-structure-recipes §4 / the W33 Closure Lemma and Prop 3.6 / AGY read as an upper bound; not new.)

Consequence (heuristic, from (c2) and (a'); the model is uncalibrated, W15): for each fixed K there is a crossover p×(K)
above which full algebraic unions beat the first-moment prediction: m_K(p×) = σ(K) gives p× ≈ 350 (K = 4), ≈ 800 (K = 5), ≈ 1500 (K = 6),
≈ 5000 (K = 7), ≈ 8000 (K = 8), growing roughly exponentially in K (interpolated from the table).

## 3. Data: minimum missed fraction u (two seeds; value shown = better seed, the other within the stated range)

| K | class | p = 307 | p = 401 | p = 503 | trend in p |
|---|---|---|---|---|---|
| 5 | R (this LS, tl.c) | 0.1965 | 0.2148 | 0.2336 | rising |
| 5 | full 3+2 (σ = 0.1667) | 0.1656 | 0.1654 | 0.1657 | flat |
| 5 | CF from 3+2 | 0.1655 | 0.1654 | 0.1657 | = seed (rigid) |
| 5 | CF from one cubic | 0.1706 | 0.1831 | 0.1965 | rising |
| 5 | C thinned 2 / 3 cubics | 0.229 / 0.230 | 0.236 / 0.252 | 0.244 / 0.269 | rising, worst |
| 6 | R | 0.1018 | 0.1174 | 0.1327 | rising |
| 6 | full 3+3 (σ = 1/9) | 0.1102 | 0.1102 | 0.1101 | flat |
| 6 | CF from 3+2 (hybrid) | **0.0899** | **0.1007** | 0.1116 | rising |
| 6 | C thinned 3 / 4 cubics | 0.110 / 0.133 | 0.111 / 0.147 | 0.111 / 0.159 | 3: flat (=3+3 inside), 4: rising |
| 6 | full 2+2+2 (1/8) | 0.122 | 0.123 | 0.124 | flat |
| 8 | R | 0.0160 | 0.0228 | 0.0279 | rising (≈ p^{1.1}) |
| 8 | CF from 3+3+2 | **0.0156** | **0.0203** | **0.0240** | rising |
| 8 | full 3+3+2 (σ = 1/18) | 0.0549 | 0.0544 | 0.0550 | flat |
| 8 | C thinned 4 / 5 cubics | 0.041 / 0.036 | 0.047 / 0.043 | 0.050 / 0.049 | rising |
| 10 | R | 0 | 0.00037 | 0.00172 | rising from 0 |
| 10 | full 3+3+2+2 (1/36) | 0.0275 | 0.0273 | 0.0274 | flat |
| 10 | C thinned 7 cubics (3^{−7} = 0.00046) | 0.0050 | 0.0083 | 0.0100 | rising |
| 12 | R, CF | 0 | 0 | 0 | blocking sets |
| 12 | full 4 cubics (1/81) | 0.0122 | 0.0123 | 0.0120 | flat |
| 12 | C thinned 7 / 9 cubics | 0.00039 / 0.000063 | 0.00035 / 0.000043 | 0.0011 / 0.000051 | 9: flat at 3^{−9} = 5.1·10^{−5} |

Small q (K = 4, `out/smallq.txt`): q = 9: R reaches u = 0. q = 27: R floor 0.119; two additive cubics give u = 1/757 in
the C run (only the line at infinity missed) and u = 0 after adding one point at infinity (the known set, verified
independently in review; R never finds it). p = 29, 31: R 0.126, 0.135; two conics 0.234; the same monomial-cubic pair at p = 29: 0.148–0.23.
So at q = 27 the extremal set is algebraic and invisible to unconstrained search; at p = 29, 31 random-like search wins.

Checks against earlier waves: R floors agree with W28-p4 hk (K = 5: 0.197/0.217 at 307/401; K = 6: 0.103/0.121); W33's
thinned 7-cubic value at (307, 12) is improved (0.00039–0.00057 against W33's 0.0007–0.0008), not reproduced.

## 4. Findings

1. **The W33 "thinned cubics beat random" comparison is void in both directions (data).** At K = 12 (and K = 10
   at 307) unconstrained search finds blocking sets (u = 0) at all three primes in < 1 s; the thinned 7-cubic sets
   (u ≈ 4·10^{−4}) lose. But both W33's original "algebra is a handicap" argument and its review refutation compared
   against the static m_K, which is not a lower envelope for anything; so both are void, and W33's final status
   ("whether an extremal principle forces S\* is open") is unchanged (corrected in review from "artefact"). e_12(307) = 0
   (indeed e_8(307) = 0) already followed from the W24 kr:3 cap-8 set, and e_12(401) = 0 from the W25 cap-9 set at 401;
   this wave's LS runs are not needed for the point. (The draft sentence "LS beats or matches m_K(p) where it is defined" is
   false and withdrawn: R lies above m_K(p) in every computed cell — K = 5, 307: 0.197 vs 0.118; K = 6, 307: 0.102 vs
   0.047; K = 8, 307: 0.016 vs 0; K = 8, 401: 0.023 vs 0.0005.)
2. **Thinning is not free, and thinned unions rise with p and never win (data, heuristic explanation).** Only
   K = 12, k = 9 reached the dead floor 3^{−k} (thinning plus add-back, in 0 s). All other thinned unions sit above their
   floor (K = 8, k = 4/5: 0.036–0.050 against 0.012 and 0.004; K = 10, k = 7; K = 12, k = 6/7 at 401/503) and, apart
   from K = 12, k = 7 (0.0004 → 0.0004 → 0.0011), rise steadily with p (K = 5, 3 cubics: 0.230 → 0.252 → 0.269; K = 10,
   7 cubics: 0.0050 → 0.0083 → 0.0100). (The draft rule "real thinning iff k > K − 3" and the example "K = 6, k = 3 sits
   at its dead floor" are withdrawn: the floor there is 3^{−3} = 0.037, and 0.110 = 1/9 comes from keeping two full
   cubics.) Heuristic reason: choosing which
   Γ-points to drop on the overloaded lines (a constant fraction by Chebotarev) is itself a capped covering problem on
   ~kp points with degree ~p, and the first-moment argument of §2 applies to it with entropy ~kp·H(θ) against a cost ~p².
3. **Full (unthinned) algebraic unions are flat in p (known: Chebotarev, W25 §4, W33), this LS's floor rises; for small K
   the algebraic sets already beat this LS.** (All crossovers below are against this LS, not against random-like sets.)
   K = 5: σ = 1/6 beats R at all of 307–503 (and at 307 R's floor is above it by 19%, at 503 by 41%). K = 6: crossover
   between 307 and 401 (R 0.102 → 0.133 against 1/9). K = 8: R still 2–3.5× below σ = 1/18 but rising ≈ p^{1.1};
   extrapolated crossover (against this LS) ≈ 900–1000. K = 10, 12: R reaches 0, no algebraic class with bounded k can
   (AGY); but structured sets also reach 0 at (307, 8) (kr:3) and (401, ≤ 10) (μ4 cap-9 set, W25).
4. **The best sets found are hybrids, not pure classes.** At (307, 6) and (401, 6) the minimum is "cubic + conic + a free
   search fill" (0.090, 0.101), below both pure classes; at K = 8 seeding with 3+3+2 helps by 3–14%. When Σd_i = K the full
   union is rigid (every off-Γ point lies on a load-K line), and the unrestricted search cannot leave it (CF = seed at
   (·, 5) from 3+2 and at (401/503, 6) from 3+3).
5. **Scaling of the minimum found (data + heuristic; about this LS).** For fixed K: min-found u(p) ≈ min(R(p), hybrid(p), σ(K)); R rises with p
   (K = 5: +0.037 over 307→503; K = 6: +0.031; K = 8: ×1.75), σ(K) is constant, so the envelope is eventually flat at
   σ(K)-type values. Across K at fixed p: R(p,K) falls roughly like e^{−0.9K}–e^{−1.1K} between K = 5 and 8
   (307: 0.197, 0.102, 0.016) and hits 0 near K ≈ 10 at p ≈ 300–400; σ(K) ≈ 3^{−K/3} = e^{−0.37K}.

## 5. Verdict on the lens

- **Regime split among the sets found, not domination by one class.** For fixed K and p beyond a crossover p×(K) against
  this LS (data: p× < 307 for K = 5, ≈ 350 for K = 6, ≈ 10³ for K = 8; uncalibrated model (c2): exponential in K), the
  best sets found are *full* bounded-degree curve unions (or curve + small fill). Below the crossover — and in particular
  in the regime where blocking sets exist at all (K ≳ ln p) — in this grid only unconstrained or hybrid search reached
  u = 0; structured sets reach 0 at q = 27 (+1 point), (307, 8) (kr:3) and (401, ≤ 10) (μ4). Thinned curve unions
  (S\*-type subsets with genuine thinning) never win here; they rise with p like this LS.
- **Extremal inverse statement.** The data make the following plausible (heuristic, labelled as such):
  *(X_K) for fixed K, e_K(p)/N → σ*(K) > 0, where σ*(K) is an infimum over definable (bounded-complexity) sets with loads ≤ K,
  and near-minimisers are close to such sets.* (X_K) for all K would give the robust form of NO. But (i) the evidence is
  the comparison of two heuristics (no lower bound on e_K for any set), (ii) it lives at fixed K with u bounded away from 0,
  while the question is whether u = 0 is reachable at fixed C — exactly the step "bounded loads ⇒ structure" that waves 30–33
  could not supply, (iii) at K = 8, p = 307 the true minimum is 0, attained by a structured kr:3 set (W24-kcensus) that none
  of the three classes finds, and likewise at (401, 10) e_10(401) = 0 by the W25 cap-9 μ4 set (1603 points) while the
  table shows 0.0004: search-based "dominance" says nothing about the true extremisers. (X_K) is S\*(K) with an
  extremal hypothesis added; it inherits W33's vacuity (it is equivalent to NO_K once σ*(K) > 0 is known, and σ*(K) > 0 over
  all complexities is open: AGY/Chebotarev give positivity only per bounded complexity).
- What is not found in the repo / literature read: the extension of the W15 first-moment model to u > 0 and the
  limit-1 statement for m_K(p); the observation that the W33 m₁₂ comparison sits in the blocking regime; the hybrid
  minima at K = 6 (data). The flatness of full unions is known (Chebotarev).

ROUTE TO PROOF: no — extremal near-misses at fixed small K and large p are algebraic (full curve unions), but this is a
comparison of heuristics in the u > 0 regime; it gives no lower bound on e_K and no mechanism forcing structure at u = 0.

## 6. Labels

- solid: code checks (q = 27 two-graph set recovered; all reported sets re-verified); e_K(p)/N ≤ σ(K) + O(p^{−1/2})
  (standard Chebotarev); all table values as upper bounds for e_K(p)/N.
- heuristic: m_K, m_K(p) (W15 model extended, uncalibrated) and its limit 1; crossover estimates (against this LS);
  explanation of thinning degradation; (X_K); everything said about class R (it is one algorithm's floor).
- refuted: "thinned curve unions beat random-like sets" as a general statement (the W33 comparison and its refutation
  were both against the static m_K, so both are void); the draft claims "LS beats or matches m_K(p)", "k > K − 3
  thinning rule", "K = 6, k = 3 at dead floor", "cubics plus at most one conic", "only random-like sets reach u = 0".

## 7. TRIED_LOG entry draft

### W38-thinning-extremal — Extremal near-misses at primes: thinned curve unions vs. hard-cap local search vs. max-entropy
- **Wave / dir:** wave 38, `2026-12-12_wave38_thinning_extremal/` (memo.md; scripts/tl.c, run_grid.sh, gibbs.py; out/grid_p307/401/503.txt, gibbs.txt, smallq.txt, grid.log). Reviewed (review.md; required edits 1–10 applied).
- **Direction:** NO (extremal / inverse statement S\*), data + heuristics.
- **Method & exact parameters:**
  - tl.c (compile `gcc -O2 -o tl tl.c -lm`): hard-cap weighted tabu search (W28-p4 move, rewritten, any prime power q) in three modes: R ("this LS": unconstrained, random greedy start; best reached in ≤ 1.6 s, no later improvement), C (inside a union Γ of k random graphs of degree 2/3; greedy thinning then restricted search), CF (unconstrained from the thinned Γ). Best sets re-verified.
  - p ∈ {307, 401, 503}, K ∈ {5, 6, 8, 10, 12}; R 15 s, C/CF 6 s per run (below the 10× W28-p4 budget asked by W33 variant (4); review reruns at 60 s unchanged); seeds 1, 2; 6 curve specs per K (full unions with Σd = K, thinned 2–9 cubics, hybrids).
  - References: static m_K (W33), finite-p first-moment m_K(p) (the W15-growth-firstmoment model extended to u > 0, uncalibrated per W15's review; Sanov + log binom(N,s) budget, KKT family h_k ∝ B_k e^{ak+bk(k−1)−c[k=0]}), σ(K) = best full Zariski-generic union (Chebotarev; cubics plus two conics when K ≡ 1 mod 3). q = 9, 27, 29, 31 at K = 4. About 50 core-min, nice 19.
- **Outcome:**
  - Full unions are flat in p at σ(K) (1/6, 1/9, 1/18, 1/36, 1/81 for K = 5, 6, 8, 10, 12; known); this LS's floors rise: K = 5: 0.197/0.215/0.234, K = 6: 0.102/0.117/0.133, K = 8: 0.016/0.023/0.028, K = 10: 0/0.0004/0.0017, K = 12: 0 (blocking) at all three.
  - Full algebraic unions beat this LS at K = 5 (all three p) and K = 6 (p ≥ 401); best found at (307/401, 6) is a hybrid cubic+conic+fill (0.090/0.101). K = 8: this LS 2–3.5× below 1/18, extrapolated crossover against this LS ≈ 10³.
  - Thinned unions never win: only K = 12, k = 9 reached its dead floor 3^{−k}; all others sit above it and (apart from K = 12, k = 7) rise with p (K = 5, 3 cubics: 0.230→0.269; K = 10, 7 cubics: 0.005→0.010). (No "k > K−3" rule.)
  - The W33 "7 thinned cubics beat m₁₂ at p = 307" is in the blocking regime: unconstrained search finds cap-12 (and cap-10 at 307) blocking sets in < 1 s; e_12(307) = 0 already followed from the W24 kr:3 cap-8 set. The comparison with static m_K is void in both directions, and W33's status (open) is unchanged. W33's thinned value is improved (0.00039–0.00057 against 0.0007–0.0008). This LS lies above m_K(p) in every computed cell. m_K(p) → 1 for every fixed K (1 − m_K(p) ≍ ((K+1)! ln p/p)^{1/K}); m_K(p) = σ(K) at p ≈ 350/800/1500/8000 for K = 4/5/6/8.
  - q = 27, K = 4: two additive cubics give u = 1/757, and u = 0 after adding one point at infinity (known set), search floor 0.119; p = 29, 31: search 0.13 beats curve classes. In this grid only unconstrained/hybrid search reached u = 0 at primes; structured sets reach 0 at (307, 8) and (401, ≤ 10).
  - Extremal statement (X_K) "e_K(p)/N → σ*(K) > 0, minimisers near-definable" made plausible for fixed small K, but it is S\* plus an extremal hypothesis, a comparison of heuristics in the u > 0 regime, and contradicted as a description of true minimisers at (307, 8) (kr:3 blocking set exists, found by no class here) and (401, 10) (W25 cap-9 μ4 set). ROUTE TO PROOF: no.
- **Why it stopped:** budget used; the comparison is decided (regime split), and it cannot touch u = 0 at fixed C.
- **Untried variants:** a stronger optimiser (simulated annealing, or LS seeded from the kr:3 / μ4 sets at 401/503), to separate "random-like" from "this LS"; K = 7, 9 and p ∈ {1009, 2003} to locate the K = 8 crossover directly; m_K(p) for K = 10, 12 (gibbs.py too slow: vectorise); curve classes with non-graph curves (general plane cubics, torus orbits as in kr:3) and algebraic thinning (character conditions) as definable thinned sets; LS seeded with kr:3 near-misses at 401–503 for K = 8; hybrid "full union with Σd = K−1 + fill" across K.
