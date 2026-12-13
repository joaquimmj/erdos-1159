# Wave 43 — Pencil-variance ladder for (1..4)-sets at q = 7, 8, 11 (controls q = 9, 27)

Status: research memo, reviewed (review.md); GO as data (V\*(7) = 2, aggregated-counting negatives), NO-GO as a route: the ladder breaks at V = 2 at q = 7, V\*(5) = V\*(9) = 0, V\*(8) ∈ [14/9, 4] at solver level.

Review corrections applied (review.md E1–E6): three LP-only q = 7 exclusions are uncertified; V\*(8) ∈ [14/9, 4] at solver level (not (0, 4]); the mod-3 negative is scoped to aggregated counting; "low-variance points are isolated" holds only for the window-centre witnesses; U2 = W34-c1 shape B0 and the σ = 1 V = 7/8 profiles = W38 U3m1 are repeats; q = 5 control added.

Lens: SAT-test, for q = 7, 8, 11, whether a (1..4)-set S has a point O whose pencil profile has
variance at most v, for v = 0, 1, 2, ... (W38's U3 is the case v = 0). Certify UNSAT with DRAT where
possible. Find the variance threshold at which the q = 7, 8 obstruction breaks. Test whether the
UNSAT proofs at each level reduce to mod-3 counting.

**Outcome in one line.** At q = 7 the threshold is exactly **V\* = 2**. All 24
pencil profiles with V < 2 are impossible: 16 by DRAT-verified UNSAT and 8 by an LP counting
relaxation (HiGHS). Five of the 8 LP exclusions are also DRAT-UNSAT; three LP-only exclusions
(1;(0,6,2,0);11, 0;(5,3,0,0);11, 1;(0,5,3,0);12) are HiGHS verdicts, confirmed UNSAT by the reviewer's
independent SAT encoding but without a DRAT certificate (review E1). Four profiles with V = 2 are
realised, two of them at the centre of the window (|S| = 16, 17).
At q = 8 this memo's own scan left U2 and every profile between U3 and V = 4 UNKNOWN at 20 s. Per the
review, U2 and all four V = 8/9 profiles at q = 8 are UNSAT (solver verdicts without DRAT, reviewer
encoding), and U3 is DRAT-UNSAT (W38); hence **V\*(8) ∈ [14/9, 4] at solver level** (review E2). At
q = 11 nothing new was decided.

**On the mod-3 question the answer is negative, at the aggregated granularity tested.** Every one of
the 16 q = 7 profiles that needs SAT has an exact integer solution of a per-pencil-line double-counting
model. That model contains all per-point identities (hence all per-point mod-3 congruences), the
per-pencil-line incidence (defect) counts of W38 §2.4, and *class-level* pair counts, with
integrality. At q = 7, 8, 9, 11, integrality never excludes a profile that the LP relaxation
admits (0 out of 126). So the q = 7 obstructions are not explained by aggregated mod-3/pair counting.
W38 §2.5's exact F₃ reformulation of U3 is per-line incidence data, is not contained in this model,
and was not tested. For U2 the same negative was already reported by W34-c1 (no obstruction at the
level of per-direction residues + second moments + summed point residues). Nothing in this memo uses
that q is prime. ROUTE TO PROOF: no.

## 1. Definitions

S is a (1..4)-set of PG(2,q), s = |S|, n_L = |S ∩ L|, and σ = [O ∈ S]. The **profile** at O is
a = (a_1, ..., a_4), where a_k is the number of lines through O of load k. Then
Σ_k a_k = q + 1 and Σ_k k·a_k = s + qσ. The **pencil variance** is

  V_O = Σ_{L ∋ O} (n_L − μ)²,  where μ = (s + qσ)/(q + 1),

the sum of squared deviations, as in W38 §6 ("U3m1 has variance O(1)"). (q+1)·V_O is an integer.
The ladder statement L(q, v) says: some (1..4)-set has a point O with V_O ≤ v. The profiles are
enumerated (`scripts/profiles.py`), and only those with s in the moment window
[(4q+5−√(24q+9))/2, (4q+5+√(24q+9))/2] are kept. Each profile is a separate SAT instance, so
L(q, v) is the disjunction over the profiles with V ≤ v. V = 0 consists of exactly two profiles:
U3 (σ = 1, all loads 3, s = 2q+3) and **U2** (σ = 0, all loads 2, s = 2q+2). U2 was not treated as a
separate case in W38, apart from the q = 7 "Uk:2, O ∉ S" run (U23-all-2); but U2 is exactly W34-c1's
shape **B0** (R ∉ S, all lines through R of load 2, ε = 0), already UNSAT at p = 7 (LRAT + DRAT) and
SAT at q = 5 and q = 9 there, with the explicit family {x³} ∪ {−x³+dx+e} (review E5).

The number of profiles per level (q = 7) is: V = 0: 2; 7/8: 6; 3/2: 8; 15/8: 8; 2: 6; 23/8: 6;
7/2: 12; 31/8: 12; 4: 8; 39/8: 10.

## 2. Encodings and certification (solid)

- **SAT** (`scripts/ladder_cnf.py`). Each line has an exact unary counter (full equivalences), with
  load ∈ [1, 4]. For each pencil line, "load = k" is an indicator, and exactly a_k of these
  indicators hold (sequential counter).
- **Symmetry breaking.** The stabiliser of O induces PGL(2,q) on the pencil, which is 3-transitive.
  So the three largest loads of the profile go on x = 0, x = 1 and l_inf. The kernel
  (x,y) ↦ (x, by+cx+d) fixes every line through O and is 2-transitive on the affine points of
  x = 0, then transitive on those of x = 1. Hence (0,0), (0,1) ∈ S when k_0 − σ ≥ 2, and
  (1,0) ∈ S when k_1 − σ ≥ 1. This is the same argument as W38 scheme A, extended to arbitrary
  profiles.
- **Solvers.** CaDiCaL 3.1 with DRAT proofs, checked by drat-trim. Every SAT model is re-checked by
  an independent line-load checker (`scripts/check.py`).
- **Solver bug, worked around.** CaDiCaL 3.1 once printed an incomplete model (q = 7, σ = 1,
  a = (0,4,4,0)), which the checker caught. The runner now re-solves such cases with the
  pysat-bundled CaDiCaL and re-checks. All witness files in `out/*.set` pass
  `scripts/analyze_set.py`.
- **Sanity checks.** U3 at q = 7 is UNSAT, as in W38. U3 and U2 at q = 9 are SAT.
- **Witness minima.** For the repo's known (1..4)-sets, the minimum of V over all points is
  (`scripts/witness_var.py`): q = 7: 39/8; q = 8: 4 (27 sets); q = 9: 9/10 (24 sets); q = 11: 57/4;
  q = 16: 426/17.

## 3. Results

### 3.1 q = 7: threshold V\* = 2 (solid)

| level V | profiles (σ; a; s) | verdict |
|---|---|---|
| 0 | 0;(0,8,0,0);16 (U2) — 1;(0,0,8,0);17 (U3) | both UNSAT, DRAT verified |
| 7/8 | 0;(0,7,1,0);17 — 0;(1,7,0,0);15 — 1;(0,0,7,1);18 — 1;(0,1,7,0);16 | UNSAT, DRAT (the σ = 1 ones are W38 U3m1 repeats) |
| 7/8 | 0;(0,1,7,0);23 — 1;(0,7,1,0);10 | LP-infeasible (and DRAT-UNSAT) |
| 3/2 | 0;(0,6,2,0);18 — 0;(2,6,0,0);14 — 1;(0,0,6,2);19 — 1;(0,2,6,0);15 | UNSAT, DRAT |
| 3/2 | 0;(0,2,6,0);22 — 0;(6,2,0,0);10 — 1;(0,0,2,6);23 — 1;(0,6,2,0);11 | LP-infeasible (three of them also DRAT; 1;(0,6,2,0);11 is HiGHS only, reviewer SAT confirms UNSAT, no DRAT) |
| 15/8 | 0;(0,3,5,0);21 — 0;(0,5,3,0);19 — 0;(3,5,0,0);13 — 1;(0,0,3,5);22 — 1;(0,0,5,3);20 — 1;(0,3,5,0);14 | UNSAT, DRAT (the slowest: 64 s solve + 78 s check) |
| 15/8 | 0;(5,3,0,0);11 — 1;(0,5,3,0);12 | LP-infeasible (HiGHS only; reviewer SAT confirms UNSAT, no DRAT) |
| **2** | **0;(1,6,1,0);16** — 0;(4,4,0,0);12 — **1;(0,1,6,1);17** — 1;(0,4,4,0);13 | **SAT**, models checked |
| 2 | 0;(0,4,4,0);20 — 1;(0,0,4,4);21 | LP-infeasible |

Files: `out/ladder_q7.txt`, `ladder_q7_scan.txt`, `ladder_q7_certify.txt` (CNF sha256 prefixes in
each line), `agg_q7.txt`, and the witnesses `out/q7_V2_*.set`.

So **L(7, v) is false for v < 2 and true for v = 2**. The break happens at the centre of the window.
The first realisable profiles are U2 with one load-2 line split into a 1 and a 3 (s = 16 = 2q+2),
and the mirror image U3 with one 3 split into a 2 and a 4 (s = 17 = 2q+3). The perturbations
"one line off by 1" (V = 7/8) and "two lines off by 1 in the same direction" (V = 3/2) are all
impossible.

Structure of the witnesses (`scripts/analyze_set.py`):
- The s = 16 set: t = (22,12,10,13). Its low-variance point is isolated. The next smallest V is 4
  (one point), and every S-point has V ≥ 39/8.
- The s = 17 set: t = (20,10,12,15). Same picture: one V = 2 point, next smallest V is 39/8.
- The s = 12 set: t = (36,12,0,9), with loads in {1,2,4}. Nine points have V = 2. This highly
  structured small set is near the bottom of the window.
- The s = 13 set (review): one V = 2 point and **8** points with V = 31/8, below the repo minimum
  39/8.

So low-variance points are isolated only in the window-centre witnesses (s = 16, 17); this is a
heuristic observation, not a general fact (review E4).

### 3.2 q = 8: threshold in [14/9, 4] at solver level (partial)

- U3 is UNSAT (DRAT, W38).
- All other LP-feasible profiles with V < 4 are UNKNOWN at 20 s each: U2, the four V = 8/9
  profiles, and those at 14/9, 2, 20/9, 26/9 and 32/9 (`out/ladder_q8_scan.txt`).
- The q = 8 analogue of the q = 7 break profile, σ = 0, a = (1,7,1,0), s = 18, is UNKNOWN at 120 s
  (`out/extra_probes.txt`). At q = 7 the corresponding profile is solved in 0.0 s.
- V = 4: σ = 0, a = (2,5,2,0), s = 18 is SAT (`out/q8_V4_s0_a2-5-2-0.set`). This matches the repo
  witness minimum of 4.
- The LP relaxation removes 22 of the 58 profiles with V ≤ 4.

This memo's scan alone does not give V\*(8) > 0, since U2 was UNKNOWN. **Review (E2):** the reviewer's
independent encoding finds U2 at q = 8 UNSAT (26 s) and all four V = 8/9 profiles UNSAT (28 to 287 s);
these are solver verdicts without DRAT. With U3 (DRAT, W38), V\*(8) ∈ [14/9, 4] at solver level, i.e.
V\*(8) ∈ {14/9, 2, 20/9, 26/9, 32/9, 4}. The reviewer's run of (1,7,1,0) was stopped after about
5 min with no verdict.

### 3.3 q = 11 (nothing decided)

- LP removes 10 of the 38 profiles with V ≤ 3 (all at the window edges). The other 28 are ILP-feasible
  (`out/agg_q11.txt`).
- σ = 0, a = (1,10,1,0) is UNKNOWN at 60 s. W38's U3 was UNKNOWN at 300 s.
- Known witness minimum: V = 57/4.

There is no decision at q = 11 at any level ≤ 3.

### 3.4 Controls q = 5, q = 9 and q = 27

- **q = 5** (review E6, reviewer run): V\*(5) = 0, with U2 (s = 12) and U3 (s = 13) both SAT. Among
  q = 5, 7, 8, 9 the threshold is 0, 2, ≥ 14/9 (solver level), 0: not monotone in q, no
  prime/composite pattern.

- **q = 9** (`out/ladder_q9.txt`): V\* = 0. U2 (s = 20) and U3 (s = 21) are both SAT. Six of the
  eight profiles with V ∈ {9/10, 8/5} are SAT. The other four LP-feasible profiles are UNKNOWN at
  12 s. The q = 9 counting model is exactly as feasible as the q = 7 one. Every q = 9 profile that
  the LP admits is also ILP-feasible.
- **q = 27**: the SAT side was not rerun (W38 found nothing in 150 s), and the counting model was
  not run in this wave. q = 27 is therefore untested here, beyond W38's negative search.

## 4. Do the UNSAT proofs reduce to mod-3 counting? (solid at this aggregated granularity; does not test W38 §2.5's exact F₃ reformulation)

**Counting model** (`scripts/aggregate.py`, `scripts/aggregate2.py`). All of the following are exact
identities in any projective plane of order q, relative to O and the profile.

- y_c = number of lines not through O whose S-points are spread over the pencil load classes as
  c = (c_k).
- For each pencil line M_i (load k_i) and each τ ∈ {0,1}: integer x_{i,τ,b} = number of points of
  M_i − O with [P ∈ S] = τ whose q off-pencil lines have load profile b. Here Σ b = q and
  Σ_j j·b_j = s + qτ − k_i. **This is the per-point identity. With integrality it contains every
  per-point congruence mod 3**: b_2 + 2b_3 ≡ s + qτ − k_i − q (mod 3), with loads 1 ≡ 4.
- z_{i,j} = number of load-j off-pencil lines meeting M_i in an S-point. Since every off-pencil line
  meets M_i exactly once, Σ_b b_j·x_{i,1,b} = z_{i,j} and Σ_b b_j·x_{i,0,b} = Y_j − z_{i,j}. This
  gives W38 §2.4 line by line: Σ_{P∈M_i−O} δ(P) = #off-pencil defect lines.
- Class-level pair counts: two points on distinct pencil lines span exactly one off-pencil line.
  This is the second-moment information, aggregated over pencil classes (not all pair counts).

Integer solutions are re-verified in exact integer arithmetic.

**Results.**
- q = 7: of the 78 profiles with V ≤ 39/8, the LP excludes 28, all at the window edges
  (s ≤ 12 or s ≥ 20). Every LP-feasible profile is ILP-feasible (50/50). In particular, **all 16
  profiles that need SAT for UNSAT (V < 2) have exact integer counting solutions.** An explicit
  example for U3 at q = 7: t = (21,7,7,14) off the pencil, i.e. 2q = 14 off-pencil defects with
  d2 = d3 = 7, 3·t4 = q² − d3 = 42, and integer per-point profiles on all 8 pencil lines
  (`python3 scripts/aggregate2.py 7 1 0,0,8,0 show`).
- q = 8: 36/36 ILP-feasible. q = 9: 12/12. q = 11: 28/28.

**Consequences.**
- (a) The UNSAT verdicts at q = 7 (U3, U2, and all 14 profiles with 0 < V < 2) are **not** implied by
  per-point identities (hence all per-point mod-3 congruences), per-pencil-line incidence counts and
  class-level pair counts, with integrality. This does not cover W38 §2.5's exact, incidence-level F₃
  reformulation, which is untested. A proof must use incidence structure beyond these
  type-aggregated counts. Examples are configurations relative to two or more points, or the actual
  coordinates.
- (b) The counting model cannot separate q = 7 (U3 and U2 UNSAT) from q = 9 (both SAT), and it
  cannot separate q = 4, 5 (U3 SAT, W38) from q = 7. So any "mod-3" proof would need extra,
  q-dependent input of higher order.
- (c) Integrality never mattered here: LP-feasible always implied ILP-feasible, over 126 profiles.
  The only effective counting obstruction is the real (LP) one, and it acts only at the window
  edges. At the centre of the window (s ≈ 2q+2, 2q+3), counting is silent at every level tested.

**Label.**
- Solid: the ILP solutions exist (exact recheck) and the DRAT certificates are verified.
- Heuristic: the extrapolation that no counting of bounded order separates these cases. Only orders
  1 and 2, aggregated over pencil classes, were tested.
- Not tested: W38 §2.5's exact F₃ reformulation (incidence level); counting relative to two points (for example U-profiles at O plus the profile at a
  second point), and Sherali–Adams lifts.

## 5. Interpretation for Erdős #1159

- The ladder breaks at the very first level where it can break with a "spread" defect, V = 2. The
  window-centre realising sets (s = 16, 17) have a single low-variance point, so there
  pencil-uniformity does not propagate (agrees with W38 §6). This is not general: the s = 12 witness
  has 9 points with V = 2 and the s = 13 witness has 8 points with V = 31/8 (review E4). A restricted theorem "no point with V ≤ v" would be false already for v = 2 at
  q = 7. For q = 8 it is false for v = 4. For q = 5 and q = 9 it is false for v = 0.
- Hence the restricted shape (V_O ≤ v at some O) cannot carry a NO proof. Even if it could be proved
  for v < 2 at all primes, the general (1..4)-set (e.g. q = 7, 8, 11 witnesses with min V = 39/8,
  4, 57/4) is outside it. Nothing here uses primality. The q = 7 / q = 9 contrast is the only
  q-arithmetic signal, and the counting model does not see it.

## 6. Labels

- **Solid**:
  - The profile enumeration and window.
  - The symmetry-breaking argument.
  - q = 7: V\* = 2 (16 DRAT-verified UNSAT, 8 LP-infeasible, 4 checked SAT models at V = 2; three
    of the LP exclusions are HiGHS-only, confirmed by the reviewer's SAT run, uncertified).
  - q = 8: U3 UNSAT (W38) and a V = 4 SAT witness.
  - q = 9: U2 and U3 SAT.
  - The counting-model feasibility (exact integer rechecks) and LP-infeasibilities. The
    LP-infeasibilities are HiGHS verdicts, not independently certified. Three LP-only exclusions
    (1;(0,6,2,0);11, 0;(5,3,0,0);11, 1;(0,5,3,0);12) are confirmed UNSAT by the reviewer's independent
    SAT encoding but have no DRAT certificate.
- **Heuristic**: "q = 8 instances away from U3 are hard for CDCL"; "low-variance points are
  isolated" holds only for the window-centre witnesses (false for the s = 12 and s = 13 witnesses).
- **Refuted**:
  - W38's heuristic that the q = 7, 8 U3 obstruction is mod-3 counting, only at the aggregated level
    (per-point identities, per-pencil-line incidence counts, class-level pair counts); W38 §2.5's
    exact F₃ reformulation is untested.
  - The idea that a variance ladder gives an intermediate-scale lemma: the threshold at q = 7 is
    V = 2.
- **Open**:
  - V\*(8) ∈ [14/9, 4] at solver level (U2 and the V = 8/9 UNSATs are uncertified).
  - Any level at q = 11.
  - Two-point counting models.

Novelty: the variance ladder (listed as an untried variant in W38-pencil-uniform-c4), the q = 7
threshold V\* = 2, and the counting-model feasibility results were not found in the repo or in the
literature read. Repeats: U2 = W34-c1 shape B0 (UNSAT at p = 7, SAT at q = 5, 9 there); the σ = 1
V = 7/8 profiles (0,1,7,0), (0,0,7,1) at q = 7 = W38 U3m1. Cross-link: σ = 0, a = (0,7,1,0) and
(0,6,2,0) UNSAT here partly decide W34-c1's untried "Ble2 at p = 7". The counting identities
themselves are standard double counting.

## 7. Files

- `scripts/plane.py`: copied from W38. `scripts/profiles.py`: profiles and window.
  `scripts/ladder_cnf.py`: CNF builder. `scripts/ladder_run.py`: runner (DRAT, checks; env DRAT,
  SKIP, AGG). `scripts/check.py`: independent model check.
- `scripts/aggregate.py`: class-level counting model. `scripts/aggregate2.py`: per-pencil-line
  integer model with exact recheck. `scripts/agg_ladder.py`: runs both on all profiles.
- `scripts/witness_var.py`: min V over the repo witnesses (run from the repo root).
  `scripts/analyze_set.py`: witness re-check and V histogram.
- `out/`: all verdict logs, the counting results, and the witness sets.

Compute: about 55 CPU-minutes, one core, nice 19.

## TRIED_LOG entry draft

### W43-pencil-variance-ladder — Pencil-variance ladder (SAT + DRAT) at q = 7, 8, 11; is the obstruction mod-3 counting?
- **Wave / dir:** wave 43, `2026-12-13_wave43_pencil_variance_ladder/`
- **Direction:** NO (lower bound), restricted shape; a sequel to W38-pencil-uniform-c4.
- **Method & exact parameters:**
  - Profiles a at O, with V_O = Σ_{L∋O}(n_L − μ)², enumerated inside the moment window. V = 0 is
    U3 or U2 (O ∉ S, all loads 2).
  - Per-profile CNF: exact unary line counters, PGL(2,q) plus kernel symmetry breaking.
  - CaDiCaL 3.1 + drat-trim. Independent model checks, with a fallback re-solve after one
    incomplete printed model.
  - Counting relaxation, LP and per-pencil-line ILP (per-point profiles, so every mod-3 congruence
    is included, plus per-line defect counts and pair counts), with exact integer rechecks.
  - q = 7 (V ≤ 2 complete), q = 8 (V ≤ 4, 20 s per profile), q = 9 (V ≤ 2), q = 11 (counting for
    V ≤ 3; one SAT probe). About 55 CPU-min.
- **Outcome:**
  - q = 7: V\* = 2 exactly. All 24 profiles with V < 2 are impossible (16 DRAT-verified, 8
    LP-infeasible; 3 of these are HiGHS-only, confirmed by the reviewer's SAT run, uncertified).
    V = 2 is realised by 4 profiles, including s = 16 (σ = 0, a = (1,6,1,0)) and s = 17 (σ = 1,
    a = (0,1,6,1)) at the window centre. Low-variance points are not isolated in general (s = 12:
    9 points at V = 2; s = 13: 8 points at V = 31/8).
  - q = 8: U3 UNSAT (W38). V = 4 SAT. Memo scan: everything in between UNKNOWN at 20 s. Review: U2
    and the four V = 8/9 profiles UNSAT (solver only, no DRAT), so V\*(8) ∈ [14/9, 4] at solver
    level; (1,7,1,0) undecided.
  - q = 5 (review) and q = 9: U2 and U3 SAT (V\* = 0). V\* is not monotone in q.
  - Repeats: U2 = W34-c1 B0; σ = 1 V = 7/8 profiles = W38 U3m1.
  - q = 11: undecided.
  - Mod-3: every q = 7 profile that needs SAT is ILP-feasible in the counting model. Across q = 7,
    8, 9, 11, integrality never cuts beyond the LP (126 profiles), and the LP acts only at window
    edges. So the q = 7 obstruction is not explained by aggregated mod-3/pair counting (class-level
    pair counts only); W38 §2.5's exact F₃ reformulation is untested.
  - Nothing uses primality. ROUTE TO PROOF: no.
- **Why it stopped:**
  - The ladder breaks at V = 2 at q = 7 (at the window centre; V\*(5) = V\*(9) = 0), so a "some point
    has low pencil variance" lemma cannot reach general (1..4)-sets.
  - The UNSAT proofs are not counting proofs.
  - q = 8 and q = 11 do not close in budget.
- **Untried variants:**
  - W38 §2.5's exact F₃ reformulation at incidence level, on the q = 7 UNSAT profiles vs q = 9.
  - Two-point counting models (profiles at O and at a second point, or along a line), or
    Sherali–Adams level 2, to see which order of counting first explains q = 7 U3/U2 UNSAT.
  - Decide V\*(8), starting with (1,7,1,0), U2 and the V = 8/9 profiles, with longer runs or
    cube-and-conquer on the pencil.
  - The minimum over all points of max-variance (a "min-max" ladder) instead of the min.
  - The U2 case at q = 11, 13 (U3 and U2 at 13 are excluded by c(PG(2,13)) = 5).
