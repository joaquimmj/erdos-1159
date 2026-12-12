# Wave 22, lead C: first-moment models for G-invariant cap-K blocking sets of PG(2,p)

Date: 11 December 2026. Internal memo, not committed. Scripts and raw outputs:
`scratch:w22/C/` (listed at the end).

## 0. Summary

- **Solid, new to the repo (novelty against the literature not checked):** cap-7 blocking sets of PG(2,163) (513 points)
  and PG(2,191) (637 points). Each is a union of 3 orbits of a Singer subgroup extended by the Frobenius
  (singer:57:1 and singer:91:1). All three verifiers print OK (src/verify.py, compute/sweep/verify_pairs.py,
  indep_check.py). Files: `witnesses/` next to this memo. So c(PG(2,163)) ≤ 7 and c(PG(2,191)) ≤ 7.
- **Proved (about the models, not about planes):**
  - (P1) In the product-measure model, if every line meets at least k\*(K) usable orbits, then log E_G ≤ −(c_K/4)·n,
    where n is the number of point orbits and c_K = min over μ of [e^{−μ} + P(Poi(μ) > K)]. Numerically
    c_5 = 0.123, c_6 = 0.083, c_7 = 0.056. This holds for any group of collineations of any finite plane.
  - (P2) For |G| = g fixed, log E_G(x) = (1/g)·log E_1(x) + O_{g,K}(p). So the symmetric threshold K_G(p) and the
    plain threshold K_1(p) agree to first order, and for fixed K, E_G(K,p) ≤ exp(−c·p²/g) once p is beyond the
    plain threshold.
  - (P3) In the plain model (no moment conditioning), the threshold is K_1(p) ~ e·ln p. This matches the
    Erdős–Silverman–Stein random construction. The "1.05 ln p" quoted for the repo model is not the slope of that
    model either: its thresholds (reproduced exactly: 11, 31, 79, 181, 373, 727, 1361 for K = 4..10) give
    K/ln p = 1.67, 1.46, 1.37, 1.35, 1.35, 1.37, 1.39, rising after K = 8.
  - The tool used throughout is a known lemma (Brauer/Block): any collineation group has as many point orbits as
    line orbits. It held (n = m) in every one of the 489 cached orbit structures (p = 13..397).
- **Heuristic:** the answer to the key question is no, under every model variant tried here. Symmetry does not change
  the growth law; it only rescales the exponent by about 1/|G|. For fixed K, E_G(K,p) → 0 for every group family
  computed, and the sum over p converges. The K = 7 successes of the sweep live in a "few-orbit lottery" regime:
  1 to 5 orbits, often with exact solution counts of 1 or 2. In that regime the product-measure model is wrong by 10–30 nats.
  The fixed-size variant gets it right (e.g. p = 107: predicted log E = 0.65, actual count 2).
- **Model quality (measured, small p only):** no single variant is calibrated in all regimes.
  - Exact counts on 80 (p, G, K) instances with p ≤ 31: the best predictor is mid = (x1 + mc)/2. Error in nats:
    median −1.3, sd 1.2 (28 complete counts); AUC 0.996 for count > 0 vs count = 0.
  - For very few orbits (n ≤ 30), the fixed-size variant (fixr) is best: median error +0.6, sd 1.0.
  - The product-measure model x1 and fixr both wrongly predict cap-4 sets at p = 17..29. All tested groups have 0
    such sets.
- **Predictions for K = 5 (heuristic):**
  - Best-ranked instances not yet refuted: p = 47 under singer:1:1 (Frobenius only, 753 orbits); p = 53 under
    singer:7:0; p = 47 tetra; p = 53 singer:1:1; p = 61 singer:13:0; p = 53 tetra.
  - All have mid between +6 and −18. For calibration, the one known K = 5 group success (p = 41, tetra) has mid = −5.5.
  - In the group sweep (p = 41..211), the maximum over groups of the K = 5 value is negative from p = 97 on (x1) and
    from p = 101 on (fixr). The model predicts no invariant cap-5 sets for p ≳ 100–150 beyond rare few-orbit
    coincidences.

## 1. Setting and the model variants

G ≤ PGL(3,p) acts on the N = p²+p+1 points and lines. An invariant set is a union of point orbits O_1..O_n. Its load on
a line depends only on the line orbit L_j. For a representative ℓ_j, the load is X_j = Σ_i c_{ji} ξ_i, where
c_{ji} = |ℓ_j ∩ O_i| and ξ_i ∈ {0,1}. An orbit is *usable* if every c_{ji} ≤ K; other orbits are excluded. All
structures (orbit sizes and, for every line orbit, the exact multiset of c_{ji}) are computed by
`orbstruct.py`. It uses the sweep's own group generators (`compute/sweep/gsweep.py gens_for`, `groups3.py`), so
the groups are exactly those of the sweep. Checks: Σ_i c_{ji} = p+1 on every line, and orbit sizes sum to N.
The sweep's nP values are reproduced (e.g. p = 41 tetra n = 155, p = 109 singer:21:1 n = 191).

Variants. All use the exact per-line-orbit generating function Π_i((1−x_i) + x_i z^{c_ji}) truncated at z^K, and
independence only across line orbits.

| name | definition of log E_G |
|---|---|
| x1 | max over x of [n_u·h(x) + Σ_j ln P_x(1 ≤ X_j ≤ K)]: each usable orbit is chosen independently with probability x (h = binary entropy) |
| xs | same with one x per orbit-size class (Nelder–Mead) |
| fixr | log Σ_r C(n_u, r)·Π_j P_r(1 ≤ X_j ≤ K): a uniformly random r-subset of the usable orbits; P_r is computed exactly by a DP over (number chosen ≤ K, load ≤ K) per line, with hypergeometric weights |
| special | the (up to 10) short usable orbits are enumerated exactly; the rest are a uniformly random r-subset |
| mc | x1 plus the Chernoff/Sanov cost of the two plane identities Σ_j b_j X_j = s(p+1) and Σ_j b_j X_j(X_j−1) = s(s−1), with s = x·Σ a_i. This is the G-analogue of the repo's `fm2.py`. |
| mid | (x1 + mc)/2: an empirical blend, chosen after seeing the calibration |

G = 1 versions: plain = N·h(x) + N·ln P(1 ≤ Bin(p+1,x) ≤ K); fixr = hypergeometric; mc = `fm2.py`.
My mc code reproduces `fm2.py`'s thresholds exactly (p_C = 11, 31, 79, 181, 373, 727, 1361 for C = 4..10).

Plain-model thresholds for G = 1 (last prime with log E_1 ≥ 0, computed by `triv.py`):

| K | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|
| plain p_K | 19 | 47 | 97 | 181 | 337 | 601 | 1051 | 1789 | 5059 | 22307 |
| K/ln p_K | 1.02 | 1.04 | 1.09 | 1.15 | 1.20 | 1.25 | 1.29 | 1.34 | 1.41 | 1.50 |
| mc p_K | – | 11 | 31 | 79 | 181 | 373 | 727 | 1361 | | |

The plain model is plainly wrong at K = 3 and 4: c ≥ 4 for q ≥ 5 is a theorem, yet the model has K = 3 sets up to
p = 19. The mc model is too pessimistic at K = 5: cap-5 sets are known at p = 37, 41 and 43, beyond its threshold 31.
The truth lies between the two, as the calibration below also shows.

## 2. Proved statements (about the models)

**(F) Block/Brauer lemma (known; Dembowski 1968, Hughes–Piper Thm 13.4).** A collineation group of a finite projective
plane has equally many point orbits and line orbits. Checked in all 489 cached structures (n = m in all cases).
This lemma is what makes the per-orbit balance "entropy of one point orbit vs. failure of one line orbit" meaningful.

**(P1) Proposition.** Fix K. Let G be any collineation group of a projective plane of order q. Let k_j be the number of
usable orbits meeting ℓ_j, and k_min = min_j k_j. There are constants k\*(K) and c_K > 0 such that, if k_min ≥ k\*(K),
then for all x ∈ [0,1]:

    n_u·h(x) + Σ_j ln P_x(1 ≤ X_j ≤ K) ≤ −(c_K/4)·n.

*Proof.*
- Since every chosen usable orbit adds at least 1 to the load, {1 ≤ X_j ≤ K} ⊆ {1 ≤ Y_j ≤ K}, where
  Y_j ~ Bin(k_j, x) counts the chosen orbits on ℓ_j.
- Le Cam gives d_TV(Bin(k,x), Poi(kx)) ≤ kx². So P(1 ≤ Y ≤ K) ≤ 1 − c_K + kx·x whenever kx ≤ M′.
- Chernoff gives P(Bin(k,x) ≤ K) ≤ e^{−kx/8} whenever kx ≥ 2K.
- Take M′ = max(2K, 8 ln(2/c_K)) and M = max(M′, 8 ln 2 + 2c_K).
- Case x ≤ M/k_min. Every line factor is at most 1 − c_K/2 as soon as k_min ≥ 2MM′/c_K. The entropy is at most
  n·h(M/k_min), which is ≤ n·c_K/4 for k_min large. Since m = n by (F), the total is ≤ −n·c_K/4.
- Case x > M/k_min. Every line has k_j·x > M, so every line factor is ≤ e^{−M/8}. The entropy is ≤ n·ln 2.
  The total is ≤ n(ln 2 − M/8) ≤ −n·c_K/4. ∎

The constant k\* from this proof is large: about 8·10³ for K = 5. The proposition is qualitative.

- If |G| ≤ K, all orbits are usable and k_j ≥ (q+1)/K.
- For a Singer subgroup C_d (semiregular), each line satisfies Σ_O c(c−1) = d−1 (each difference occurs once). So at
  most (d−1)/K points of a line lie in unusable orbits, and k_j ≥ (q+1)/(2K) when d ≤ K(q+1)/2.
- In both cases the proposition gives E_G ≤ exp(−c_K·q/(8K)) for q ≥ q_0(K).

Values: c_4 = 0.183, c_5 = 0.123, c_6 = 0.083, c_7 = 0.056 (attained at μ = 2.2, 2.6, 3.0, 3.4).

**(P2) Proposition (bounded groups, sketch with all steps).** Let |G| = g be fixed and x = λ/p with λ in a compact
subset of (0,∞). Then |log E_G(x) − (1/g) log E_1(x)| ≤ C(g,K,λ)·p, provided no line orbit is dead.
- A non-identity element of PGL(3,p) fixes at most p+2 points. So at most (g−1)(p+2) points and lines lie in
  non-regular orbits, and |n − N/g| ≤ (g−1)(p+2).
- On a line with trivial stabiliser, two of its points in the same orbit come from some γ ≠ 1, and ℓ ∩ γ⁻¹ℓ is one
  point. So Σ_O c(c−1) ≤ g−1, and the load differs from Bin(p+1,x) in total variation by at most 2(g−1)x. This
  changes ln P by O(g/p) per line, which is O(p) over the N/g regular line orbits.
- Non-regular line orbits number O(gp), and each contributes O(1).

Consequences:
- For fixed K beyond the plain threshold, log E_1 ≈ N·ln(1 − c_K + o(1)), so log E_G ≤ −c·N/g + O(p) → −∞.
- For K = κ·ln p with κ off the threshold, the O(p) error is smaller than the main term of order p·ln p/g. Hence
  K_G(p)/K_1(p) → 1 for every fixed g.

**(P3) In-model asymptotics of the plain threshold.** Put x = a·ln p/p and K = κ·ln p.
- The empty-line term needs p^{−a} ≲ ln²p/p, so a ≥ 1.
- The upper tail P(Poi(a ln p) > κ ln p) = p^{−(κ ln(κ/a) − κ + a) + o(1)} must also be ≲ p^{−1}. At a = 1 this means
  κ ln κ ≥ κ, so κ ≥ e.
- Hence K_1(p) ~ e·ln p, with slow convergence (table above: 1.50 at K = 15).
- I did not derive the asymptotic slope of the mc model.

## 3. Comparison with the sweep (387 distinct (p, K, group) verdicts from all sweep logs)

Sources:
- the runs 48454282389 and 48752251757 (`xlogs/sweep/*.txt`, `sweep_*.log`);
- the W4 logs (`notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/`);
- the W15 logs.

Verdicts: 16 SAT, 176 UNSAT (uncertified kissat, 59 of them trivially dead: some line orbit has no usable orbit), and
195 TIMEOUT. The AUC below is P(model value of a SAT case > that of an UNSAT case), over non-dead UNSAT cases:

| K | n SAT / UNSAT | x1 | fixr | special | mc | mid |
|---|---|---|---|---|---|---|
| 5 | 1 / 75 | 1.00 | 1.00 | 1.00 | 0.89 | 1.00 |
| 6 | 2 / 32 | 0.88 | 0.80 | 0.75 | 0.88 | 0.86 |
| 7 | 13 / 10 | 0.86 | 0.77 | 0.75 | 0.85 | 0.85 |

Caveats:
- UNSAT is not certified.
- The sweep stops at the first SAT for each K and tries groups in order of size, so the sample is biased.
- With 1 or 2 SAT cases at K = 5 and 6, the AUC is anecdotal.

The informative part is the K = 7 SAT values of x1: −28.9 (hesse, p = 139), −18.2 (hesse, 97), −16.8, −16.2
(singer:127:1, 107), −15.8 (singer:73:1, 137), −9.0 (klein, 71) and so on. A first moment of e^{−16} cannot explain
these. Exact enumeration (`bfcount.py`, `sols.py`) shows what they are:

| p, group, K | n orbits (usable) | exact number of invariant solutions | the solution | x1 | fixr | special |
|---|---|---|---|---|---|---|
| 107 singer:127:1, 7 | 31 (15) | 2 | a single orbit of size 381 | −16.2 | **+0.65** | +1.2 |
| 71 klein, 7 | 41 (35) | 1 | orbits 21 + 168 | −9.0 | −1.1 | +1.0 |
| 97 hesse, 7 | 61 (43) | 1 | orbits 9 + 12 + 216 | −18.2 | −7.2 | +0.8 |
| 59 icosa, 7 | 75 (70) | ≥ 50 | 4–5 orbits | −1.2 | +5.5 | +10.4 |
| 41 icosa, 5 | 41 (28) | 0 | – | −7.7 | −3.1 | +1.0 |
| 41 octa, 5 | 89 (83) | 0 | – | −5.4 | +1.0 | +8.1 |

So the large-group successes are few-orbit sets with tiny solution counts. The product-measure model fails there
because, for large groups, a line meets most of the n orbits. The fluctuation of the number of chosen orbits then
dominates P(empty line). Conditioning on the number of orbits (fixr) removes this. fixr predicts these cases well but
gives false positives at K = 5. The "special" variant over-counts.

## 4. Calibration against exact counts (p ≤ 31)

`bfcount.py` counts all invariant solutions: exhaustive when n_u ≤ 22, otherwise cadical enumeration capped at 3000
solutions or 40 s. It ran on 80 instances (p = 17..31; octa, tetra, icosa, hesse, hesse_sub, klein, and Singer
subgroups with n ≤ 150; K = 4..7). The full list of 472 jobs did not finish. Error = model − ln(count), over the 28
complete counts > 0:

| model | median error | sd | AUC (count > 0 vs = 0) | zero-count instances with model > 0 |
|---|---|---|---|---|
| x1 | −0.7 | 2.1 | 0.94 | 6/28 |
| fixr | +1.0 | 2.7 | 0.89 | 16/28 |
| special | +1.7 | 3.0 | 0.86 | 16/22 |
| mc | −2.5 | 1.3 | 0.99 | 0/28 |
| **mid** | **−1.3** | **1.2** | **0.996** | **0/28** |

By size:
- For n ≤ 30: fixr has median +0.6, sd 1.0 (e.g. hesse_sub p = 19: fixr = 1.8 / 4.1 / 5.2 vs ln count =
  1.8 / 4.1 / 5.2 for K = 5 / 6 / 7); mid has −2.0, sd 0.9.
- For n > 30: mid has −0.4, sd 1.0, while fixr is +4.0.
- Every K = 4 instance has count 0. x1 and fixr are often positive there; mc and mid never are.

The calibration is small, at small p, with n ≤ 127. It is not evidence for p ≥ 41, where one check fails badly:
p = 41 tetra K = 5 is SAT, yet mc = −17.9 and mid = −5.5.

## 5. Growth with p (task 2), p = 41..211, every candidate group with ≤ 4000 orbits

`bigsweep.py` ran with x1 and fixr. The run was stopped after p = 211 (35 primes); p up to 400 was not reached within
the time budget. Full table: `bigtab.txt`.

- **K = 4:** the maximum over groups is negative from p = 53 on (both variants), e.g. −11.5 at p = 107 and −18.6
  at p = 163. Calibration says x1 and fixr are too optimistic at K = 4, so there is no prediction of invariant
  cap-4 sets for p ≥ 47.
- **K = 5:** the maximum over groups (x1) is +71 at p = 53 (order-3 group), +16 at p = 89, −9.2 at p = 97 and
  −24.7 at p = 101.
  - From p = 127 on, x1 is ≤ −34 for every group. fixr is ≤ −20 except for few-orbit Singer cases, where it is known
    to give false positives: −6.9 (p = 137), −5.8 (149), −2.1 (163, singer:399:0), −2.8 (191, singer:403:0).
  - At p = 193..211 the maximum fixr is −36 to −49.
- Fixed families at K = 5 (fixr):
  - tetra: +14 (p = 41), +1 (79), −14 (97), −54 (127), −126 (163), −198 (191);
  - octa: +1 (41), −24 (97), −91 (163);
  - icosa: −3 (41), −34 (131), −72 (191).
  - Each is a straight decline, as (P2) predicts: log E_G ≈ log E_1/|G| + O(p), with log E_1 ≈ −0.13·N at fixed K.
- **K = 6:** the maximum over groups is still positive at p = 163 (+40, singer:7:0). At p = 191..211 it is −1.9 to
  −23: no group with n ≤ 4000 is positive. Smaller groups, such as order 3 with n ≈ N/3, were not computed there.
- **K = 7:** tetra stays positive up to p = 211 (+87, peaking at +96 near p ≈ 170). The plain G = 1 threshold for
  K = 7 is 337.

## 6. Answer to the key question (task 3)

- **Proved (in the models):** (P1) and (P2).
  - For bounded |G|, and for semiregular groups such as Singer subgroups of order ≤ K(p+1)/2, the product-measure
    first moment for fixed K decays like exp(−Θ_K(n)), with n ≥ p/(2K) orbits.
  - For bounded |G|, the threshold K_G(p) equals K_1(p)·(1 + o(1)). Bounded symmetry does not change the growth law
    of the model.
- **Heuristic (few-orbit regime, not covered by (P1) for the fixr variant):**
  - A single orbit of size ≈ μ·p is a cap-K blocking set with probability about (1 − c_K)^n, with n ≈ p/μ line
    orbits, if its line intersections behave like Poisson(μ). This is consistent with the identities
    Σ_ℓ |ℓ ∩ O| = |O|(p+1) and Σ_ℓ |ℓ ∩ O|(|ℓ ∩ O| − 1) = |O|(|O| − 1).
  - The expected number of such orbits is then about n·e^{−c′_K·n}: n·e^{−0.13n} for K = 5, n·e^{−0.058n} for K = 7.
  - Summed over p and over the few divisors d of p²+p+1 of the right size, this converges. It predicts few-orbit
    cap-5 coincidences up to roughly p ~ 100–150 and cap-7 ones up to roughly p ~ 300–500, then none.
  - This is consistent with the exhaustive ≤ 3-orbit search of §7: cap-7 hits at p = 107, 137, 163 and 191, and
    none for p = 193..397.
  - It does not support "E_G(5,p) ≥ 1 for infinitely many p" for any family found here.
- **Not proved:**
  - A version of (P1) for the fixr model when |G| ≳ p. For hypergeometric loads with k_j/n bounded away from 0, the
    Poisson bound fails.
  - Any statement about real sets. All of this is about the heuristic count, not about PG(2,p).
  - A second-moment computation was not done.

## 7. Exhaustive few-orbit search, and the new cap-7 sets (solid)

`fewcheck.py` checks every union of at most 3 usable orbits (at most 2 when n_u > 160). It covers Singer subgroups
C_d and C_d⋊Frob, hesse, hesse_sub, klein, icosa and octa, with 8 ≤ n ≤ 300, for all primes 41 ≤ p ≤ 400 that have
such a group (57 primes).
- It reproduces the sweep's few-orbit witnesses: p = 43 klein cap 5 (101 points, known); p = 71, 97, 107, 137 cap 7;
  cap 6 at p = 67 and 79.
- **New:** p = 163 (singer:57:1, orbits 171+171+171, 513 points) and p = 191 (singer:91:1, orbits 273+273+91, 637
  points), both cap 7. Each was re-checked by the three programs, all OK:
  - p = 163 line histogram: {1: 4959, 2: 6840, 3: 5358, 4: 3591, 5: 2223, 6: 2394, 7: 1368}, 26733 lines;
  - p = 191 line histogram: {1: 5460, 2: 9555, 3: 6552, 4: 6279, 5: 3276, 6: 2275, 7: 3276}, 36673 lines;
  - sha256 in `witnesses/SHA256SUMS`.
- No few-orbit cap-5 set was found at any 47 ≤ p ≤ 397, and no cap-6 set for p ≥ 83. This is exhaustive only within
  ≤ 3 orbits of the listed groups.
- Not checked: the Illés–Pisinger tables (q ≤ 607) may already contain caps ≤ 7 at 163 and 191. Announce nothing.

## 8. Predictions for lead B / a future sweep (K = 5; heuristic)

Ranked by mid = (x1 + mc)/2, with fixr in brackets. Only instances that the sweep did not already refute (non-UNSAT)
are listed. Reference point: p = 41 tetra (SAT) has mid −5.5 [fixr +13.5].

1. p = 47, singer:1:1 (Frobenius only, 753 orbits): mid +6.1 [+78.5]. TIMEOUT in the sweep; too many orbits for a
   short kissat run.
2. p = 53, singer:7:0 (409 orbits): mid −8.9 [+33.6].
3. p = 47, tetra (201 orbits): mid −11.0 [+13.5]. Closest analogue of the p = 41 success.
4. p = 53, singer:1:1 (955): −13.1. p = 61, singer:13:0 (291): −16.8. p = 53, tetra (253): −17.8.
   p = 67, singer:21:0 (217): −19.7.

For p ≥ 101, no instance in the sweep dataset has mid > −33 at K = 5 (65 instances; best: p = 107, singer:127:0). Few-orbit lottery tickets, worth only a cheap exhaustive ≤ 4-orbit
check: p = 163 singer:399:0 (67 orbits, fixr −2.1) and p = 191 singer:403:0 (91 orbits, fixr −2.8). Both were
already searched up to 3 orbits without success. For cap 6, the model has positive values up to p ≈ 163 (singer:7:0,
tetra); for cap 7, tetra stays positive to p ≥ 211.

## 9. What is solid / false / known / heuristic

- **Solid:**
  - the two cap-7 witnesses (p = 163, 191);
  - the reproduction of fm2's thresholds;
  - propositions (P1) to (P3) as statements about the models;
  - the exact counts (e.g. exactly 2 singer:127:1-invariant cap-7 sets at p = 107; exactly 1 hesse-invariant one at
    p = 97; 0 icosa- and octa-invariant cap-5 sets at p = 41).
- **False:**
  - "the repo model predicts c ~ 1.05 ln p": its own thresholds give K/ln p ≈ 1.35–1.39 at K = 7–10 and rising, and
    the plain model tends to e;
  - "the product-measure first moment explains the sweep": it misses the K = 7 large-group successes by 10–30 nats.
- **Known:** the Block/Brauer lemma; Singer coset constructions (the repo has p = 37 cap 5 and p = 53, 61 cap 6); the
  ESS e·ln q bound.
- **Heuristic:**
  - everything in §5, §6 (few-orbit lottery) and §8;
  - the "mid" blend, which was fitted on 28 small-p counts.
- **Not done:**
  - the second moment;
  - DRAT certificates;
  - calibration at p ≥ 37;
  - the sweep to p = 400 (stopped at p = 211).

## Files

Scratch directory: `scratch:w22/C/`

- `orbstruct.py`: exact orbit structure, cached in `cache/`.
- `model.py`: the variants x1, xs, mc, fixr and special, and the G = 1 versions.
- `triv.py`, `triv2.py`: G = 1 thresholds.
- `evalds.py`, `evalds2.py`, `augment.py`, `analyze.py`: model values on the sweep dataset (`dataset.txt`,
  `raw_results.txt`) and their analysis. Outputs: `evalds_aug.out`, `evalds_rest.out`.
- `bfcount.py`, `sols.py`: exact counts and solutions. Calibration output: `calib2.out`.
- `bigsweep.py` → `big.out`; `bigtab.py` → `bigtab.txt`.
- `fewcheck.py` → `few_41_150.out`, `few_151_400.out`, `fewsummary.txt`, `found/`.

In the repo (uncommitted): this memo, and `witnesses/p163_K7_singer_57_1.txt`, `witnesses/p191_K7_singer_91_1.txt`,
`witnesses/SHA256SUMS`.
