# Wave 38: falsifier test of the "structure" picture in characteristic 3 (cap-4 sets in PG(2,27), PG(2,81))

Lens: are cap-4 blocking sets in characteristic 3 always "structured" (covered by boundedly many algebraic or
additive pieces), or do random-like ones exist? A random-like cap-4 set at q = 27 or 81 would show that structure
is not what makes prime powers special, and would demote every inverse-theorem architecture (W33-synthesis §3,
ranked attack 1, whose falsifier this is).

Notation: a cap-4 set is a blocking set S with 1 ≤ |S ∩ L| ≤ 4 for every line L; t_i is the number of lines of
load i; s = |S|. Labels: SOLID (proved or exactly computed), DATA (computed, with stated limits), HEURISTIC.
Compute: one core, nice 19, about 46 CPU-minutes in all.

Status: research memo, reviewed (review.md); DATA / negative entry, inconclusive: no random-like cap-4 set found at q = 27 or 81, but only group-invariant sets were searchable, the hits are the two-graph construction or a punctured same-chart variant, and nothing transfers to primes p > C. Review edits 1–8 applied (counts corrected to the records).

## 1. Summary

- No falsifier found. Every cap-4 set found is built from two additive graphs (corrected in review; T_max is a
  PΓL(3,q)-invariant, since semilinear maps send F_3-sublines to F_3-sublines):
  - q = 27, class A (30 of the 68 distinct 54-sets): T_max = 234, consistent with the Bruen–Fisher two-graph
    construction (equivalence not checked);
  - q = 27, class B (38 of 68): T_max = 208, so **provably inequivalent** to the construction; it is the two additive
    graphs in one chart with their common affine point deleted and a second ideal point added (verified on 38/38);
  - q = 27, 55-sets (62): the construction plus a second ideal point;
  - q = 81: both hits (162 points) have T_max = 2080 = 2·80·39/3 < 2160, i.e. the punctured variant, not the
    construction (decomposition not run at q = 81; the count is consistent with it).
  The 130 + 2 sets are a lower bound on the invariant sets of the groups tried (enumeration capped at `maxenum`),
  not a census.
- Limits: unconstrained search does not work at this budget. Plain local search and the full CP-SAT model both
  fail even at q = 16, where cap-4 sets exist. So every hit comes from a group-invariant model, and the result is
  evidence about H-invariant sets for the groups tried, not about all cap-4 sets.
- Sizes found at q = 27: only 54 and 55, inside the window [44, 69]. Nothing in [44, 53]: the random-group models
  with window inside [44,53] gave 6 UNSAT and 8 UNKNOWN, and the re-solves of the hit groups on [44,53] gave 10 UNSAT
  (res27) and 4 UNSAT (dsym27); none certified. Nothing found in [56, 69], but the enumeration there was capped
  (no exhaustion).
- Structure detectors, found sets against random sets of the same size:
  - pencil concentration κ: 26/28 against 13–17/28;
  - F_3-direction concentration ρ: 0.235–0.265 against 0.060–0.088 (q = 81: 0.245–0.255 against 0.020);
  - affine F_3-subspaces of dimension ≥ 2 cover 52–53 of 54 points against 0;
  - 2-cubic cover: 0.98–1.00 against 0.59–0.67.
- Reading (HEURISTIC): the data support the structure picture in characteristic 3 only weakly, because of the
  symmetry bias. They cannot test the architecture where it matters (p > C). That repeats W33's vacuity point.
  ROUTE TO PROOF: no.

## 2. Setting (SOLID)

**Window.** For a cap-4 set, Σ_L (x_L − 1)(4 − x_L) ≥ 0. With the moment identities Σ x_L = s(q+1) and
Σ x_L² = s(q+s), this becomes s² − (4q+5)s + 4N ≤ 0. Explicitly:
- q = 27 (N = 757): −s² + 113s − 3028 ≥ 0, so 44 ≤ s ≤ 69.
- q = 81 (N = 6643): −s² + 329s − 26572 ≥ 0, so 143 ≤ s ≤ 186.
The task's "s = 44" is the lower end of the q = 27 window. The window centre is about 56 (q = 27) and 165
(q = 81). The two-graph sets (s = 2q) sit slightly below the centre.

**Line type is one free parameter.** The unknowns t1..t4 satisfy three linear equations (Σt = N and the two
moments), so for fixed s the line type has one degree of freedom. All 68 distinct 54-sets found have the same
type (t1, t2, t3, t4) = (470, 27, 52, 208). All 62 distinct 55-sets have (468, 3, 78, 208).

**F_3-direction of a collinear triple (char 3; elementary, SOLID).**
- Three points a, b, c on a line m lie on a unique Baer-type subline PG(1,3) ⊂ m. Its 4th point d(a,b,c) is the
  harmonic conjugate of any one of them with respect to the other two (in characteristic 3, harmonic =
  equianharmonic, so the 4th point is symmetric in a, b, c).
- Fix a line ℓ∞ and the affine chart AG(2,q) = F_3^{2r} with ℓ∞ at infinity. Then {a, b, c} is an affine F_3-line
  (a + b + c = 0) exactly when d(a,b,c) ∈ ℓ∞.
- Hence T(ℓ) := #{collinear triples of S with d ∈ ℓ} counts the F_3-lines of S in the chart ℓ plus the
  C(|S∩ℓ|,3) ≤ 4 triples lying inside ℓ (nit from review), and
  ρ(S) := max_ℓ T(ℓ)/τ, with τ the number of collinear triples of S, is a chart-free additive statistic.
- Exact check on the two-graph sets: each graph {(x, x³)} is an F_3-subspace of dimension r. It has
  3^r(3^r − 1)/6 F_3-lines: 117 at q = 27 and 1080 at q = 81. The computed T_max is 234 = 2·117 and
  2160 = 2·1080, as predicted.
- For a random set, d is spread over the plane and ρ ≈ (q+1)/N plus fluctuation: about 1/q.
- ρ is the characteristic-3 specialisation (a+b+c = 0) of the chart-maximised additive count. Its nearest repo
  relatives are W30-sumproduct (E₊ maximised over all charts, harmonic 4-tuples; "char-3 sections are F₃-sublines"
  was refuted there for the two-graph set, 0/208) and W32 / Prop. K (level sets H_m). This exact form was not found
  in the repo / literature read. It is a detector, not a theorem about cap-4 sets.

## 3. Search (DATA)

All scripts are in `scripts/`, all outputs in `out/`, and the sets are in `sets/` (point indices in the
`scripts/pg3.py` order). GF(27) is built from x³ + 2x + 1 and GF(81) from x⁴ + x + 2.

**3.1 Unconstrained local search** (`ls.c`: tabu plus breakout weights on violated lines, no size constraint).
Calibration, then the targets (the q = 9, 11, 16 calibration runs and the full CP-SAT runs below are **unlogged**:
`out/` holds only `ls27.txt`):

| q | cap-4 sets exist? | result |
|---|---|---|
| 9 | yes | hits in 0.1 s (s = 18, 20, 22) |
| 11 | yes | hits in < 0.3 s (s = 21 only; the q = 11 window is [17,32], so 21 is not its bottom; the repo calls the p = 11 21-set "likely Klein", not checked here) |
| 16 | yes (repo PG16_c4, 39 points) | nothing in 45 s, 6.5·10⁷ moves (1–5 violated lines left) |
| 27 | yes | nothing in 60 s, 3.8·10⁷ moves (1 violated line left) |

Full CP-SAT model, 1 worker (unlogged):
- q = 16, s ∈ [30, 60]: UNKNOWN after 40 s.
- q = 27, s ∈ [44, 69]: UNKNOWN after 60 s.

This agrees with W29-violcost: the local-search floor is algorithmic. An unconstrained census at q = 27 is out
of reach at this budget, so the falsifier cannot be tested without symmetry.

**3.2 Group-invariant CP-SAT** (`symsat.py`, `symsat2.py`, `resolve.py`).
- Model: H = ⟨g⟩ with g : x ↦ M x^{3^e} for a random M ∈ GL(3,q) and e ∈ {0,1,2}. At q = 81 a power of g is taken
  to reach a prescribed order. Variables are H-orbits of points; there is one constraint 1 ≤ load ≤ 4 per H-orbit
  of lines, and a size window. One CP-SAT worker, 5–40 s per model.
- q = 27: 70 random-group models (sym27.json + sym27b.json = 58 + 12; corrected in review from 73) of orders 3, 4,
  6, 7, 8, 9, 12, 13, 14, 18, 26, 39 (some sampled more than once). Of these, 10 SAT, 37 UNSAT, 23 UNKNOWN (corrected
  from 11/38/24), in windows [44,69], [44,50], [44,53], [51,60], [56,69], [61,69].
  - Every SAT model had s = 54. The group orders were 12 (twisted Frobenius, e = 1; five models), 13 (three) and 26
    (two), tori for 13 and 26. (An earlier "order 6" is not in any record and was dropped.)
  - For each SAT group, re-solving with nogood enumeration in [44,53] / [55,69] / {54} gave: [44,53] UNSAT for
    every such group. In [55,69] the enumeration is capped at maxenum = 6 (3 for the diagonal groups), and the logs
    show 6 (res27) or 3 (dsym27) SAT lines per window and no terminal UNSAT: **no exhaustion** (corrected in review
    from "only s = 55, then UNSAT"). Diagonal groups diag(a, a^Q, 1), Q ∈ {3,9}, of orders 13 and 26 behave the
    same way on [44,53].
  - Small window [44,53]: no hit in any model. Counting rule: random-group models whose window lies inside
    [44,53]: 6 UNSAT, 8 UNKNOWN; re-solves of the hit groups on [44,53]: 10 UNSAT (res27) and 4 UNSAT (dsym27). Order-3 groups (unipotent, 253 orbits)
    were all UNKNOWN at 40 s.
- q = 81: 14 random groups of orders 20, 24, 40, 73, 80, 82, 91 in [143,186]: 11 UNSAT, 3 UNKNOWN, no hit.
  Diagonal groups diag(a, a^Q, 1), Q ∈ {3,9}, of orders 16, 20, 40:
  - order 40, Q = 3: two sets of size 162;
  - Q = 9 (orders 16, 20, 40): UNSAT;
  - Q = 3, orders 16 and 20: UNKNOWN.
- Distinct sets found: 130 at q = 27 (68 of size 54, 62 of size 55) and 2 at q = 81 (162). These are lower bounds,
  since the enumeration was capped. All were checked by
  an assert in the search code (loads in [1,4], blocking). No CP-SAT UNSAT is certified, and every verdict
  concerns H-invariant sets only.
- Every 55-set has exactly 3 non-essential points (points on no tangent line). Deleting one of them gives a set of
  line type (470, 27, 52, 208): the 55-sets are 54-sets plus a point (`out/types27.txt`). Sharpened in review: in
  all 62 sets, deleting one specific point (the common affine point) gives class B (T_max 208), and deleting either
  of the other two (the ideal points) gives class A (234); each 55-set is the construction plus a second ideal point.

## 4. Structure detectors (DATA; `analyze.py`, `subsp.py`, `run_analyze.py`)

Detectors:
- κ: as in W33.
- ρ: §2.
- adim, cov2: in the 3 charts with largest T, the maximal dimension (capped at 3) of an affine F_3-subspace
  contained in S, and the number of points of S on some contained F_3-subspace of dimension ≥ 2. This detects
  graphs y = x^Q for every power Q of 3 and all additive pieces, including degree-9 graphs at q = 81.
- conic, cubic: the richest conic and cubic found by sampling pencils through 4 and 8 points of S (1500 samples
  at q = 27, 600 at q = 81).
- cov2cub: the share of S covered by 2 greedily chosen cubics.

Random controls use the same code and budget. Columns are κ on/off S, τ, T_max, ρ, adim, cov2, conic, cubic and
cov2cub.

q = 27 (`out/an27.txt`, 30 sampled distinct sets plus the construction, 3 random sets per size):

| set | s | κ on/off | τ | T_max | ρ | adim | cov2 | conic | cubic | cov2cub |
|---|---|---|---|---|---|---|---|---|---|---|
| two-graph (constructed) | 54 | 26/26 | 884 | 234 | 0.265 | 3 | 53 | 12 | 28 | 1.000 |
| found 54-sets, class A (8 sampled) | 54 | 26/26 | 884 | 234 | 0.265 | 3 | 53 | 10–12 | 27–28 | 0.98–1.00 |
| found 54-sets, class B (7 sampled) | 54 | 26/26 | 884 | 208 | 0.235 | 2 | 52 | 10–12 | 27 | 0.98–1.00 |
| found 55-sets (15 sampled) | 55 | 26/18 | 910 | 234 | 0.257 | 3 | 53 | 10–12 | 28 | 0.98–1.00 |
| random, s = 54 | 54 | 13–15/16 | 829–899 | 50–79 | 0.060–0.088 | 1 | 0 | 12–15 | 17–21 | 0.59–0.67 |
| random, s = 55 | 55 | 13–16/16–17 | 882–940 | 58–81 | 0.066–0.086 | 1 | 0 | 13–15 | 18–20 | 0.60–0.66 |

q = 81 (`out/an81.txt`):

| set | s | κ on/off | τ | T_max | ρ | adim | cov2 | conic | cubic | cov2cub |
|---|---|---|---|---|---|---|---|---|---|---|
| two-graph (constructed) | 162 | 80/80 | 8480 | 2160 | 0.255 | ≥3 | 161 | 12 | 82 | 1.000 |
| found (2 sets) | 162 | 80/80 | 8480 | 2080 | 0.245 | ≥3 | 160 | 12 | 81 | 0.994 |
| random | 162 | 34/37 | 8377 | 170 | 0.020 | 1 | 0 | 15 | 19 | 0.222 |

- Class B has T_max = 208 and adim 2 in the 3 best charts, but is still covered by 2 cubics. Verified decomposition
  (review, all 38 class-B sets): the unique top line ℓ has |S∩ℓ| = 2; each of the 52 affine points lies on exactly
  12 F_3-lines of S; the F_3-line graph has two components of 26 points, and each component plus one common point m
  is a 27-point affine F_3-subspace (dimension 3). So class B = (G1 ∪ G2) ∖ {G1 ∩ G2} ∪ {two points of ℓ}: the two
  additive graphs in the same chart, punctured at their common point, plus a second ideal point; T = 2·26·12/3 = 208.
  Since T_max is a PΓL(3,q)-invariant, class B is not equivalent to the construction. (The earlier reading "two
  cuspidal-cubic graphs with different F_3-charts" was wrong and is withdrawn.)
- Conics separate nothing: random sets have equally rich conics.
- Prime reference: W33-synthesis measured the same κ and 2-cubic shares on prime witnesses. Free witnesses
  (caps 5–9, p = 23..151) are at random level: κ never more than 3 above the control, 2-cubic share 0.07–0.52
  against random 0.11–0.43. Not recomputed here.

## 5. What this says

- (DATA) Within the searchable class (H-invariant sets for 84 random cyclic semilinear group models of orders 3..91 plus 10 diagonal ones),
  every cap-4 set found in PG(2,27) and PG(2,81) is the two-graph construction (class A, consistent), its punctured
  same-chart variant (class B; both q = 81 hits), or the construction plus an ideal point, with a single pair of line
  types at q = 27. There is no
  random-like cap-4 set with κ at random level, no rich cubic, and no additive piece. The specific W33 falsifier
  (κ at random level, no cubic carrying ≥ 40 % of S, no bounded additive covering) did not occur.
- (HEURISTIC) Bias: the groups that produce hits (tori of order 13/26, twisted Frobenius of order 12,
  diag(a, a³, 1) of order 40) embed in the stabiliser of their own hit, but that is tautological (review): a group
  lies in the stabiliser of its own invariant set by construction. The informative statistic, the share of sampled
  groups that embed in some two-graph-family stabiliser, was not computed. The general point stands only as a
  caution: invariant search may favour highly symmetric families. Order-3 and order-4 groups, the least biased, gave only UNKNOWN. So the data
  cannot exclude random-like cap-4 sets with trivial or tiny stabiliser. The calibration at q = 16 (no
  unconstrained hit where cap-4 sets exist) shows that a negative from unconstrained search would also carry no
  weight.
- (HEURISTIC) Conjecture R27 (stated for the record, not new in substance: it is the characteristic-3 rigidity
  behind W33-type1n and W25-nondesarguesian): every cap-4 blocking set of PG(2,27) has s ≥ 54 and contains two
  26-point punctured additive graphs (this definition covers both class A and class B). Evidence: §3 only. A proof or refutation needs an exhaustive or certified search on [44, 53],
  far beyond this budget (compare W31-q17cost).
- Consequence for the architecture:
  - Support for "structure in fixed characteristic" is weak but consistent. Nothing demotes the inverse-theorem
    architecture.
  - The test cannot promote it either. In characteristic 3 the cap 4 exceeds p, so the additive structure is
    allowed by the W33-type1n mechanism (a line with ≥ p points is invisible only for C < p, and here C = 4 > 3).
  - At primes p > C the statement S* stays equivalent to NO_C (W33 vacuity). A "rigid in char 3" result
    transfers nothing to the prime centre window.
- No step here uses the primality of p at |S| ≈ 2p..Cp.

ROUTE TO PROOF: no. Characteristic-3 rigidity, even if true, holds where C > p, so the additive mechanism is
allowed there. It says nothing at primes p > C, where the needed inverse step is equivalent to NO.

## 6. Files

- `scripts/pg3.py`: GF(p^r) and PG(2,q) tables, semilinear maps, orbits.
- `scripts/known.py`: the two-graph sets (`sets/known.json`).
- `scripts/ls.c`, `scripts/dump.py`: unconstrained local search. Incidence files are regenerated by dump.py, not
  stored.
- `scripts/fullsat.py`: full CP-SAT model.
- `scripts/symsat.py`, `scripts/symsat2.py`, `scripts/resolve.py`: group-invariant CP-SAT, window re-solve and
  enumeration.
- `scripts/analyze.py`, `scripts/subsp.py`, `scripts/run_analyze.py`: the detectors.
- `out/*.txt`, `out/*.json`: logs and raw records.
- `sets/q27_found.json`, `sets/q81_found.json`: the 130 + 2 distinct sets.

## 7. TRIED_LOG entry draft

### W38-fixedchar-falsifier — Falsifier test of the structure picture in char 3: cap-4 search in PG(2,27), PG(2,81) plus structure detectors
- **Wave / dir:** wave 38, `2026-12-12_wave38_fixedchar_falsifier/` (memo.md; scripts/pg3.py, known.py, ls.c,
  dump.py, fullsat.py, symsat.py, symsat2.py, resolve.py, analyze.py, subsp.py, run_analyze.py; out/, sets/)
- **Direction:** NO-architecture test (W33-synthesis ranked attack 1 falsifier), data
- **Method & exact parameters:**
  - Window by Σ(x−1)(4−x) ≥ 0: [44,69] at q = 27, [143,186] at q = 81.
  - Unconstrained tabu/breakout LS: calibrated at q = 9, 11, 16 (unlogged); 60 s at q = 27.
  - Full CP-SAT: q = 16 (40 s), q = 27 (60 s) (unlogged).
  - Group-invariant CP-SAT, 1 worker, 5–40 s per model: 70 random cyclic semilinear groups at q = 27 (orders
    3..39), 14 at q = 81 (orders 20..91), and diagonal diag(a, a^Q, 1) groups. Window slices, plus nogood
    enumeration for the groups that gave hits.
  - Detectors with same-size random controls:
    - pencil concentration κ;
    - F_3-direction concentration ρ, chart-free: the 4th point of the PG(1,3)-subline of each collinear triple;
    - affine F_3-subspace dimension and coverage in the 3 best charts;
    - richest conic and cubic by pencil sampling, and 2-cubic cover share.
  - About 46 CPU-min.
- **Outcome:**
  - Unconstrained LS and full CP-SAT find nothing at q = 16 (where cap-4 sets exist) or 27. The falsifier is
    untestable without symmetry at this budget.
  - Invariant search (random groups: 70 models, 10 SAT / 37 UNSAT / 23 UNKNOWN; SAT orders 12, 13, 26): at least
    130 distinct cap-4 sets at q = 27 (68 of size 54 with type (470,27,52,208), 62 of size 55 = construction plus an
    ideal point; enumeration capped, so a lower bound) and 2 at q = 81 (size 162). All are built from two additive
    graphs:
    - κ 26/28 (80/82 at q = 81) against random 13–17/28 (34–37/82);
    - ρ 0.235–0.265 against 0.06–0.09 (0.245 against 0.020 at q = 81); T_max = 2·117 and 2·1080 exactly on the
      construction;
    - F_3-subspaces of dimension ≥ 2 cover 52–53/54 (160–161/162) against 0;
    - 2-cubic share 0.98–1.00 against 0.59–0.67 (0.22 at q = 81).
  - Two classes at s = 54 by the PΓL-invariant T_max: class A (234, 30 sets, consistent with the construction) and
    class B (208, 38 sets, provably inequivalent: the two graphs in one chart punctured at their common point plus a
    second ideal point, verified 38/38). Both q = 81 hits have T_max 2080: the punctured variant, not the construction.
    The headline "everything is two-graph type" is therefore only partly right as first worded.
  - No hit in [44,53] (random models inside the window: 6 UNSAT, 8 UNKNOWN; hit-group re-solves: 10 + 4 UNSAT).
    No hit found in [56,69], but enumeration was capped (no exhaustion). No hit at q = 81 outside diag(a, a³, 1) of
    order 40.
  - All verdicts are uncertified and concern invariant sets only.
  - The ρ/subline detector in this exact form is not found in the repo / literature read; it is the char-3
    specialisation of the chart-maximised additive count of W30-sumproduct (nearest relatives W30-sumproduct, W32 / Prop. K).
  - The test is indecisive: only invariant sets were searchable.
  - ROUTE TO PROOF: no.
- **Why it stopped:**
  - No random-like cap-4 set in char 3, but the search is biased towards stabilisers of the two-graph family, and
    unbiased search fails even at q = 16.
  - Even a proof of char-3 rigidity (Conjecture R27: s ≥ 54 and two 26-point punctured additive graphs) sits where C > p, so it says
    nothing at primes p > C, where S* is equivalent to NO_C (W33).
- **Untried variants:**
  - DRAT-certified or cube-and-conquer decision of cap 4 at q = 27 on [44,53].
  - Order-2 groups (homologies, about 380 orbits) and order-3 groups with longer limits.
  - The same detectors on cap-5 sets in PG(2,81) and PG(2,25), and cap-5/6 sets in PG(2,2^r), where C > p as well.
  - Explicit equivalence of class A to the construction; stabiliser computation for classes A and B; share of
    sampled groups embedding in a two-graph-family stabiliser.
  - The ρ statistic at primes, using a PG(1,p)-subline analogue (the whole line, so no content; recorded as a
    dead variant).
