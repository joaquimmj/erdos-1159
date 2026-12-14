# Wave 49: a prime-only, null-normalised T1 statistic (N3 of the dual load off the pencils) on the p = 59..193 witnesses

Status: research memo, reviewed (review.md); NO-GO as a route (edits R1–R6 applied): NULL LEVEL on 11 of 19 witnesses (8 untested), |Δ| ≤ 0.013; the only O(1) signal is the generic even-function +1 (a repeat of W44); only a T1 of strength δ ≳ 0.3 is excluded, smaller δ is untested.

Section 1 (pre-registration) was written and fixed before any value of the statistic was computed on a witness or null set; the only computations before it were the group identification of the witnesses (§2.1), the engine self-test and timings on Gaussian noise.

Lens: the untried variant of `2026-12-13_wave46_exact_u4_u5` ("a prime-only T1 statistic with a normalised null, e.g. excess of N3/N4 on non-pencil cubes against a matched (1..C) sampler, computable at p = 59..193"). Theorems A/B of wave 46 show that a fixed-order Gowers statistic cannot separate in characteristic ≤ C (the known bounded-cap YES families are uniform at every fixed order). The question here is narrower and empirical: do the prime witnesses show any fixed-order non-uniformity at all, once the trivial sources (pencil-collapsed cubes, the symmetry group that produced the witness) are matched by the null?

## 1. Pre-registration (fixed before computing)

### 1.1 Statistic
- Chart: the stored coordinates, affine chart z = 1. Dual group G = F_p², (m, b) ↔ line y = m x + b (non-vertical lines). h(m, b) = |S ∩ line|, f = h − E h, v = E f².
- Raw cube sums over G⁴: T_full = Σ_{x,h1,h2,h3} Π_{ε∈{0,1}³} f(x + ε·h). T_pen = contribution of the pencil-collapsed cubes (all nonzero h_i in one 1-dimensional subgroup L of G, i.e. all 8 lines of the cube through one affine point or in one parallel class; the all-zero cube counted once). T_rest = T_full − T_pen.
- Normalisation (as in W44/W46): N3_X = |G|·(T_X/|G|⁴)/v⁴; ρ3 = (N3/|G|)^{1/8}. For an i.i.d. function N3 = O(1); a fixed-order T1 (‖f‖_{U³} ≥ δ‖f‖₂) means N3 ≥ δ⁸|G|, i.e. N3 growing linearly in |G| = p².
- **Primary statistic: N3_rest.** N3_full and N3_pen are reported, not used for the decision. N4 is not computed (budget: exact N4 costs |G| times more; a sampled N4 at the 1/|G| scale would be dominated by sampling error). This is a stated limitation, not a result.

### 1.2 Nulls
- **Primary (group-matched) null.** Every stored witness at p ≥ 59 is group-invariant (§2.1). (As run, the null has the same group, a subgroup (p = 71, 97) or a mixture of K_r classes (p = 151, 193); see §2.3.) The null for a witness with group spec H is a sample of distinct H-invariant (1..C)-blocking sets with the same C in the same coordinates, produced by the orbit-level weighted tabu local search `lsinv ls` of `compute/lsinv` (the same orbit model as the kissat sweep and the wave-24 census) with random seeds. For the K_r witnesses (kr:3) the null also contains solutions for other K_r classes r (randomised group). Null sets are restricted to sizes within ±25% of the witness size when enough are available; the size of every set is recorded.
- **Secondary (unstructured) null.** Random greedy (0..C)-sets of the witness size, no group, not blocking (as in W46). Used only to measure how much the group itself moves N3; a witness above this null is **not** counted as structure.

### 1.3 Decision rule
For each witness, z = (N3_rest(witness) − mean_null)/sd_null with the group-matched null, plus the rank of the witness inside the null sample.
- **STRUCTURE** (a fixed-order prime-only signal worth pursuing): (S1) z ≥ +4 and the witness above every null set, at ≥ 3 witnesses with p ≥ 59, at least one with p ≥ 137; **and** (S2) the excess Δ = N3_rest(w) − mean_null satisfies Δ ≥ 1 and Δ/|G| does not decrease with p (Spearman correlation of Δ/|G| with p ≥ 0 over the witnesses with S1).
- **NULL LEVEL** (stop the lens): |z| < 3 at all but at most 2 of the witnesses with p ≥ 59 (about 15 tests, so 1–2 exceedances of 3 are expected from heavy tails and small null samples). (Review note: read literally, untested witnesses do not satisfy |z| < 3; the verdict below is therefore stated for the testable witnesses only. The pre-registration time is the author's statement and cannot be verified from the files.)
- **INTERMEDIATE**: anything else. If S1 holds but S2 fails, the excess is O(1) or 1/|G|-scale (finite-size or symmetry-level), which is not T1.
- Expectation written down in advance: witnesses ≫ unstructured null (the group makes h constant on dual orbits), witnesses ≈ group-matched null.

### 1.4 Controls (q = 9, 27, characteristic 3)
The same statistic over G = F_q² ≅ F_3^{2r} (F_3-cubes; pencils = F_q-lines through 0) for the two-graph (1..4)-set {(x, ±x³)} ∪ {V∞}, the Baer subplane and the Hermitian unital at q = 9, against the unstructured greedy null. Positive control: Baer and unital must come out high (they are non-uniform, W46). These are calibration only.

## 2. Data

### 2.1 Groups of the witnesses (`scripts/identify_groups.py`; solid)
Every stored witness at p ≥ 59 is invariant under a group of `compute/lsinv/groups.py`, in the stored coordinates:
p = 59, 89, 101 icosa (A5, contains tetra); 71, 113 Klein (order 168); 73, 103 hesse_sub (36); 97, 139 hesse (216, contains torus:3); 83 singer:19:1; 107 singer:127:1; 109 singer:21:1; 137 singer:73:1; 151, 157, 167, 179, 181, 193 kr:3 = ⟨diag(g, g³, 1)⟩.
So there is no "generic" prime witness at p ≥ 59 in the repo: any statistic computed on them must be compared with sets of the same symmetry, or it measures the group.

### 2.2 Engine checks (solid)
- `scripts/selftest.py`: FFT cube sum = brute-force definition at p = 3; pencil-collapsed sum = brute-force enumeration of collapsed cubes at p = 3, 5 (agreement to 1e-12 relative).
- `scripts/run_char3.py`: the F_3^{2r} engine at r = 1 agrees with the prime engine (q = 3, random integer f); at q = 27 the two-graph gives N3 = 4.0803, the value of W44/W46 (independent code).

### 2.3 Main table (`out/main.jsonl`, `out/summary.md`, `scripts/run_main.py`, `scripts/run_extra.py`, `scripts/summarise.py`)
Group-matched null (same group, a subgroup at p = 71, 97, or a mixture of K_r classes at p = 151, 193) = distinct invariant (1..C)-blocking sets of the same orbit instance from `lsinv ls` (random seeds), same C, size within ±25% of the witness where possible. Null sets that are images of the witness under the normaliser (identical N3 to 1e-9) are dropped. Where the full group's instance had no other solution, a subgroup was used (marked); where no subgroup run was made, "not testable". Greedy = unstructured affine (0..C)-set, same size, not blocking ("" = greedy fill failed or not run).

| p | witness group (null group) | s | N3 | N3_pen | N3_rest | null N3_rest mean ± sd (n) | z | rank | Δ | greedy N3_rest | ρ3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 59 | icosa | 195 | 4.0131 | 0.0585 | 3.9546 | 3.9526 ± 0.0093 (6) | +0.22 | 4/6 | +0.0020 | 2.940, 2.942 | 0.429 |
| 71 | klein (klein21 = ⟨T3, D7⟩, order 21) | 189 | 3.0050 | 0.0533 | 2.9517 | 2.9562 ± 0.0038 (6) | −1.17 | 0/6 | −0.0045 | 2.956 | 0.395 |
| 73 | hesse_sub | 252 | 3.0100 | 0.0459 | 2.9641 | 2.9652 ± 0.0035 (6) | −0.32 | 4/6 | −0.0011 | 2.957 | 0.393 |
| 83 | singer:19:1 | 304 | 3.0012 | 0.0385 | 2.9627 | 2.9619 ± 0.0010 (6) | +0.87 | 5/6 | +0.0008 | | 0.380 |
| 89 | icosa | 285 | 4.0118 | 0.0376 | 3.9742 | 3.9698 ± 0.0028 (18) | +1.54 | 16/18 | +0.0044 | 2.967 | 0.387 |
| 97 | hesse (hesse_sub, order 36: mismatched) | 237 | 3.0278 | 0.0412 | 2.9866 | 2.9736 ± 0.0020 (6) | +6.54 | 6/6 | +0.0130 | 2.968 | 0.366 |
| 101 | icosa | 327 | 4.0139 | 0.0329 | 3.9810 | 3.9750 ± 0.0032 (6) | +1.83 | 6/6 | +0.0059 | 2.969 | 0.375 |
| 103 | hesse_sub | 315 | 3.0103 | 0.0322 | 2.9781 | 2.9730 ± 0.0021 (6) | +2.41 | 6/6 | +0.0050 | 2.971 | 0.360 |
| 107 | singer:127:1 | 381 | 3.0003 | 0.0297 | 2.9706 | not testable | – | – | – | | 0.357 |
| 109 | singer:21:1 | 399 | 3.0021 | 0.0289 | 2.9732 | 2.9720 ± 0.0004 (6) | +3.08 | 6/6 | +0.0012 | | 0.355 |
| 113 | klein | 381 | 3.0018 | 0.0288 | 2.9730 | not testable | – | – | – | | 0.352 |
| 137 | singer:73:1 | 438 | 3.0012 | 0.0232 | 2.9780 | not testable | – | – | – | | 0.335 |
| 139 | hesse | 453 | 3.0087 | 0.0234 | 2.9853 | not testable | – | – | – | | 0.334 |
| 151 | kr:3 (kr:3 ×5, kr:17, kr:57, kr:64) | 602 | 3.0012 | 0.0209 | 2.9803 | 2.9816 ± 0.0031 (8) | −0.41 | 3/8 | −0.0013 | | 0.327 |
| 193 | kr:3 (kr:3 ×3, kr:95) | 770 | 3.0019 | 0.0162 | 2.9856 | 2.9852 ± 0.0017 (4) | +0.29 | 2/4 | +0.0005 | | 0.308 |

### 2.4 p = 193
Included in the table (one run, 4 null sets, about 10 CPU-min): z = +0.29, Δ = +0.0005, ρ3 = 0.308. A first attempt died without output in a shared scratch directory and was rerun in a private one.

### 2.5 Characteristic-3 calibration (`out/char3.jsonl`, `scripts/run_char3.py`)
| q | set | s | loads | N3 | N3_pen | N3_rest | greedy N3_rest (n) |
|---|---|---|---|---|---|---|---|
| 9 | {(x, ±x³)} ∪ {V∞} | 18 | 0..5 (not blocking: r even) | 4.362 | 0.937 | 3.426 | 2.24–2.55 (5) |
| 9 | Baer PG(2,3) | 13 | 1..4 | **51.89** | 7.34 | **44.56** | 2.29–2.57 (5) |
| 9 | Hermitian unital | 28 | 1..4 | **9.09** | 0.59 | **8.51** | greedy failed |
| 27 | two-graph (1..4)-set | 54 | 1..4 | 4.080 | 0.159 | 3.921 | 2.881 (1; 4 greedy fills failed) |

Positive controls behave as expected: Baer and unital are far above the null at q = 9 (they are the non-uniform families of W46, with cap √q + 1). The q = 27 two-graph is one unit above the greedy null, by the same mechanism as the icosahedral primes (§3.2: it is invariant under (x, y) ↦ (x, −y)).

## 3. Analysis

### 3.1 Decision under the pre-registration
- Usable group-matched tests: 11 (p = 59, 71, 73, 83, 89, 97, 101, 103, 109, 151, 193). |z| ≥ 3 at two: p = 97 (+6.5) and p = 109 (+3.1).
  - p = 97 is a **mismatched** null: the witness is invariant under the full Hesse group (216), the null only under hesse_sub (36), because the full-group instance has no other solution. The excess is an **unexplained** 0.013 in N3. It is not size (the witness, s = 237, is about 18% smaller than the null sets, s = 288–294, and N3_rest rises with s), and not the reflection/period count (Σc_t⁴ = 0.004, Στ_t⁴ = 0.0016 at p = 97). Attributing it to the larger group is only a hypothesis; the other full-Hesse witness, p = 139 (N3 = 3.0087), shows no comparable excess but is untested against a null.
  - p = 109: Δ = +0.0012, i.e. Δ·|G| ≈ 14 in units of v⁴/|G|³ of raw cube count: a 1/|G|-scale effect, and plausibly a **size artefact**: the witness has s = 399 and all six null sets s = 378 (5.6% smaller); the greedy size slope measured in review (p = 59: +0.004 in N3_rest per +30% in s) predicts about +0.001, i.e. the size of Δ.
- No witness meets S1 at p ≥ 137 (testable there: p = 151, z = −0.4; p = 193, z = +0.29). S2 fails everywhere: max |Δ| = 0.013 ≪ 1.
- **Verdict (pre-registered rule): NULL LEVEL on the 11 testable witnesses (2 exceedances); 8 of the 19 witnesses with p ≥ 59 are untested (107, 113, 137, 139 untestable with the runs made; 157..181 not run). The lens stops.** No fixed-order (U³) non-uniformity of the dual load beyond what the symmetry group gives is visible on the tested prime witnesses p = 59..193.
- ρ3 = (N3/|G|)^{1/8} falls from 0.43 (p = 59) to 0.33 (p = 139–151) and 0.308 (p = 193). This is implied by N3 ≈ 3 ((3/p²)^{1/8}) by definition, so it is not independent evidence.
- **Power.** The statistic can only detect a T1 with δ ≳ ρ3 of the null, i.e. δ ≳ (3/|G|)^{1/8} ≈ 0.43 at p = 59 and 0.31 at p = 193; S2 (Δ ≥ 1) likewise requires δ ≳ p^{−1/4} ≈ 0.27 at p = 193. A prime-only U³ T1 with δ ≲ 0.25 is UNTESTED, not refuted.

### 3.2 Where the O(1) structure comes from (solid + heuristic)
- **Baseline ≈ 3 (heuristic, the standard degenerate-cube count).** For f with weakly dependent mean-zero values, the cubes with exactly one h_i = 0 pair up the 8 vertices into 4 squares; there are 3·|G|³ of them, each contributing about v⁴, so ‖f‖_{U³}⁸ ≈ 3v⁴/|G| and N3 ≈ 3. All greedy and all non-reflection-symmetric sets have N3 ∈ [3.000, 3.028] (primes) and N3_rest ≈ 3 − N3_pen.
- **+1 from a point reflection (DATA + HEURISTIC; a repeat of W44).** The tetrahedral group (inside icosa) contains diag(1, −1, 1), an involutory homology with centre V∞ = (0:1:0) and axis y = 0. On the dual chart it induces (m, b) ↦ (−m, −b), so h(−z) = h(z). Checked directly (`scripts/check_reflection.py`): h(−z) = h(z) holds for exactly the three icosahedral witnesses p = 59, 89, 101 and for none of the other 16. (An earlier draft called N3 ≥ 1 a "solid lower bound" for the +1. That is vacuous: N3 ≥ 1 holds for **every** f, from the h1 = 0, ξ = 0 term, equivalently τ₀ = 1 in W44 Cor 2.1, which gives N3 ≥ ν_c and N3 ≥ 1 + ν_t as separate bounds, not as a sum. No proved statement separates 4 from 3.) The mechanism is heuristic: for even f, the |G|³ cubes with 2x + h1 + h2 + h3 = 0 pair vertex ε with vertex 1 − ε, so their product is a product of squares; this adds a fourth fully paired family to the three families h_i = 0. A review check supports it and shows that the +1 is generic for any even function, not a property of blocking sets: a random Poisson(3) f on F_59² gives N3 = 3.000, 2.998, 2.999, and the same f symmetrised to be even gives 4.007, 3.993, 4.002. This is W44's predictor N3 ≈ 3 + Σc_t⁴ + 3Στ_t⁴ together with W44's V∞-homology observation. Empirically N3 ≈ 3 + 1 (4.011–4.014 at p = 59, 89, 101; 4.080 for the q = 27 two-graph, symmetric under (x, y) ↦ (x, −y)). This is W44's "one involutory homology with centre V∞" observation, now matched exactly by the group null: the icosahedral nulls carry the same +1 (3.95–3.98 vs greedy 2.94–2.97).
- So, at every testable prime, N3 = 3 + #(point-reflection symmetries of h in the chart) + O(10⁻²) (DATA + HEURISTIC; W44's predictor). The +1 is chart-dependent: it is a property of the group's position relative to V∞, not of the set.
- **Residual drift (data, unexplained, 1/|G| scale).** The witness lies in the upper half of its null at 8 of 11 tests (ranks 4/6, 0/6, 4/6, 5/6, 16/18, 6/6*, 6/6, 6/6, 6/6, 3/8, 2/4; * mismatched). Δ ∈ [−0.005, +0.006] apart from p = 97. Quantified: the Stouffer sum of the 10 matched z (p = 97 excluded) is 8.34/√10 ≈ +2.6, which is inflated, because each z uses an sd from n = 4–18 (t tails with 3–17 degrees of freedom). Possible causes, none tested: the witnesses come from kissat (complete search) and the nulls from tabu local search, so they can sample the solution set differently (e.g. minimality, orbit-size mix); and size mismatch: null sizes differ from the witness size by up to 25% (e.g. p = 71: witness 189, nulls 217–234; p = 109: 399 vs 378; p = 97: 237 vs 288–294), while N3_rest rises with s (greedy p = 59: about +0.004 per +30% in s). In any case Δ/|G| ≈ 10⁻⁷–10⁻⁶ and decreasing, which is not T1-type.

### 3.3 Why this lens could not have succeeded at fixed order (heuristic barrier, combining known facts)
- U²: for a (1..C)-set, ĥ on the line of directions through x0 is p times the 1-D Fourier transform of the column S ∩ {x = x0} (the dual line of a point (x0, y0) is b = y0 − m x0). So Σ|f̂|⁴ ≤ p⁵·Σ_cols E(col) ≤ p⁶ C³, giving N2 = O_C(1) unconditionally. This is the known Barrier F-energy (W35-pfr-km), restated.
- U³: the data say N3 = 3 + (symmetry count) + o(1) on all prime witnesses and all nulls; the char-3 YES family has N3 = O(1) too (W46 Thm A). A fixed-order Gowers statistic is therefore O(1) on both sides at the computed sizes; the only O(1) signal is an exact chart symmetry. Under the NO hypothesis the witnesses stop existing, so the statistic cannot become "structured" pre-asymptotically unless the witnesses do; this is the same vacuity as H in W46-curve-incidence.
- Not proved: an unconditional bound N3 = O_C(1) for all (1..C)-sets. A proof would give a barrier for every fixed-order T1 at d = 3; the natural route (count 8-tuples of S whose dual cube system has rank < 8: x-coordinates of the form X_ε = −B(ε)/A(ε) with A, B affine in ε ∈ {0,1}³) was only sketched, not carried out.

## 4. Limitations
- Only N3. N4 not computed (exact cost × |G|; see §1.1).
- Fixed chart (the stored coordinates), on purpose: the null shares the chart and the group position. A chart-averaged statistic was not run.
- 4 witnesses (107, 113, 137, 139) untestable with the run made: their full-group instances have no solution other than normaliser images of the witness; subgroup nulls were run only at 71 and 97. p = 157..181 not run (budget).
- Null samples are small (6–18); z-values are rough. The decision rule uses large thresholds and the absolute size Δ for that reason.
- The null is "same orbit instance, local search", not the kissat sampler that produced the K7 witnesses.

## 5. Status labels
- SOLID: engine (brute-force checks, reproduction of N3 = 4.0803 at q = 27; reproduced in review with independent code); group identification (not re-checked in review); the h(−z) = h(z) symmetry of exactly the icosahedral witnesses; the table values.
- SOLID (known): N2 = O_C(1) (Barrier F-energy). N3 ≥ 1 holds for every f (W44 Cor 2.1), so it explains nothing about the +1.
- DATA + HEURISTIC (repeat of W44's predictor 3 + Σc_t⁴ + 3Στ_t⁴): baseline N3 ≈ 3; "N3 = 3 + #reflections + O(10⁻²)"; the +1 is generic for even functions (random even f: 4.00 vs 3.00). HEURISTIC: interpretation of the residual drift (Stouffer ≈ +2.6, inflated; size mismatch untested).
- UNEXPLAINED: the p = 97 excess (+0.013, z = +6.5). Probable size artefact: p = 109 (z = +3.1).
- NOT SUPPORTED at detectable strength (under the pre-registered rule, on 11 of 19 witnesses): "prime witnesses show fixed-order U³ non-uniformity of the dual load beyond their symmetry group". The test sees only δ ≳ (3/|G|)^{1/8} ≈ 0.31–0.43 (S2: δ ≳ p^{−1/4}); a prime-only U³ T1 with smaller δ is untested.

Novelty: a group-matched (same orbit instance) null for Gowers statistics of the dual load was not found in the repo / literature read (it executes the W46-exact-u4-u5 untried variant); the main numbers are a negative result. The "3 + 1" decomposition is W44's (repeat); W44 had already computed N3 on prime sets up to p = 59 with cap 7.

ROUTE TO PROOF: no — the tested prime witnesses (11 of 19) are at null level for N3_rest against the group-matched null (|Δ| ≤ 0.013), but only at detectable strength δ ≳ 0.3; the only O(1) signal is the generic even-function +1 (W44), shared by the char-3 YES family.

## 6. Reproduction
Copy `compute/lsinv` to a scratch directory and build `lsinv`, `orbinc` (gcc -O2). Then, from `scripts/`:
- `python3 selftest.py`; `python3 identify_groups.py LSINV_DIR`; `python3 check_reflection.py`
- `NNULL=6 NGREEDY=1 nice -n 19 python3 run_main.py LSINV_DIR WORKDIR ../out/main.jsonl 59 71 73 83 89 97 101 103 107 109 113 137 139` (p = 59 run first with NGREEDY=2)
- `LSINV=LSINV_DIR WORKDIR=WORKDIR nice -n 19 python3 run_extra.py LSINV_DIR WORKDIR ../out/main.jsonl`
- `NNULL=5 NGREEDY=1 ... run_main.py ... 151`; `NNULL=3 NOTHER=1 NGREEDY=0 ... run_main.py ... 193`
- `python3 run_char3.py ../out/char3.jsonl`; `python3 summarise.py ../out/main.jsonl > ../out/summary.md`
Compute: about 45 CPU-minutes in total, 1 core, nice 19 (p = 151 ≈ 45 s per set, p = 193 ≈ 2 min per set).

---

## TRIED_LOG entry draft

### W49-prime-T1-normalised — Prime-only N3 of the dual load off the pencils against a group-matched (same orbit instance) null, p = 59..193
- **Wave / dir:** wave 49, `2026-12-13_wave49_prime_t1_normalised/` (memo.md; scripts/gowers_engine.py, selftest.py, identify_groups.py, run_main.py, run_extra.py, run_char3.py, check_reflection.py, summarise.py; out/main.jsonl, out/summary.md, out/char3.jsonl). Reviewed (review.md).
- **Direction:** NO (tests whether prime witnesses carry any fixed-order Gowers non-uniformity; executes the W46-exact-u4-u5 untried variant "prime-only T1 statistic with a normalised null").
- **Method & exact parameters:** decision rule pre-registered in memo §1 before computing. Exact N3 = |G|‖f‖_{U³}⁸/v⁴ of the dual load on G = F_p² (chart z = 1), split into pencil-collapsed cubes and the rest (N3_rest, primary). All stored witnesses at p ≥ 59 are group-invariant (icosa, Klein, Hesse, hesse_sub, Singer subgroups, kr:3; identified in memo §2.1). Null = distinct invariant (1..C)-blocking sets of the same orbit instance from `compute/lsinv` tabu search (random seeds; a mixture of K_r classes for kr:3; subgroup nulls at p = 71, 97), 4–18 per witness; secondary unstructured greedy (0..C) null. 11 usable tests (p = 59, 71, 73, 83, 89, 97, 101, 103, 109, 151, 193) of 19 witnesses; 107, 113, 137, 139 not testable (no other solution of the full-group instance), 157..181 not run. Calibration at q = 9, 27 (two-graph, Baer, unital) over F_3^{2r}. About 45 CPU-min, 1 core, nice 19.
- **Outcome:** NULL LEVEL by the pre-registered rule on the 11 testable witnesses (8 of 19 untested). Reviewed: engine and table values reproduced with independent code.
  - DATA: |z| ≥ 3 only at p = 97 (+6.5, mismatched null; an unexplained +0.013, not size, not the reflection count) and p = 109 (+3.1, Δ = +0.0012; plausibly a size artefact, witness 5.6% larger than every null). Max |Δ| = 0.013 ≪ 1 (S2 threshold); ρ3 falls 0.43 → 0.308 (p = 59 → 193), which is implied by N3 ≈ 3 and is not independent evidence. Upward drift (witness in the upper half of its null at 8 of 11 tests; Stouffer ≈ +2.6, inflated by small-n sd) at the 1/|G| scale, unexplained (kissat vs local-search sampling, size mismatch up to 25%).
  - Power: only a T1 with δ ≳ 0.31–0.43 (S2: δ ≳ p^{−1/4} ≈ 0.27 at 193) is excluded; δ ≲ 0.25 is untested, not refuted.
  - DATA + HEURISTIC (repeat of W44's predictor 3 + Σc_t⁴ + 3Στ_t⁴ and V∞-homology observation): N3 = 3 + (number of point reflections of h in the chart) + O(10⁻²) on every set computed. The +1 at p = 59, 89, 101 is diag(1, −1, 1) ∈ tetra ⊂ icosa (homology, centre V∞), h(−z) = h(z) checked for exactly these three witnesses. The +1 is generic for any even function (random even f on F_59²: N3 ≈ 4.00 vs 3.00), via antipodal cubes 2x + h1 + h2 + h3 = 0. N3 ≥ 1 holds for every f (W44 Cor 2.1), so the earlier "solid lower bound" was vacuous. The icosahedral nulls carry the same +1 (3.95–3.98 vs greedy 2.94–2.97). The q = 27 two-graph's N3 = 4.080 (reproduces W44/W46) has the same origin ((x, y) ↦ (x, −y)).
  - Controls: Baer q = 9 N3 = 51.9, unital q = 9 N3 = 9.09 (high, as expected); greedy nulls 2.85–3.18.
  - Novelty: the group-matched null for Gowers statistics of the dual load was not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** pre-registered stop: the tested prime witnesses are at null level against the group-matched null at detectable strength (δ ≳ 0.3); the only O(1) signal is the generic even-function +1 (W44), shared by the char-3 YES family; with W46 Thm A/B, fixed-order U³ is O(1) on both sides.
- **Untried variants:**
  - An unconditional bound N3 = O_C(1) for all (1..C)-sets (count 8-tuples of S whose dual cube system has rank < 8; x-coordinates X_ε = −B(ε)/A(ε), A, B affine in ε). This would give a barrier for every d = 3 T1.
  - Subgroup nulls for p = 107, 113, 137, 139 and runs at p = 157..181; exact or sampled N4_rest; a chart-averaged N3.
  - Explain the 1/|G|-scale upward drift and the p = 97 excess (sample kissat solutions of the same instances as the null; size-matched nulls).
  - A statistic with power at δ ≲ 0.25 (larger p, or a sharper normalisation).
