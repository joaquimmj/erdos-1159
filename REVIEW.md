# Hostile review of ENCODING.md and src/gen_cube.py (2026-11-30)

Goal: find a hole in the reduction "c(PG(2,13)) = 4 ⇔ one of the 37 (k, s) CNFs is SAT".
Each step below: what was checked, how, verdict. "Checked mechanically" = by a script written for this review,
not reusing the code under review (scripts kept outside the repo; re-runnable from the descriptions).

## §1 Count identities — OK
Standard double counts (incidences; ordered pairs of distinct points of S, each pair on exactly one line). t0 = 0 because
S is blocking, so the sums run over i = 1..4 only.

## §2 Quadratic bound — OK, attribution to fix
Σ(i−1)(C−i)t_i ≥ 0 expands to s² − (C(p+1)+1)s + C·N ≤ 0. For p = 13, C = 4: s² − 57s + 732 ≤ 0, roots
(57 ± √321)/2 ≈ 19.54, 37.46, so 20 ≤ s ≤ 37. Re-derived by hand and confirmed by enumeration (below).
**Fix:** the C = 3 non-existence for q ≥ 5 is classical: Bruen–Fisher 1974 Thm 6(iv), also Béres–Illés 1993
(as cited by pw/erdosproblemaday-verification). "Our own derivation" should become "re-derived here; classical".

## §3 Minimality — OK
A cap-4 blocking set contains an inclusion-minimal blocking subset, which is still cap-4. In a minimal blocking set
each point has a tangent. The only size information used afterwards (20 ≤ s ≤ 37) comes from §2, which holds for
*every* cap-4 blocking set, minimal or not, so passing to a smaller subset loses nothing. (pw's warning
"minimality-WLOG is sound only with upper size bounds" does not bite: the lower bound 20 is the §2 bound itself.)

## §4 t4 ≥ 29 — OK, checked mechanically
Independent enumeration of all non-negative integer (t1..t4) satisfying §1 for every s: solutions exist exactly for
s ∈ [20, 37], and the minimum t4 over all of them is 29. Σ_P f(P) = 4t4 (each 4-secant counted at its 4 points), so
k = max f ≥ ⌈4·29/37⌉ ≥ 4, and the case filter 4t4 ≤ ks then forces k ≥ 6 in every surviving case.

## §5 Normalisation — OK, each map re-checked by hand
1. PGL(3,p) is flag-transitive. ✓
2. The flag stabiliser of (P0, L0) acts on the p lines through P0 other than L0 as AGL(1,p): transitive. ✓
3. (x,y,z) ↦ (x,y,z+ax) fixes x and y, hence every line ax+by = 0 through P0, and L0 pointwise; Q1 ≠ P0 on
   L1 = {y = 0} has the form (1,0,b), sent to (1,0,0) with a = −b. ✓
4. M1 is a tangent at Q1, so M1 ≠ L1 (a 4-secant). M1 ∌ P0 (else M1 = P0Q1 = L1), so M1 ∩ L0 = (0,1,r).
   (x,y,z) ↦ (x,y,z−ry) fixes every line through P0, fixes L1 pointwise (y = 0), keeps L0 as a set, sends (0,1,r)
   to (0,1,0); the image of M1 is the line through (1,0,0) and (0,1,0), i.e. {z = 0}. ✓
5. k ≥ 2 gives a 4-secant L2 ≠ L1 through P0, L2 ≠ L0 (tangent), so L2 = {y = μx}, μ ≠ 0. diag(1,1/μ,1) fixes
   P0, L0, L1 (pointwise up to scaling: (1,0,t) ↦ (1,0,t)), Q1, M1. ✓
6. L1 ∩ S = {P0, Q1, (1,0,t), (1,0,t')}, t, t' ≠ 0. diag(1,1,1/t) fixes P0, L0, L1, Q1, M1 = {z = 0} and
   L2 = {y = x}. ✓
The code matches: L0 = dual (1,0,0), L1 = (0,1,0), M1 = (0,0,1), L2 = (1,p−1,0) i.e. x − y = 0;
P0 = (0,0,1), Q1 = (1,0,0), R = (1,0,1) (asserted in `build`).
Empirical: `test_cube.py` passes (72/72 normalisations of the q=11 Klein set and of a q=7 set satisfy the CNF).

## §6 Constraints of a cube — OK
- Line counter. The "full equivalence" counter `CNF.counter` was checked exhaustively: for n ≤ 6 inputs and
  K ≤ 5, every input assignment, every output g_j: CNF ∧ input ∧ (g_j ≠ [Σ ≥ j]) is UNSAT and CNF ∧ input is SAT
  (1,890 CaDiCaL calls, all as expected). So g_j ⇔ (Σ ≥ j) exactly, and y_ℓ = g_4 ⇔ |ℓ ∩ S| ≥ 4, which together
  with ¬g_5 is |ℓ ∩ S| = 4. ✓
- Units P0, Q1, R ∈ S; L0 \ {P0}, M1 \ {Q1} ∉ S; y_L1 = y_L2 = 1: exactly §5. ✓
- Exactly k 4-secants through P0: definition of the case. ✓
- x_P ⇒ f(P) ≤ k for P ≠ P0: k is the maximum. ✓
- x_P ⇒ f(P) ≥ s − 1 − 2p: P has a tangent (minimality); of the other p lines through P, j carry 3 further points
  and the rest ≤ 2, so s − 1 ≤ 3j + 2(p − j). ✓ (Not imposed on P0, which is weaker, hence still sound.)
- |S| = s, t4 ∈ [t4min, t4max] restricted by 4t4 ≤ ks: valid consequences of §1 and of k = max f. ✓
- Case filter 1 + 3k ≤ s ≤ 1 + 3k + 2(p − k): P0 has k lines with 3 further points, one tangent, p − k lines
  with ≤ 2 further points. ✓
- Exhaustiveness: every minimal cap-4 set lands in (k, s) = (max f, |S|), which passes all filters by construction.
  Independent re-enumeration gives the same 37 cases as `results/cases_q13_cap4.txt` (k = 6..12). ✓

## §7 Comparison with pw — wording only
Correct as a statement about *our* normal form: P0 maximising f lies on k ≥ 6 four-secants, so its two largest
further-point counts are (3,3). It does **not** say pw's cubes (2,2), (3,2) are UNSAT in *their* normalisation, which
picks P0 differently. Suggested rewording: "our 37 cases refine the situation of pw's cube (3,3); the facts that
pw's (2,2) and (3,2) are not needed follow from choosing P0 with maximal f, not from any verdict on those cubes."

## Not covered by this review
- Completeness of the solver (that's the DRAT proofs' job) and correctness of drat-trim itself.
- Any risk that `plane(p)` mislabels points/lines: it is the same code as `verify.py` (independent copy) and every
  SAT model is re-checked by `verify.py`, so a labelling bug would show up as a failed verify, not a false UNSAT —
  **except** for UNSAT answers. Mitigation: the cross-check of §"Calibration" below (same verdicts as quantavane's
  independent encoding on q = 5, 7, 11) and the 72/72 acceptance test.

## test_cube.py — weaker than its docstring says
- The `break` after the `for L0 in tang[:1]` loop leaves the `for P0 in S` loop after the first P0: the "72/72" are all
  (L1, L2, Q1, R) choices for ONE P0, ONE tangent L0 and the first tangent M1 at each Q1 — not "all admissible choices".
  Not a hole in the proof (the WLOG argument is mathematical), but the README wording ("all 72 normalisations") should say so.
- `test_q13_reject` feeds the un-normalised cap-5 set to the first cube; it fails the P0/Q1/R units anyway, so the test
  shows little. A meaningful negative test would normalise the set first.
- `satisfied()` is a correct model check (with all x fixed, unit propagation determines every counter variable).

## Calibration and cross-checks (task 1, 1b, 1c), local, 4 cores, 2026-11-30
Solvers built from source: kissat 8af8e56, CaDiCaL e4d9bd9, drat-trim 2e3b2dc.

| instance | solver | verdict | time | check |
|---|---|---|---|---|
| gen_cnf 5 3 | kissat / cadical | UNSAT / UNSAT | 0.6 s / 0.2 s | drat-trim s VERIFIED (both) |
| gen_cnf 7 3 | kissat / cadical | UNSAT / UNSAT | 105 s / 219 s | drat-trim s VERIFIED (both) |
| gen_cnf 11 4 --flag --minsize 18 | kissat | SAT | 16 s | verify.py OK, 21 points, spectrum 84/0/28/21 |
| gen_cube 7 4 16 | kissat | SAT | 0.1 s | verify.py OK |
| **gen_cube 11 4 21 (Klein case)** | kissat | **no verdict** | 1,711 s | — |
| **gen_cube 11 4 21 (Klein case)** | cadical | **no verdict** | 7,000 s | — |
| same + 21 unit clauses (one normalised Klein image) | cadical | SAT | 0.1 s | verify.py OK |
| same + 7 unit clauses (points of L1 ∪ L2 only) | cadical | SAT | 1,370 s | verify.py OK |
| gen_cube 11 5 18, 4 19, 5 19 (task 1b) | cadical | no verdict | 7,000 s each | — |
| gen_cube 11 5 17, 5 18, 4 19 (task 1b) | kissat | no verdict (stopped) | 16–24 min | — |

Cross-check against quantavane's independent encoding (cnf1159.py, Singer labelling, no symmetry breaking), CaDiCaL:
same verdicts on q=5 C=3 (UNSAT), q=7 C=3 (UNSAT), q=5, 7, 11 C=4 (SAT).
Counter equivalence: 1,890 SAT checks, all as expected. Case table: independent recount = results/cases_q13_cap4.txt.

**Reading.** Everything that should be UNSAT is, with verified proofs; every SAT model passes verify.py; the cube CNF
does accept Klein's set (unit test and solver with hints). But the cube CNFs are much *harder* for CDCL than the
plain encoding: the known-SAT Klein cube at q=11 gets no verdict in 2 h, while plain `gen_cnf 11 4 --flag` is solved
in 16 s. The q=13 cubes are larger. Expect no verdict at 4.5 h on GitHub runners unless the encoding is changed
(likely suspects: the k+1-wide counters on every point's p+1 lines, and the global t4 / |S| counters).

### Encoding variants on the Klein case q=11 (4,21), 900 s cap, 4 jobs in parallel
`gen_cube.py 11 4 21 --drop ...` (dropping implied constraints keeps UNSAT verdicts valid):

| dropped | kissat | cadical |
|---|---|---|
| nothing | no verdict | no verdict |
| pt (per-point bounds) | no verdict | no verdict |
| t4 | no verdict | no verdict |
| pt,t4 | no verdict | **SAT, 326 s**, verify.py OK |
| pt,t4,size | no verdict | SAT, 448 s, verify.py OK |

Defaults in `cubes.yml` are therefore `--drop pt,t4` and CaDiCaL.

### Task 1b (minimum size of a cap-4 blocking set of PG(2,11)), `--drop pt,t4`, CaDiCaL, 7,000 s cap, local
| case | verdict | time | check |
|---|---|---|---|
| (6,19) | UNSAT | 2,544 s | drat-trim s VERIFIED; sha256 cnf 42c6d9d3264ede58…, proof f0d6bf2f32a3eca8… |
| (5,18), (4,19), (5,19), (4,20), (5,20), (6,20) | no verdict | 7,000 s each | — |

So 19 ≤ min ≤ 21 still stands; the remaining six cases need longer runs or a finer, exhaustive split of each case.

### `--l1` split (ENCODING.md §8), local, CaDiCaL, `--drop pt,t4`, 2026-12-01
| case | t = 2 | t = 3 | t = 5 | t = 7 | t = 10 | unsplit |
|---|---|---|---|---|---|---|
| q=11 (4,21) Klein | SAT 109 s, verify OK | no verdict 1,800 s | no verdict 1,800 s | no verdict 1,800 s | SAT 31 s, verify OK | SAT 326 s |
| q=11 (6,19) | UNSAT 227 s | UNSAT 228 s | UNSAT 280 s | UNSAT 274 s | UNSAT 294 s | UNSAT 2,544 s |

All five (6,19) proofs: drat-trim s VERIFIED. Sum 1,302 s against 2,544 s unsplit; longest 294 s, so about 8× faster
in wall-clock time on parallel runners.

### `--l2` split (ENCODING.md §9), local, CaDiCaL, `--drop pt,t4`, 600 s cap, 3 jobs in parallel, 2026-12-01
q=11 (5,18), t = 10 (the whole subcase: solver UNSAT in 3,079 s on a GitHub runner), 8 of the 120 triples Z, drawn at
random: Z = {1,4,7} UNSAT in 422 s (drat-trim s VERIFIED); {1,3,4}, {1,4,5}, {1,7,10}, {3,5,8}, {4,8,9}, {5,6,9},
{5,8,10}: no verdict at 600 s. So fixing S ∩ L2 does **not** make the subcases easy: 120 subcases of ≥ 600 s each
cost far more than the unsplit subcase. The `--l2` split is kept (it is sound and tested) but not used.

## `--p0` split calibration (2026-12-02, local, CaDiCaL without proof, `--drop pt,t4`)
ENCODING.md §10: fix which lines y = μx (μ ∈ {2..p−1}) through P0 are 4-secants. `test_cube.py` passes with the
new exhaustiveness assert (each of the 72 normalisations of the q = 11 and q = 7 sets lies in exactly one subset).
- (6,19), t = 2: unsplit 227 s. Split into 126 subsets: all UNSAT, 99 s in total, at most 3.8 s each.
- (5,19), t = 3: unsplit no verdict at 16,200 s on Actions. Split into 84 subsets: all UNSAT, about 21,400 s in
  total, at most 365 s each.
These are solver verdicts without proofs (calibration only); verified results come from `p0batch.yml`.

## k = 4: `--p0` alone is not enough, `--p0` + `--l2` is (2026-12-02)
- On Actions (run 46814041194), 4-19-2 split by `--p0` only (36 subsets M): the 27 subsets that finished all had no
  verdict at 3,600 s each. The k = 4 runs were cancelled.
- Local, 4-19-2 with M = {2,3}, adding `--l2 Z` (ENCODING.md §9) for 9 random Z of the 120: all 9 UNSAT (no proof),
  68–102 s each. One item (Z = {1,4,7}) run through the workflow script locally: UNSAT in 51 s, drat-trim
  s VERIFIED in 50 s.
`p0batch.yml` input `l2=yes` runs the items M/Z (36 × 120 = 4,320 per k = 4 subcase).
