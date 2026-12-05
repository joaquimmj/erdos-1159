# No 2-secant with 5 or 6 triple points (q = 13, |S| = 24), 2026-12-04

Setting (results/counting/lemmaT): S is a cap-4 blocking set of PG(2,13) with |S| = 24 (minimality is not used),
l is a 2-secant, A = S \ l (|A| = 22, f = 3). A *triple point* is a point R of l outside S of type (10,1,0,3). On l
the triple points are the cube directions of Lemma T. n = number of triple points on l. Lemma T gives n <= 6.

## Results

| claim | status | evidence |
|---|---|---|
| T6: no n = 6 (tomography theorem below) | computation, DRAT-verified + a second independent exact search | `compute/n6tomo/` |
| T5: n = 5 and n = 6 are impossible | computation: two independent exact searches agree, and every one of the 69,375 candidates is DRAT-verified UNSAT or has as its model one of the 72 known (failing) solutions | `compute/n5h/` |
| consequence: n <= 4 on every 2-secant, so TMAX = 4 is valid in `l2bbT.py`, and the two conditional exclusions of `results/counting/lemmaT/README.md` (6-24 with t4 = 35, 7-24 with t4 = 33) become unconditional | follows from T5 (or T6 for 7-24) + those certificates | as above |

No hand proof was found. T6 does not even need the cap-4 condition (pure discrete tomography); T5 uses the cap-4
condition only in the last step, by a one-line check.

## T6 (n = 6): `compute/n6tomo/`

Reduction (proved, Lemma T corollary). n = 6 gives three distinct centres Q1, Q2, Q3 in A with H = L_Q1 L_Q2 L_Q3.
At each triple point R the three 4-secants are RQ1, RQ2, RQ3 (all four points in A, as R is not in S) and the other
10 lines through R except l are tangents. No line Q_iQ_j passes through a triple point (it would give H(X,R) a double
root, but the three 4-secants through R are distinct).

**Tomography statement (computed).** There are no three distinct points Q1, Q2, Q3 of AG(2,13), set T of 6
directions avoiding the directions of the lines Q_iQ_j, and set A with Q_i in A such that, for every direction in
T, each line of that direction meets A in 4 points if it contains a Q_i and in 1 point otherwise.

Frames (exhaustive). AGL(2,13), the stabiliser of l, maps such configurations to such configurations.
- Non-collinear Q: AGL(2,13) is transitive on ordered non-collinear triples, so Q = (0,0),(1,0),(0,1). T is any
  6-subset of the 11 other directions: 462 instances `nc:i`.
- Collinear Q: Q = (0,0),(1,0),(t,0), 2 <= t <= 12. The maps (a,b) -> (a + beta b, gamma b) fix Q and act on the 13
  non-horizontal directions (u,1) as u -> (u + beta)/gamma, which is sharply 2-transitive. So T contains (0,1) and
  (1,1) and 4 of the 11 others: 11 * 330 = 3630 instances `col:t:i`.
- `test_frames.py`: 3000 random configurations are mapped by the explicit maps above to listed instances.

Verdicts. All 4092 instances are UNSAT:
- `run.sh <chunk> <chunks>` (tomo.py CNF, pysat sequential counters -> CaDiCaL -> drat-trim): 4092/4092
  `UNSATISFIABLE` + `s VERIFIED`, 0.10-0.19 s per item (`results_p13_K6.txt`: name, verdict, sha256 prefix of the CNF,
  drat-trim line, seconds).
- `tomos.c` (own instance enumeration, DPLL with exact cardinality propagation, no libraries): 4092/4092 UNSAT,
  at most 297 nodes, 3 s in total (`search_p13_K6.txt`).
- Encoding tests (`xcheck.py`): for |T| = 3, 4, 5 at p = 13 (286, 935, 2277 instances, many SAT) the CNF verdicts
  and the C verdicts agree instance by instance, and every SAT model of both passes a plain checker.
  The C search also finds |T| = 6 UNSAT on the first 300 instances at p = 17 and the first 401 at p = 19.

## T5 (n >= 5): `compute/n5h/`

Reduction (proved, Lemma T). Take the vertical direction V to be a point of l that is not a triple point. At 5
triple slopes m the three 4-secant intercepts are the root set of H(X,m) = X^3 - e1(m) X^2 + e2(m) X - e3(m),
deg e_j <= j. Normalisation (exhaustive): the maps (a,b) -> (alpha a + beta, gamma a + delta b + eps) fix l and V
and act on slopes by m -> (gamma + delta m)/alpha (2-transitive): two triple slopes become 0 and 1, the other three
are m3 < m4 < m5 in {2..12} (165 sets T). A translation makes e1 = 0 (e1 -> e1 + 3(eps - beta Y)). A scalar
(a,b) -> (alpha a, alpha b) multiplies all intercepts by alpha. No assumption on the number d of centres, so this
covers d in {0, 1, 3} and n = 5 or 6 (only "these 5 points are triple" is imposed).

Searches.
- `h5.c`: root sets (distinct, sum 0) at slopes 0, 1, m3 (22 each, the one at 0 minimal under scalars), e2
  interpolated, e3 = interpolant + t Y(Y-1)(Y-m3) for all t; keep H with 3 distinct roots at m4 and m5: **69,375
  candidates**; tomography by DPLL (exact X-rays in the 5 directions), all solutions. 72 candidates have a solution,
  exactly one each (`h5_out.txt`, per-T counts `h5_perT.txt`, about 6 min in total).
- `h5py.py` (independent): all coefficient vectors of e2 and e3 (numpy), full scalar canonical form (45,405
  orbits), tomography as CNF with CaDiCaL (pysat), all solutions via blocking clauses (`py_out.txt`, about 25 min).
- `compare.py`: both give the same 30 canonical instances with solutions and the same solution sets.
- `equiv.py`: all solutions (72 from C, 30 from Python) are AGL(2,13)-images of one 22-set A* (`A22_ref.txt`, frame
  of `nc:128` of the 5-direction tomography: centres (0,0),(1,0),(0,1), T = slopes {1,3,6,9,11}). A* is also
  found, as the unique solution, by `tomos` with |T| = 5 (2277 instances, 1 SAT), and a direct CNF with all the
  cap-4 conditions for that frame is UNSAT with drat-trim `s VERIFIED`.
- Last step (hand-checkable): in A* the lines of slope 12 meet A* in 1,2,2,2,0,1,0,0,4,4,3,2,1 points. The empty
  lines force the point (1,12,0) into S, and then the 4-lines become 5-secants. `ext5.py` checks every solution
  directly: each one has empty lines in 9 directions (S meets l in only 2 points) and fails.
- `drat.sh <chunk> <chunks>`: the DRAT-certified version (each candidate -> CNF -> CaDiCaL -> drat-trim; SAT ones
  print their model). Run here as `drat.sh 0 2` and `drat.sh 1 2` (2 cores, 77 min, at most 0.41 s per item):
  `drat_out.txt.gz`. `check_drat.py h5_out.txt drat_out.txt`: all 69,375 candidates present once, 69,303 UNSAT
  with `s VERIFIED`, 72 SAT, each model equal to the h5 solution of the same candidate (and all 72 fail ext5.py).
  The CNF builder `tomocnf.py` is checked by these 72 models and by `compare.py` (same SAT set as the C search).

## Consequences and what stays conditional
- With n <= 4 on every 2-secant: `TMAX=4 verify_l2bbT.py` on `certs/l2_6_35_T4.json.gz` and `TMAX=5` on
  `certs/l2_7_33_T5.json.gz` (both verified twice earlier) now exclude **6-24 with t4 = 35** and **7-24 with
  t4 = 33** unconditionally. The other t4 values of 6-24 and 7-24 are not touched here. (Earlier scratch file
  `r624/l2T4.json` suggests that 6-24 with t4 = 36 at TMAX = 4 leaves 6 of 597 level-1 vectors. I did not check this.)
- T5/T6 are computations: DRAT per instance plus a second independent exact search for each. Neither has a hand
  proof. What they rest on by hand: Lemma T and its corollary (reviewed earlier), the frame normalisations
  (written above, spot-checked by `test_frames.py` for T6), and the last-step line count for A*.
- n <= 4 itself (Lemma T gives nothing for n = 4) is not attacked here.
