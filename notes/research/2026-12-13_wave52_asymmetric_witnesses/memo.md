# Wave 52: asymmetric (trivial-stabiliser) cap-7/cap-8 sets at p = 59..139, and curve richness / N3_rest on them

Status: research memo, reviewed (review.md); NO-GO as a route, recorded as a data entry: 26 trivial-stabiliser (1..C)-sets (p = 59..139, C = 7/8/9; re-verified independently by colour refinement) are random-like or intermediate for conics, cubics ≳ 0.5p and N3_rest; seeded excesses are (partly) inherited; the load-kurtosis explanation of N3_rest is post hoc and leaves a residual ≤ 0.005 at p ≤ 73; the 0.2p–0.5p cubic band is unexamined; Lemma CB is known (Kaplan–Matei-type moment/rank count). Review edits R1–R9 applied.

## 1. Pre-registration (written before the statistics were computed on the sets used below)

Note (review): the pre-registration is the author's statement; it is not verifiable from the files.

Disclosure: before this section was written I had run the statistic once, as a timing test, on one plain-search cap-8 set at p = 101 (s = 390, trivial stabiliser): R2 = 21, R3 = 26, N3_rest = 2.969. No control had been computed and no other value had been seen.

**Question.** W46/W49 found that rich curves on the stored prime witnesses (p ≥ 59) are explained by symmetry. Each witness is invariant under a group (A5, PSL(2,7), Hesse, Singer subgroups, K_r). Every rich curve is a whole or partial invariant curve, matched by random orbit unions, and Lemma OB (Corrádi) forces rich curves on symmetric sets to be nearly invariant. N3_rest is at the group-matched null level. On a set with trivial stabiliser, Lemma OB is empty (N = 1 gives m ≤ s) and symmetry predicts nothing. Question: once the symmetry is removed, do curve richness or N3_rest exceed the uniform (U) and capped-greedy (K) controls?

**Sets.**
- A-sets: (1..C)-sets with C = 7 or 8 and certified trivial stabiliser.
- They are produced by plain weighted local search (`scripts/pls.c`, no group). It starts from a perturbation of a stored invariant witness W: keep a random (1 − f) fraction of W, add f·|W| uniformly random points, then search. f = 1 means a uniform random start of size |W|, so no information from W is used.
- With FORBID, the removed points of W are excluded from the search. Without it, cap-7 searches return to W.
- Each A-set is verified by `src/verify.py` and `compute/sweep/verify_pairs.py`. Its stabiliser is recomputed with the complete frame method.

**Controls per prime.** U = uniform random sets of the same size. K = random greedy (0..C)-sets of the same size, which are not blocking (as in W49). The seed W is also reported as a reference; it is not a control.

**Statistics** (identical trial counts within a prime):
- R2: best m* over conics found by T2 random 3-point nets.
- R3: best m* over cubics found by T3 random 7-point nets (the W49 "gen" scan).
- Both scans are exact inside each net. m* = points on the curve minus points on F_p-line components.
- N3_rest: the W49 statistic, the dual-load U³ sum minus pencil-collapsed cubes, in the chart z = 1.
- Inh: for seeded A-sets, |A ∩ E0|, where E0 is the best invariant cubic of the seed in W49 (`inv_best_coef`).

**Decision rule** (per statistic X ∈ {R2, R3, N3_rest}, pooled over all A-sets with trivial stabiliser):
- z_A = (X(A) − mean_ctrl)/sd_ctrl. The control pool is U ∪ K at the same prime. If sd_ctrl = 0, use sd = 1 for R2/R3.
- **EXCEEDS**: the median z_A over A-sets is ≥ 2, and X(A) > max(control) for ≥ 2/3 of the A-sets, separately among the A-sets with f = 1 (no witness information) and those with f < 1.
- **RANDOM LEVEL**: the median z_A is in (−2, 2) and fewer than 1/3 of the A-sets exceed max(control).
- **INTERMEDIATE**: anything else.

A curve that is a remnant of a seed's invariant curve (measured by Inh) is inherited symmetry, not new structure. It is reported separately and does not count for EXCEEDS among the f = 1 sets.

**Expectation stated beforehand.** RANDOM LEVEL for all three statistics among the f = 1 A-sets. For seeded A-sets, Inh ≈ (1 − f)·|E0 ∩ W| + chance, i.e. inherited structure fading linearly. At p = 73 the Hesse cubic (90 points in W) gives R3 well above the controls for f < 1; that is inherited symmetry.


Extension, decided after the cap-8 runs at p = 127 and 137 failed (section 2) and before any statistic at p = 139 was computed: (1..9)-sets at p = 139, seeded from the order-36 witness `p139_K8_G36` (W49). These test the top of the window with the same rule. They are cap 9, not cap 7/8, and are labelled that way everywhere.

## 2. Construction: 26 verified (1..C)-sets with trivial stabiliser

Plain local search `scripts/pls.c` (weighted line penalties, no group), driven by `scripts/make_asym.py`. Every set found was checked by `src/verify.py` and `compute/sweep/verify_pairs.py` (both OK for all 26, `out/verify.log`). Its full stabiliser in PGL(3,p) was recomputed by the complete frame method (`pgcore.stabiliser`) and is **trivial for all 26**. The sets are stored in `witnesses/`; each header gives the seed, f, FORBID and the overlap with the seed. The raw search log is `out/gen_raw.jsonl`.

| p | C | seed (stabiliser order) | sets found (f = 0.25 / 0.5 with FORBID; f = 1) | sizes | overlap with seed (f = 1) | search time per success |
|---|---|---|---|---|---|---|
| 59 | 7 | p59_K7 (60) | 1 / 1 ; 2 | 205–211 | 6, 8 | < 0.1 s |
| 71 | 7 | p71_K7 (168) | 1 / 1 ; 3 | 246–251 | 8–10 | 0.3–7 s |
| 73 | 7 | p73_K7 (36, Hesse) | 2 / 0 ; 3 | 251–254 | 11–14 | 8–37 s |
| 103 | 8 | p103_K7 (36) | 1 / 1 ; 2 | 389–396 | 11, 14 | < 0.1 s |
| 113 | 8 | p113_K7 (168) | 1 / 1 ; 2 | 437–447 | 14, 15 | < 0.1 s |
| 139 | **9** | p139_K8_G36 (36) | 1 / 1 ; 2 | 583–589 | 14, 23 | < 0.1 s |

Failures (no set; not evidence of non-existence, since invariant cap-7/cap-8 sets are known at these primes): p = 73, C = 7, f = 0.5 (40 s; one f = 1 replicate also failed); p = 83, C = 7, f = 0.25 FORBID (40 s, 48 violated lines left) and f = 1 (200 s, 42 left); p = 127, C = 8, f = 1 (60 s and 240 s, 22 and 27 left); p = 137, C = 8, f = 1 (240 s, 47 left); p = 139, C = 8, f = 0.1 / 0.25 / 0.5 FORBID (60–90 s, 33–57 left).

**Observation (DATA; single short runs, one or two per prime, so "reach" is indicative only).** Plain search has an apparent reach. Cap 8 is found in under 0.1 s at p = 103 and 113 but not in 240 s at p = 127 and 137. Cap 7 takes seconds at p = 71, 73 and fails in 200 s at p = 83. Cap 9 at p = 139 takes 0.05 s. So for C = 7, 8 the "random-like" sets with trivial stabiliser only reach p ≈ 75 and p ≈ 115. Above that, the only known cap-7/8 sets are invariant. One natural reading (heuristic, not tested) is a search-hardness threshold of random-CSP type for plain search near C ≈ λ + c·√λ with λ = s/p. It does not say that asymmetric sets stop existing. The lens window p = 59..139 is therefore covered with cap 7/8 only up to 113, and at 139 with cap 9.

## 3. Results (pre-registered statistics)

Full per-set table: `out/summary.md` (generated by `scripts/summarise.py` from `out/stats.jsonl`). Controls: 3 U + 3 K per prime of the median A-size (one K failed at p = 113), T2 = T3 = 20000 nets.

| p | stat | U+K mean ± sd | max ctrl | A (f < 1) | A (f = 1) | seed W | first-moment level (fm) |
|---|---|---|---|---|---|---|---|
| 59 | R2 / R3 | 18 ± 1.0 / 24 ± 0.6 | 18 / 25 | 20, 18 / 24, 24 | 18, 17 / 26, 24 | 20 / 23 | conic 18, cubic 25 |
| 71 | R2 / R3 | 19 ± 0.4 / 24 ± 0.5 | 20 / 25 | 20, 18 / 25, 25 | 19, 19, 20 / 25, 24, 25 | 16 / 27 | 19, 26 |
| 73 | R2 / R3 | 19 ± 1.3 / 24 ± 0.4 | 21 / 25 | 19, 19 / 24, 25 | 19, 18, 19 / 24, 24, 24 | 20 / **90** | 19, 27 |
| 103 | R2 / R3 | 21 ± 0.8 / 26 ± 0.4 | 22 / 27 | 20, 24 / 25, 26 | 21, 21 / 26, 27 | 18 / 25 | 21, 29 |
| 113 | R2 / R3 | 21 ± 0.5 / 27 ± 1.0 | 22 / 28 | 21, 22 / 26, 27 | 22, 22 / 26, 27 | 24 / 27 | 21, 30 |
| 139 (C = 9) | R2 / R3 | 22 ± 0.4 / 27 ± 0.8 | 23 / 29 | 25, 25 / 27, 29 | 23, 24 / 27, 28 | 24 / 27 | 23, 32 |

N3_rest (U+K mean ± sd → A values): p = 59: 2.9420 ± 0.0035 → 2.9496, 2.9428 | 2.9431, 2.9464; p = 71: 2.9516 ± 0.0022 → 2.9560, 2.9562 | 2.9524, 2.9522, 2.9540; p = 73: 2.9549 ± 0.0022 → 2.9566, 2.9568 | 2.9549, 2.9584, 2.9559; p = 103: 2.9688 ± 0.0006 → 2.9697, 2.9690 | 2.9696, 2.9688; p = 113: 2.9716 ± 0.0005 → 2.9722, 2.9725 | 2.9727, 2.9720; p = 139: 2.9774 ± 0.0006 → 2.9778, 2.9770 | 2.9775, 2.9776 (f < 1 | f = 1).

**Pre-registered decision** (pooled, `out/summary.md`):

| statistic | f = 1 (n = 14) | f < 1 (n = 12) |
|---|---|---|
| R2 | median z +0.00, 7% above max ctrl → **RANDOM LEVEL** | median z +0.89, 33% → INTERMEDIATE |
| R3 | median z −0.20, 7% → **RANDOM LEVEL** | median z 0.00, 0% → **RANDOM LEVEL** |
| N3_rest | median z +0.44, 36% → INTERMEDIATE | median z +1.05, 50% → INTERMEDIATE |

No statistic EXCEEDS. The two kinds of INTERMEDIATE are resolved below. Both resolutions are **post hoc** and labelled as such.

### 3.1 R2, f < 1: inherited from the seed (post hoc)
The f < 1 excess comes from p = 139 (25, 25 against a control max of 23) and one set at p = 103 (24). For p = 139 I evaluated the seed W on the best conic of each A-set (`out/stats.jsonl` coefficients). For the f = 0.25 set, the best conic carries 24 points of W and 19 of the A-set's 25 points are seed points. For f = 0.5 the figures are 15 and 11. For the f = 1 sets, the seed points on the conic number 5–6, and the A-points on the conic that come from the seed number 0–2. The f = 0.25 conic is a remnant of W's rich invariant-orbit conic: **inherited symmetry**, as the pre-registration anticipated for seeded sets. The f = 0.5 conic is only *partly* inherited (11 of 25 points are seed points, 14 are fresh): it is better described as partial inheritance plus upper tail (the post-hoc U batch below also reaches 25, once in 12). The seed overlap of the p = 103 f = 0.5 conic (R2 = 24) was not computed: its attribution is unchecked. The f = 1 set at p = 139 with R2 = 24 (z = +2.9 against 6 controls with sd 0.41) shares 0 points with W on its conic. A larger post-hoc batch (`scripts/conic_batch.py`, `out/conic_batch_p139.jsonl`) puts it at random level: 12 fresh plain-search (1..9)-sets have R2 ∈ {22×5, 23×4, 24×2, 25×1} (mean 22.9), and 12 uniform sets of the same size have {22×3, 23×5, 24×3, 25×1} (mean 23.2). The earlier batch at p = 103 (`out/conic_batch_p103.jsonl`, 15 + 15) gives means 20.93 (A) and 21.00 (U). The observed R2 equals the conic first-moment level fm at every prime (18, 19, 19, 21, 21, 23).

### 3.2 N3_rest: consistent with a load-kurtosis effect (post hoc, heuristic)
N3_rest is not invariant under changes of the one-point distribution of the dual load. A blocking (1..C)-set has loads in [1, C], so its kurtosis k4 = E f⁴/v² is lower than that of U (loads 0..15) and lower than that of K (0..C, with empty lines). `scripts/n3_loadprofile.py` fits N3_rest = a_p + b·k4 on the 35 U/K controls only: b = −0.0036, residual sd 0.0013. It then reports A-residuals (`out/n3_loadprofile.md`). Over the 26 A-sets the median residual is **−0.86 sd** (mean −0.38). Only p59_C7_f0.25 is far out (+4.0 sd, per `out/n3_loadprofile.md`); its seed W has the anomalous N3_rest = 3.95 and the set keeps 109 of W's 195 points (inherited). Caveat: the k4 fit is effectively a two-cluster contrast (U: k4 ≈ 3.0–3.4; K: 2.28–2.65). At p ≤ 73 the A-sets' k4 (2.06–2.17) lies *outside* the control range (min 2.28), so the correction is a genuine extrapolation. With K alone as the reference, A − mean(K) is up to +0.005 at p = 59, +0.0028 at p = 71 (seeded sets with seed overlap ≤ 9, so not inherited; more than 10 K-sd above every K control) and +0.0024 at p = 73; it is ≤ 0.001 only at p ≥ 103. **Verdict for N3_rest: HEURISTIC, post hoc: consistent with a load-kurtosis effect under linear extrapolation; a residual excess of size ≤ 0.005 at p ≤ 73 is unexplained (the same scale W49 calls null).**

### 3.3 What R3 can and cannot see (important limitation)
At p = 139 the seeded f = 0.25 set still has **39 points** on the seed's invariant Hesse-type cubic (column Inh), yet its R3 is 27. The 20000-net 7-point scan does not find a 39-point cubic in a 583-point set: the detection probability per net is about (39/583)⁷ ≈ 6·10⁻⁹. The seed itself (45 points on that cubic) also shows R3 = 27. At p = 73 the R3 scan did find the Hesse cubic of W (90 points, i.e. 1.23p), but only because it is huge. So "R3 at random level" means only: **no cubic with ≳ 0.5p–0.8p points** (the W49 blindness band). Cubics with 0.2p–0.5p points on asymmetric sets remain unexamined, exactly as in W49. This is a statement about the detector, not about the sets.

### 3.4 Inheritance fades with the overlap with the seed (not linearly in f)
Inh = |A ∩ E0| (E0 the seed's best invariant cubic, W49 coefficients): p = 59: 22, 8 (f = 0.25, 0.5) vs 7, 2 (f = 1), controls 1–5, seed 27; p = 73: 6, 5 vs 5, 7, 4, controls 3–5, seed 90; p = 103: 34, 15 vs 9, 6, controls 0–5, seed 45; p = 139: 39, 22 vs 4, 5, controls 2–6, seed 45. The pre-registered predictor (1 − f)·|E0 ∩ W| is wrong where the search drifts far from the start. The overlap-scaled predictor (|A ∩ W|/|W|)·|E0 ∩ W| + control mean fits: p = 59: 18, 12 predicted vs 22, 8 observed; p = 103: 35, 22 vs 34, 15; p = 139: 37, 25 vs 39, 22; p = 73: the cap-7 search keeps only 10–12 of W's 252 points even at f = 0.25, so it predicts 8 vs 6, 5. The Hesse cubic (90 points of W) is destroyed. For f = 1 the value is at control level everywhere.

## 4. A solid but low-information lemma: low curve moments see only the line-load histogram

**Lemma CB (SOLID; a direct specialisation of known methods, not new: the same moment/rank double count is the engine of Kaplan–Matei, "Counting plane cubic curves over finite fields with a prescribed number of rational intersection points", arXiv:2003.13944; also projective Reed–Muller weight-enumerator territory).** Let S ⊂ PG(2,q), any q. For a nonzero form F of degree d, let m_F = |S ∩ V(F)(F_q)|. Then for every k ≥ 1,
  Σ_{[F]} C(m_F, k) = Σ_{T ⊂ S, |T| = k} (q^{N_d − rk(T)} − 1)/(q − 1),  N_d = C(d+2, 2),
where [F] runs over forms up to scalars and rk(T) is the rank of the evaluation map of degree-d forms on T. (Proof: double count the pairs (T, [F]) with T ⊂ V(F).) For k ≤ 2d + 1 we have rk(T) = k unless some line contains ≥ d + 2 points of T (the classical criterion for k ≤ 2d + 1 points to fail to impose independent conditions on degree-d curves; see Eisenbud–Green–Harris, "Cayley–Bacharach theorems and conjectures", for the general statement). In that case, since at most one line can carry ≥ d + 2 points of T when k ≤ 2d + 1, rk(T) = d + 1 + (k − j), where j ≥ d + 2 is the number of points of T on that line. Note that CB concerns m_F, which counts all points on V(F) including line components; the statistics R2, R3 of section 3 use m*, with line components removed. Hence **for k ≤ 2d + 1 (k ≤ 5 for conics, k ≤ 7 for cubics) the k-th binomial moment of curve richness is a function of s and the line-load histogram {n_L} alone.** In particular, a (1..C)-set with C ≤ d + 1 has exactly the moments of an arc of the same size in this range.

Numerical check of the rank criterion (`scripts/ehg_rank_check.py`, d = 2, 3, k = d+2..2d+1, random and near-collinear k-subsets): q = 5, 7, 9, 27: 200 subsets each, 50–65 defective, **0 mismatches**. q = 9 was rerun with another seed (100 subsets, 0 mismatches). The conic version over smooth conics (with 4- and 5-arc counts, `scripts/conic_moments.py`) was checked by brute force at p = 5, 7 (`out/conic_moments.txt`).

**Why it is low-information.** Every (1..C)-set has the same low moments as a random set with its load histogram, and that histogram differs from a uniform set's only by the truncation of n_L ∉ [1, C]. That truncation moves the k-th moment by a relative O(k⁵/q²) for cubics (HEURISTIC estimate, not proved: the correction is driven by collinear 5-subsets). So moments of order ≤ 2d + 1 carry no information beyond s and the line-load histogram (the histogram itself does distinguish (1..C)-sets, which have no empty lines; compare W31: overlap moments up to order 4 random-like). Curve richness of order m* ≫ 2d + 1 (m* ≈ 20–30 here) is a tail event outside the range of CB; that R2 sits at its first-moment level fm in section 3 is data, not a consequence of CB. CB gives no lever.

## 5. Conclusions

- **Question answered (DATA, for the statistics as defined).** With symmetry removed, curve richness (best conic from 3-nets, best cubic from 7-nets) and N3_rest of the dual load are at the level of uniform and capped-greedy controls. Conics sit exactly at the first-moment level. N3_rest is consistent with the level fixed by the one-point load distribution under a linear extrapolation (post hoc; residual ≤ 0.005 at p ≤ 73 unexplained). The conic excesses are inherited (fully at p = 139 f = 0.25, partly at f = 0.5) remnants of the seed's invariant curves, and they fade with the overlap with the seed, not with f.
- This narrows (does not close) the escape route left by W46/W49 — only for p ≤ 113 at cap 7/8, for conics, for cubics with ≳ 0.5p points, and for N3_rest ("the structure seen on witnesses is symmetry; maybe asymmetric witnesses hide a different structure"). As far as these detectors reach, asymmetric (1..C)-sets are random-like. Asymmetric cap-7/8 sets were, however, reached by plain search only up to p ≈ 75 (cap 7) and p ≈ 115 (cap 8), in single short runs. Above that, all known cap-7/8 sets are invariant, so the question "is a large-p cap-8 set necessarily structured?" is untouched by this data.
- Limitations: n = 26 sets (14 with f = 1), 6 controls per prime (low power: "RANDOM LEVEL" means "not separated by a 6-control test", not positive evidence of randomness), plus the post-hoc conic batches; cubics with 0.2p–0.5p points are unexamined (section 3.3), so the R3 verdict carries no information in the band relevant to the barrier; N3_rest only (no U⁴); the extension at p = 139 is cap 9.
- Compute: about 21 CPU-min of search, 25 CPU-min of statistics, about 15 CPU-min of post-hoc conic batches and checks; at most 2 processes, nice 19.

ROUTE TO PROOF: no — asymmetric (trivial-stabiliser) (1..C)-sets are at the random or intermediate level for conics, cubics ≳ 0.5p and N3_rest. The excesses are (partly) inherited from seed symmetry or consistent with a post-hoc load-kurtosis effect. Lemma CB (known) shows that low curve moments carry no information beyond s and the line-load histogram, so neither symmetry nor low-order curve statistics supply "bounded loads ⇒ intermediate-scale structure".

## 6. Files
- `witnesses/` — 26 verified (1..C)-sets with trivial stabiliser (C = 7: p = 59, 71, 73; C = 8: p = 103, 113; C = 9: p = 139).
- `out/gen_raw.jsonl` (search log, including failures), `out/verify.log`, `out/stats.jsonl`, `out/summary.md`, `out/n3_loadprofile.md`, `out/conic_batch_p103.jsonl`, `out/conic_batch_p139.jsonl`, `out/conic_moments.txt`.
- `scripts/`: `pls.c` (plain search), `make_asym.py`, `run_stats.py`, `analyse.py`, `summarise.py`, `n3_loadprofile.py`, `conic_batch.py`, `first_moment.py`, `conic_moments.py`, `ehg_rank_check.py`, plus engines `pgcore.py`, `curves.py`, `gowers_engine.py`, `hyperacc.c` (from W49). Build directory and control sets live in a scratch directory set by `W49_BUILD`/`W52_TMP`; controls are regenerated deterministically from the seeds in `run_stats.py`.

## 7. TRIED_LOG entry draft

### W52-asymmetric-witnesses — Trivial-stabiliser cap-7/8 sets by plain search, curve richness and N3_rest vs U/K controls
- **Wave / dir:** wave 52, 2026-12-13_wave52_asymmetric_witnesses. Reviewed (review.md).
- **Predecessors / partial repeats:** W46-curve-incidence-test (random level on p ≤ 43 asymmetric witnesses), W31-ultra-approx (low moments random-like), W49-exact-cubic-richness and W49-prime-T1-normalised (same detectors); CB is a specialisation of Kaplan–Matei-type moment counts.
- **Goal:** test whether curve richness or N3_rest exceed the controls once symmetry (Lemma OB, group-matched nulls) is removed.
- **Method & exact parameters:** plain weighted local search (no group) seeded from perturbed invariant witnesses (keep a 1 − f fraction, f ∈ {0.25, 0.5} with the removed seed points forbidden, f = 1 = uniform start). 26 sets verified with src/verify.py and verify_pairs.py, full stabiliser trivial: C = 7 at p = 59, 71, 73; C = 8 at 103, 113; C = 9 at 139 (extension). Pre-registered statistics: R2 (3-nets, T = 20000), R3 (7-nets, T = 20000), N3_rest (dual load, chart z = 1), Inh on the seed's invariant cubic; controls 3 U + 3 K per prime; pre-registered rule EXCEEDS / RANDOM LEVEL / INTERMEDIATE. Post hoc: conic batches 15 + 15 (p = 103) and 12 + 12 (p = 139); a k4-regression of N3_rest on the controls; Lemma CB check (q = 5, 7, 9, 27). About 60 CPU-min, ≤ 2 processes, nice 19.
- **Outcome:** no statistic EXCEEDS. R2 (f = 1) and R3 are at RANDOM LEVEL. The R2 f < 1 excess is inherited at p = 139 f = 0.25 (19 of 25 points from the seed) and only partly at f = 0.5 (11 of 25). N3_rest is INTERMEDIATE and consistent with a load-kurtosis effect (extrapolated; median A residual −0.86 sd; residual ≤ 0.005 at p ≤ 73 unexplained). R2 equals the conic first-moment level at all six primes. The R3 "RANDOM LEVEL" verdict carries no information in the 0.2p–0.5p band, which is the band relevant to the barrier. Single short runs failed at cap 7, p = 83 (200 s) and cap 8, p = 127, 137 (240 s); cap 9 at 139 takes 0.05 s. Lemma CB (SOLID, known; cf. Kaplan–Matei arXiv:2003.13944): binomial moments of curve richness of order ≤ 2d + 1 depend only on s and the line-load histogram.
- **Why it stopped:** asymmetric witnesses look random for every detector used. The R3 scan is blind below about 0.5p (it misses a 39-point cubic at p = 139). Low moments (order ≤ 2d + 1) are functions of the line histogram.
- **Untried variants:** asymmetric cap-7/8 sets beyond the plain-search reach (p ≥ 83 / 127), e.g. by search with a symmetric start whose group is then broken; exact cubic certification at 0.2p on asymmetric sets; U⁴ of the dual load; quartic nets.
