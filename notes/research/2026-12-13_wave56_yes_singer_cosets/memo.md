# Wave 56: unions of Singer-subgroup cosets (YES direction): exact load law, the p = 571 set, lottery threshold

Date: 13 December 2026. Local runs, nice 19, at most 2 processes at a time (one short third single-thread CP-SAT
run for q = 27 was stopped and re-run later on a free core). Total wall time of all runs: about 35 min. Scripts are in
`scripts/`, raw output in `data/`.

**Family studied.** PG(2,p), p prime, in the cyclic model: points = Z_N, N = p²+p+1, lines = D + j, where D is the
Singer difference set (point i = x^i in GF(p³) = F_p[x]/(x³ − c x² − b x − a), D = {i : x²-coefficient of x^i is 0},
(a,b,c) the first primitive cubic in the lexicographic search of `compute/lsinv/groups.py`). For m | N let
H = mZ_N (order d = N/m). The family is S_T = T + mZ_N, T ⊂ Z_m, |T| = k ("k cosets"). Mixed tori are only touched
in §7.

**Answer in one line.** No bounded family was found, and none is expected from this family. Its loads are
k-fold sums of one fixed function L, so with a forced variance this is a lottery (§2–§4). The lottery threshold is
C*(p) ≈ e(ln p − 2 ln ln p) (heuristic). It predicts the observed family minimum within ±1 at 86 of 92 primes.
On the data, the Singer L does slightly *worse* than shuffled controls (§5). The p = 571 cap-8 set is one regular
orbit of a *twisted* Frobenius group C_721 ⋊ C_3 (§3). That group is not conjugate in PGL(3,p) to singer:721:1, which
is why the one-orbit census of wave 25b missed it. The twisted classes help only at finite p (§6).

---

## 1. Exact load formulas (solid; known in substance)

Let L(r) = #{δ ∈ D : δ ≡ r (mod m)}, the number of points of the line D in the coset r + H.

**Prop 1 (load formula).** For every line class j ∈ Z_m, the load is
  Λ_T(j) = |S_T ∩ (D + j)| = Σ_{τ∈T} L(τ − j) = (k d + Σ_{τ∈T} η_{τ−j}) / p.
Here η_γ = Σ_{x ∈ g^γ⟨g^m⟩} ψ(Tr x) is the Gaussian period of index m of F_{p³} (g primitive, ψ canonical).
*Proof.* F_p^* = ⟨g^N⟩ ⊂ ⟨g^m⟩. Count the x in the multiplicative coset with Tr x = 0 by orthogonality, then
divide by p − 1. This gives L(γ) = (d + η_γ)/p (as in W29). Summing over T gives the formula. □
The loads depend only on j mod m, so each value is taken by d lines.

**Prop 2 (forced second moment for every T).** Put A(h) = Σ_x L(x)L(x+h). Then A(h) = d + p·[h = 0]. Hence, for
*every* T with |T| = k,
  Σ_{j∈Z_m} (Λ_T(j) − μ)² = k p (1 − k/m),   μ = k(p+1)/m.
*Proof.* A(h) counts the pairs (δ, δ') ∈ D² with δ' − δ ≡ h (mod m). The diagonal gives (p+1)[h=0]. The nonzero
differences in Z_N are each realised once and lie in d − [h=0] classes ≡ h. Then
Σ_j Λ² = Σ_{τ,τ'∈T} A(τ'−τ) = k(p+d) + k(k−1)d. Use md = N = (p+1)² − p. □
Equivalently, |L̂(χ)| = √p for every nontrivial character χ of Z_m (W25 S1, there with q = p³). Checked numerically:
A(h ≠ 0) is constant (201 at p = 163, m = 133, `data/varcheck_163_133.txt`).

**Cor 2a (Weil is no better than trivial here).** max_j |Λ_T(j) − μ| ≤ √(k p (1 − k/m)) follows from Prop 2 alone
(L^∞ ≤ L²). The Weil bound |η_γ| < √q = p^{3/2} gives the same order √(kp). Both are vacuous for bounded C in the
only open regime m ≍ p, where μ = O(1). The window itself is elementary: μ ≤ C forces m ≥ k(p+1)/C. If
m = o(√p), every coset meets every line in λ ± O(√p) → ∞ points (λ = (p+1)/m), so the cap tends to ∞ along such m.

**Lemma Z (blocking).** Let Z = L^{-1}(0) ⊂ Z_m. Then S_T is blocking iff no translate T − j lies inside Z.
- If L > 0 everywhere, one coset is blocking (k = 1, W1-A16).
- Paley–Zygmund gives the only unconditional bound on zeros: |Z|/m ≤ 1/(1 + λ').
- No lower bound on |Z| follows from moments 1–2. Moment 3 is the cyclotomic-number / Jacobi-sum layer (Conjecture
  J of W28/W29).

## 2. The fixed-L lottery model (exact first moment; heuristic threshold)

**Prop 3 (exact).** Let T be a uniform random k-subset of Z_m. For each j, Λ_T(j) has the law of the sum of k values
drawn without replacement from the multiset {L(x) : x ∈ Z_m}. This law is the same for every j. So
p_bad(C) = P(Λ = 0 or Λ > C) depends only on the L-histogram (`scripts/lottery.py`, an exact DP).

**Heuristic H (Poisson clumping).** #{good T ∋ 0} ≈ binom(m−1, k−1) · exp(−m · p_bad).

**Threshold (heuristic).** Take L ≈ Poisson(λ) and Λ ≈ Poisson(μ). The second moment is forced to the Poisson value
by Prop 2. The log of the expected number of good translation classes is then
  k·[ ln(e p/μ) − (p/μ) p_bad(μ, C) ].
A symmetry group of order g acting on T and on the line classes divides both terms by g. So *neither k nor the
symmetry changes the sign*: they only move finite-p luck. Minimising over μ gives two conditions:
- e^{−μ} ≲ μ ln p / p, so μ ≥ ln p − 2 ln ln p + O(1);
- P(Poi(μ) > C) at the same level, which gives C = xμ with x ln x − x + 1 = 1, i.e. x = e. Larger μ is worse:
  d(C/μ₀)/dy = e − 1 > 0 at the boundary.

Result: **C*(p) = e(ln p − 2 ln ln p) + O(ln ln p)**. This is the generic e·ln q barrier (W1-B05), reached inside
the Singer family. Numerical values (`scripts/asym.py`):

| p | 10² | 316 | 575 | 10³ | 1229 | 10⁴ | 10⁶ | 10¹² |
|---|---|---|---|---|---|---|---|---|
| model C* | 5 | 7 | 8 | 9 | 10 | 14 | 24 | 57 |
| e(ln p − 2 ln ln p) | 4.2 | 6.1 | 7.2 | 8.3 | 8.7 | 13.0 | 23.3 | 57.1 |

## 3. The p = 571 set explained (solid)

`scripts/explain571.py` maps the witness `results/lsinv/run_49002426202/p571_K8_singer_721_0.txt` into Z_N. The lsinv
Singer matrix is the companion matrix of (a,b,c) = (2,0,5).
- **Exactly S = T + 453 Z_N with T = {0, 86, 271} ⊂ Z_453** (m = 453 = 3·151, d = 721, k = 3, μ = 3.79).
- The class load histogram ×721 is exactly the published line histogram:
  {1: 45423, 2: 49749, 3: 67053, 4: 45423, 5: 47586, 6: 36771, 7: 25956, 8: 8652}.
- L-histogram: {0: 135, 1: 152, 2: 93, 3: 61, 4: 9, 5: 3}.
- Exhaustive over all 3-sets T ∋ 0 of Z_453 (`ksearch`): the cap-8 T form exactly **one** translation class (3 sets
  containing 0). Cap ≤ 10 adds 2 more classes.
- **The structure.** p·T ≡ T + 182p (mod 453), i.e. T is an orbit of the affine map A_s(x) = px + s with s ≡ 1
  (mod 3) (frob.c: s = 1, orbit of 7).

**Prop F (twisted Frobenius classes; solid, elementary).** The normaliser Z_N ⋊ ⟨φ⟩ contains the maps
A_s(x) = px + s. Each has order 3, since p³ ≡ 1 and 1 + p + p² ≡ 0 mod N.
- Conjugating by a translation u changes s by u(1 − p). Conjugating by φ multiplies s by p.
- gcd(p − 1, N) = gcd(p − 1, 3) (from N = (p−1)(p+2) + 3), and 9 ∤ N.
- So, for p ≡ 1 (mod 3) only, there are three normaliser classes s ≡ 0, 1, 2 (mod 3). On Z_m the same holds iff
  3 | m.
- A_0 = φ (up to conjugacy) fixes 3 points. A_1 and A_2 are fixed-point-free: (p − 1)x ≡ −s has no solution.
- Hence ⟨H, A_s⟩ ≅ C_d ⋊ C_3 for s ≢ 0 has only regular point orbits of size 3d. Every element of order 3 in
  singer:d:1 = H⋊⟨φ⟩ outside H has the form A_{s}, s ∈ mZ_N ⊂ 3Z_N, so it fixes points.
- So the twisted group is **not conjugate in PGL(3,p)** to singer:d:1. The lsinv spec singer:d:1 and the W25b census
  (s = 0 only) cannot produce the 571 set as one orbit; lsinv reached it as 3 orbits of singer:721:0.

**Odds.** Use the twisted shape: 151 orbits of A_1, about 151 independent line classes, and p_bad(8) = 0.0385 from
the histogram. Heuristic H gives E[#good orbits] ≈ 151·e^{−5.8} ≈ 0.45 per class s, about 1.35 over the three
classes. Observed: 3 orbits, one translation class. Without the symmetry (H on all 3-sets) the prediction is
E0 = 0.003 (`lottery.py`). The symmetric shape is about 100–400× likelier. **The 571 set is an ordinary lottery win
at odds ≈ 1:2–1:7 inside the twisted class.** No special arithmetic of 571 is needed: 571 ≡ 1 (mod 3) and
3·721 = 2163 ≈ 3.8p is in the μ-window.

## 4. Census of the general k-coset family (solid as an exhaustive family census; no certificates needed)

`scripts/census.py` with `ksearch.c`.
- Range: every prime 5 ≤ p ≤ 2003, every m | N, and k = 1, 2, 3, 4 with μ ∈ [1.5, 8.5] (k = 3 needs m ≤ 6000;
  k = 4 needs m ≤ 1300).
- Search: exhaustive over T ∋ 0. Cap search up to 12.
- Validation: `ksearch.c` was checked against an independent brute-force incidence checker (`brute_check.py`) on 10
  cases, including the nontrivial counts at (7,19,4) and (11,7,2).
- Data: `data/census_{a,b}.jsonl`, summary `data/census_summary.txt`.

| p band | #primes | family min cap ≤ 5 / 6 / 7 / 8 / 9 / 10 |
|---|---|---|
| 0–249 | 25 | 2 / 5 / 8 / 16 / 18 / 20 |
| 250–499 | 23 | 0 / 0 / 0 / 3 / 8 / 14 |
| 500–749 | 11 | 0 / 0 / 0 / 1 / 2 / 7 |
| 750–999 | 19 | 0 / 0 / 0 / 0 / 0 / 3 |
| 1000–1249 | 14 | 0 / 0 / 0 / 0 / 0 / 3 |
| 1250–1499 | 18 | 0 / 0 / 0 / 0 / 0 / 2 |
| 1500–1999 | 28 | 0 / 0 / 0 / 0 / 0 / 1 |

- Largest p ≤ 2003 with family min cap ≤ 8 / 9 / 10: **571 / 631 / 1823**.
- The k = 3 general census (new as a census; W25b had k ≤ 2 for f = 0) adds cap-8 sets only where they are known:
  - 461: a 3-coset form of the singer:571:1 set;
  - 571: the lsinv set;
  - 149, 163, 181, 229, 359: k = 3.
- k = 4 gives the family minimum at 47, 191, 877, 1109, 1231 and never gives a record.
- **No new record**: every cap ≤ 9 found matches a repo record or is above it.
- The lottery predictor (least C with predicted E0 ≥ 1/2 over the instances at p) equals the observed family minimum
  at 43 primes. It is within ±1 at 86 of 92 primes, and off by 2 or 3 at 6.
- Calibration of H over all (p,m,k ≥ 2,C) cells:
  - for positive predicted log E, H over-predicts by a factor 2–3;
  - in the far tail it under-predicts (2 hits where 0.15 were predicted, 5 where 1.1 were predicted). The hits are
    heavy-tailed or clumped.

## 5. Structure test: Singer L versus shuffled L (data; the decisive check for this lens)

`scripts/shuffle.py`, `shuffle_ana.py`, output in `data/shuffle_summary.txt`.
- Instances: 142, all with k ∈ {2,3}, 100 ≤ p ≤ 1300 and μ ∈ [2.5, 6.5].
- For each instance, the number of good T ∋ 0 was counted exactly for the Singer L and for 20 random permutations
  of L. The permutations keep the value histogram and destroy the Gaussian-period correlations.

| C | informative instances | Singer total | shuffle mean total | Singer > all 20 | Singer < median | mean mid-rank (null 0.5) |
|---|---|---|---|---|---|---|
| 8 | 19 | 82 | 258 | 3 | 8 | 0.41 |
| 9 | 37 | 1034 | 1638 | 4 | 15 | 0.38 |
| 10 | 57 | 4562 | 5929 | 5 | 32 | 0.34 |
| 12 | 84 | 41012 | 48221 | 8 | 58 | 0.28 |
| 20 (≈ blocking only) | 84 | 502597 | 514428 | 9 | 53 | 0.35 |

**The Singer structure does not help; it hurts slightly.** This agrees with W25b ("somewhat below the model").

**Explanation (solid mechanism, checked numerically).** By Prop 2 every Singer T has *exactly* the Poisson variance.
A shuffled L has a fluctuating autocorrelation: A(h ≠ 0) ranges over [170, 239] at p = 163, m = 133, where Singer
has 201 for every h. The good T of a shuffle concentrate where Σ_{x≠y∈T} A(x−y) is low, about 0.5–0.6 sd below its
mean (`data/varcheck_163_133.txt`). The flat autocorrelation of a difference set removes this "variance lottery".
Anything better than random must come from moments ≥ 3, i.e. Jacobi-sum phases (Conjecture J layer). On the data,
those phases are not aligned in the helpful direction.

## 6. Twisted-Frobenius census (data; extends W25b by the two missing classes and to p ≤ 5000)

`scripts/frob.c`, `frob_census.py`, `frob_ana.py`, output in `data/frob.jsonl` and `data/frob_summary.txt`.
- Unions of j ≤ 2 orbits of A_s, s ∈ {0,1,2} when p ≡ 1 (mod 3) and 3 | m.
- All primes ≤ 5000, all m | N with m ≤ 20000, mean load in [1.5, 8.5], cap ≤ 12.
- Consistency: s = 0 reproduces W25b's one-orbit numbers exactly (largest p with cap ≤ 8 / 9 / 10: 461 / 631 / 1823
  at j = 1; the j = 2 pairs agree).

| largest p with cap ≤ K (j ≤ 2) | K = 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|
| s = 0 (singer:d:1 shape) | 137 | 461 | 631 | 1823 | 2347 |
| s = 1, 2 (twisted) | 79 | **571** | 631 | 997 | 3037 |

- Twisted strictly better than both s = 0 and the general census at 67 (6), 283 (8), 571 (8) and 997 (10). In the
  cap-11 band it is also better at 1069, 1453, 1459, 1999, 2293, 2311, 3019 and 3037.
- No twisted set below the repo records.
- Family minimum over all classes by band:

| p band | primes with a candidate m | primes with any blocking member (cap ≤ 12) | min-cap distribution |
|---|---|---|---|
| < 1000 | 59 | 51 | 4–12 |
| 1000–1999 | 51 | 42 | 10: 6, 11: 26, 12: 10 |
| 2000–2999 | 46 | 26 | 11: 8, 12: 18 |
| 3000–3999 | 39 | 14 | 11: 2, 12: 12 |
| 4000–5000 | 39 | 3 | 12: 3 |

The family minimum rises (10 → 11 → 12). The number of primes with any cap ≤ 12 member collapses past 3000. This is
the predicted behaviour: at fixed k and C, p_bad·m grows linearly while the choices grow like log m.

## 7. q = 9 and q = 27 (char 3 controls; `scripts/primepower.py`, `data/primepower.txt`)

**q = 9.** N = 91 = 7·13, exhaustive over all T.
- m = 7: one coset (13 points) is the Baer subplane. Its L = [4,1,1,1,1,1,1], so it is cap 4.
- m = 13: 26 blocking cap-4 unions.
- So the family attains c(PG(2,9)) = 4. This is a square-order/Baer effect (W34 already noted that the q = 81 Baer
  orbit has φ = 1).

**q = 27.** N = 757 is prime, so the coset family is trivial. Instead we used the Frobenius-type multipliers (3 has
order 9 on Z_757 and 3D = D).
- Multiplier-3-invariant sets, CP-SAT with 60 s and one thread:
  - cap 4: INFEASIBLE (solver verdict, no certificate);
  - cap 5: found (73 points).
- Multiplier 27 (order 3): cap 6 found (82 points); cap 4 and 5 UNKNOWN.
- The known cap-4 sets of PG(2,27) (char-3 two-graph family) are therefore not Singer-multiplier-symmetric (at
  multiplier 3, uncertified). The Singer-coset lens does not see the char-3 phenomenon. This is consistent with W46
  Theorem A/B (the bounded families need additive structure).

## 8. Conclusions and labels

| Statement | Label |
|---|---|
| Prop 1 load formula via Gaussian periods | solid (known in substance, W29) |
| Prop 2: Σ(Λ−μ)² = kp(1 − k/m) for every T; Weil bound = trivial L² bound | solid (elementary; |L̂| = √p is W25 S1) |
| Lemma Z, Prop 3 (exact per-line law depends only on the L-histogram) | solid, elementary |
| Prop F: three normaliser classes of order-3 "Frobenius" maps when p ≡ 1 mod 3; the twisted ones are fixed-point-free and not conjugate to singer:d:1 | solid (elementary); not found in the repo / literature read as a source of blocking sets |
| p = 571 cap-8 set = one regular orbit of the twisted group C_721 ⋊ C_3; unique translation class among 3-coset unions at m = 453 | solid (exhaustive, two independent computations of the histogram) |
| Threshold C*(p) = e(ln p − 2 ln ln p) + O(ln ln p) for the family | heuristic (Poisson clumping; needs Conjecture-J-type independence) |
| Census tables §4, §6 | solid as exhaustive family censuses (no records improved) |
| Singer L slightly worse than shuffled L; mechanism = forced variance | data + solid mechanism |
| Bounded-cap infinite subfamily of Singer coset unions | **not found; heuristically excluded** |

**Why the family should grow like log p (heuristic reason, made precise).** The loads are a k-fold convolution of one
fixed L, whose first two moments are forced to the Poisson values for every T (Prop 2). So a bounded C would need
moments ≥ 3 of the Gaussian periods of index m ≍ p in F_{p³} to correlate *in favour of* zero avoidance and against
the upper tail. With Poisson-like higher moments, the expected number of good T is
exp(k[ln(ep/μ) − (p/μ)p_bad]), negative in the exponent once C < e(ln p − 2 ln ln p). Symmetry (Frobenius, twisted or
not) and the number k of cosets only rescale the exponent. The data (§5) show the higher-order phases are not
favourable. A proof of growth for the family is exactly the open Conjecture J (W28/W29). No new route was found
around it.

**Candidate family to test at larger p.** The only candidate is the twisted-Frobenius one-orbit family
(p ≡ 1 mod 3, 3 | m, |S| = 3d ≈ 3.5–4p). It is a finite-p booster (571, 283, 67), not a bounded family. The census
to 5000 shows its minimum at 11–12.

ROUTE TO PROOF: no. The Singer-coset family reproduces the generic e·ln q lottery. Its only non-generic input
(flat autocorrelation) provably removes luck instead of adding it, and its higher-order input is the open Jacobi-phase
layer, which the data show is random-like or slightly adverse.

## Scripts (all in `scripts/`, run from that directory or with relative paths)
- `ksearch.c`: exhaustive k-subset search with shuffle controls. Build with `gcc -O2 -o ksearch ksearch.c`; usage
  `./ksearch p m k Ccap [nshuffles]`.
- `brute_check.py`: independent incidence-level checker for small cases.
- `explain571.py`: maps the witness into Z_N.
- `lottery.py`: exact p_bad and prediction H.
- `asym.py`: idealised threshold.
- `census.py`, `analyze.py`: general census.
- `shuffle.py`, `shuffle_ana.py`, `varcheck.py`: structure test.
- `frob.c`, `frob_census.py`, `frob_ana.py`: twisted-Frobenius census.
- `primepower.py`: q = 9, 27.

## TRIED_LOG entry draft

### W56-yes-singer-cosets — Unions of k cosets of Singer subgroups: exact load law, p = 571 explained, lottery threshold, twisted Frobenius
- **Wave / dir:** wave 56, 2026-12-13_wave56_yes_singer_cosets (memo.md, scripts/, data/)
- **Direction:** YES (construction family), with a family-only heuristic for NO
- **Method & exact parameters:**
  - Cyclic model Z_N, S = T + mZ_N; loads Λ_T = L ∗ 1_T with L = D mod m.
  - Prop 1: Gaussian-period form. Prop 2: Σ(Λ−μ)² = kp(1−k/m) for every T, from A(h) = d + p[h=0]. Lemma Z.
    Prop 3: exact per-line law from the L-histogram. Lottery H: #good ≈ binom(m−1,k−1)e^{−m p_bad}.
  - Prop F: maps A_s(x) = px+s, three classes when p ≡ 1 mod 3 and 3 | m; s ≢ 0 is fixed-point-free and not
    conjugate to singer:d:1.
  - Exhaustive census of all k ≤ 4 coset unions (k = 3 for m ≤ 6000, k = 4 for m ≤ 1300) at every prime ≤ 2003
    with μ ∈ [1.5, 8.5], cap ≤ 12.
  - Twisted and untwisted Frobenius orbit unions, j ≤ 2, at all p ≤ 5000.
  - Singer L versus 20 shuffles of L on 142 instances.
  - q = 9 exhaustive; q = 27 multiplier-invariant CP-SAT.
- **Outcome:**
  - Solid: the p = 571 cap-8 set is T = {0,86,271} mod 453, one regular orbit of a twisted C_721 ⋊ C_3 (s ≡ 1
    mod 3). It is the unique translation class of cap-8 3-coset unions at m = 453 and was missed by W25b (s = 0 only).
  - Census: the largest p ≤ 2003 with family min cap ≤ 8 / 9 / 10 is 571 / 631 / 1823; no record improved.
  - Twisted family to 5000: cap ≤ 8 up to 571, cap 11 up to 3037, minimum 12 on 4000–5000, and blocking members
    become rare.
  - Lottery predictor within ±1 of the family minimum at 86 of 92 primes.
  - Heuristic threshold C*(p) = e(ln p − 2 ln ln p) + O(ln ln p) (= the generic e·ln q barrier).
  - Singer L does worse than shuffles: mid-rank 0.28–0.41, null 0.5. Mechanism: the forced flat autocorrelation
    removes the variance lottery.
  - q = 27: no multiplier-3-invariant cap-4 set (uncertified CP-SAT); q = 9 reaches 4 via Baer.
- **Why it stopped:** finished. Bounded cap within the family would need favourable Jacobi-phase correlations
  (Conjecture J layer), and the data show adverse or random ones. ROUTE TO PROOF: no.
- **Untried variants:**
  - Twisted-orbit unions with j = 3 (9 cosets) and mixed s classes.
  - Mixed index (cosets of two different subgroups).
  - An exact or rigorous version of the clumping heuristic (Janson/Stein–Chen for fixed L).
  - Mixed tori μ_d in the same fixed-L lottery framework (orbit sizes non-uniform).
  - Scan the twisted one-orbit shape at p > 5000 only where 3d ∈ [3.4p, 4.2p].
