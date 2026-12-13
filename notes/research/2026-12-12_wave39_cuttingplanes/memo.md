# Wave 39 — Cutting planes: Chvátal–Gomory rank and pseudo-Boolean (CP) refutations for (1..C)-sets

Status: research memo, reviewed (review.md); NO as a route: CG closures are PGL-invariant (standard), the first-moment floors are polynomial, CG rank ≥ 2 at q = 5, 7 for C = 3 (numerical), RoundingSat is search-dominated and uncertified, and Prop. D′ restates the W19/W33 barrier for CP floors.

*Review corrections applied (review.md, REQUIRED edits 1–9).*

Lens: treat "no (1..C)-set in PG(2,q)" as a 0/1 integer program and measure it in the cutting-planes proof system (CP: nonnegative combinations plus rounding). The rounding step ⌊·⌋ brings the arithmetic of q into certificate coefficients, and neither the W19 polynomial-in-q barrier nor the W35 NS/SoS results cover it. Targets were C = 4 at q = 11 (feasible, sanity check) and q = 13 (infeasible), and C = 3 at q = 5 and 7.

Labels: **solid** (proof, or exact computation with an exact reduction), **numerical** (solver output, no certificate), **heuristic**, **refuted**.
Novelty: the CP measurements below were not found in the repo (grep of TRIED_LOG / BARRIERS_INDEX for cutting, Chvátal, Gomory, RoundingSat, pseudo-Boolean, CG); they execute the untried W35 variant "W36-cuttingplanes". Lemma U is the standard fixed-space / orbit-barycentre argument for symmetric integer programs (e.g. Bödi–Herr–Joswig, arXiv:1012.4941, which also discusses Gomory–Chvátal rank of symmetric polytopes). Proposition Q is elementary. Proposition D′ is a corollary of W19 Thm 1 + W33 (F(C) ≥ C−1) + Dirichlet, i.e. a restatement of BARRIERS rows 29/77/82 for CP floors.

Compute: about 37 CPU-minutes in total at nice 19 on one core. This includes 2 min to compile RoundingSat, a 10-min Gomory-loop run at q = 5 that was aborted (MIP separation too slow, see §2.3), about 9 min of rank-1 separation MIPs, and about 16 min of RoundingSat runs.

## 0. Encoding

Variables x_P ∈ {0,1}, P ∈ PG(2,q), N = q²+q+1. Polytope P = {x ∈ [0,1]^N : 1 ≤ s_L ≤ C for all lines L}, where s_L = Σ_{P∈L} x_P. k := Σ_P x_P. P^(j) denotes the j-th CG closure. The CG rank is the least j with P^(j) = ∅ (finite when no (1..C)-set exists).

"Orbit aggregation" (OPB mode `aggsb`, `scripts/mkopb.py`) adds three groups of rows. All are valid for every plane of order q:
* the two aggregated moment rows k ≥ q+1 and k ≤ Cq. These are the rank-1 cuts ⌈N/(q+1)⌉ and ⌊CN/(q+1)⌋ of the summed line rows.
* the star rows q·x_P + k ≤ C(q+1). These are sums of the line rows through P, i.e. rank 0.
* the symmetry fixing x_0 = 1, valid because PGL(3,q) is point-transitive.

## 1. Structure of the CG closures (solid)

**Lemma U (standard; cf. arXiv:1012.4941).** Let G be a group of coordinate permutations that preserves P and is transitive on coordinates (G = PGL(3,q), or just the Singer cycle). Then every P^(j) is G-invariant. Also, P^(j) ≠ ∅ iff P^(j) contains a uniform point t·**1**. The same holds for every G-invariant relaxation R ⊇ P^(j), e.g. one built by adding whole Singer orbits of cuts.

*Proof.* If αx ≤ β is valid for P^(j−1), then (α∘g)x ≤ β is valid for g·P^(j−1) = P^(j−1), and rounding commutes with permuting coordinates. So P^(j) is invariant. A nonempty invariant convex set contains the barycentre of any orbit, and by transitivity that barycentre is uniform. ∎

**Corollary U1 (k-projection).** Let U_j = max{k : x ∈ P^(j)} and L_j = min{k : x ∈ P^(j)}. Both are attained at uniform points, and P^(j) = ∅ iff L_j > U_j. The inequalities k ≤ U_j and k ≥ L_j are nonnegative combinations of the G-images of rank-j cuts, so no rounding is used. Hence U_{j+1} ≤ ⌊U_j⌋ and L_{j+1} ≥ ⌈L_j⌉. The CG rank is the first level at which the k-window [L_j, U_j] becomes empty.

So the whole question is how fast rounding shrinks the k-window. Two quantities matter: the LP window [N/(q+1), CN/(q+1)], and the rank-1 window, which contains the cuts k ≥ q+1 and k ≤ Cq. A refutation must eventually use cuts that are not symmetric: by Lemma U, the symmetric aggregate of a cut is only as strong as the uniform point allows.

**Data for the rank-1 window (numerical).** `scripts/rank1.py` solves the Fischetti–Lodi separation MIP (HiGHS) at uniform points, with coefficients |α_j| ≤ K.
* q = 5, C = 3 (N = 31): LP window t ∈ [1/6, 1/2], k-cut window t ∈ [6/31, 15/31]. At the midpoint t = 21/62 (k = 10.5) the MIP solved to optimality: no rank-1 cut with |α_j| ≤ 4 cuts t·**1**. *Review upgrade:* WLOG the CG multipliers lie in [0,1], so |α_j| ≤ q+2 covers the full rank-1 closure. The review's independent MIP with K = q+2 (δ = 10⁻⁴) found no violated cut at t = 21/62 (q = 5, 2.3 s) nor at t = 29/114 (q = 7, 125 s); sanity check t = 3/31 gives violation 13. So both midpoints lie in P^(1) and **CG rank ≥ 2 for C = 3 at q = 5 and q = 7** (**numerical**: floating-point HiGHS, cuts with frac(u·b) > 1−10⁻⁴ excluded; not exact-rational). Credit: review run; `rank1.py` here used K ≤ 4 only.
* The four runs at the window ends (t = 6/31 ± 0.001, 15/31 ± 0.001) hit the 30 s limit. Below 6/31 the MIP did not even find the known cut k ≥ 6, whose violation is 0.03. So the endpoint runs are **inconclusive**, and the MIP is not a reliable separation oracle at this budget.
* q = 7, C = 3: one endpoint run, also inconclusive (time limit). The run was stopped for budget reasons.
* A full Gomory loop with Singer-orbit aggregation (`scripts/cg.py`, exact-rational verification of each cut by an LP dual rounded to small denominators) was written. At q = 5 it did not finish one level in 10 CPU-minutes, so it produced no rank value. No CG rank was measured for any instance. The deliverable "minimal CG rank" is **not obtained**. There is no cut chain of rank ≤ 3 to print.

## 2. Where q enters through floors (solid)

**Proposition Q (floors of symbolic chains are quasi-polynomial).** Call a CG chain *symbolic* if:
* every row it uses is a combinatorial aggregate of the incidence rows whose coefficients and right-hand side are polynomials in the order n (line rows, stars, the total sum, sums over configuration types);
* every multiplier is a fixed rational function of n.

Then (stated per residue class, by induction over levels; corrected after review) for n ≥ n₀: at level 1 each right-hand side is ⌊r(n)⌋ for a rational function r, and ⌊r(n)⌋ is a quasi-polynomial in n whose period divides the common denominator D of the coefficients of the polynomial part of r (including leading coefficients of non-monic denominators). After the first rounding, the right-hand sides and the rounded coefficients are themselves quasi-polynomials, so at level j one argues on each residue class of n modulo the period of the previous levels, where they are rational functions again; the period of the whole chain divides the lcm of the periods over all levels.

*Proof (level 1; the induction applies it on each residue class).* Write r = A + R/Q with A ∈ Q[n] and deg R < deg Q. Then A(n) mod 1 depends only on n mod D. R/Q → 0 and has constant sign for large n, so ⌊r(n)⌋ = A(n) − {A(n)} − [A(n) ∈ Z and R/Q < 0]. ∎

Example: the two rank-1 moment cuts have ⌈N/(q+1)⌉ = ⌈q + 1/(q+1)⌉ = q+1 and ⌊CN/(q+1)⌋ = ⌊Cq + C/(q+1)⌋ = Cq for q ≥ C. These are **polynomial** (period 1). So the floors of the first-moment (linear) rows carry no arithmetic of q (the second-moment identity is quadratic and is not a CP row). Dependence on q mod D comes from the denominator of the polynomial part of the rounded quantity, not only from constant-denominator multipliers: e.g. u = 1/(2q+1) on the summed lower line rows −(q+1)k ≤ −N rounds the coefficient −(q+1)/(2q+1) down to −1 and gives k ≥ ⌈N/(2q+1)⌉ = ⌊q/2⌋ + 1 (checked by the review for q = 5..15), which has period 2 although the multiplier has no constant denominator. (An earlier version of this sentence claimed the opposite; refuted by the review.)

**Proposition D′ (necessary period of a symbolic NO chain; relabelled to avoid a clash with W33-type1n Prop. D).** Suppose a symbolic chain that uses only the axioms of a projective plane of order n refutes "(1..C)-set exists" for every n ≡ a (mod D) with n ≥ n₀, and suppose that the classes a it covers contain all large primes. Then:
* 3 | D if C ≥ 4;
* 2 | D if C ≥ 5;
* p | D for every odd prime p with p + 1 ≤ C.

Hence, for C ≥ 5, D is necessarily divisible by at least every prime ≤ C − 1; for C = 4 it is necessarily divisible by at least 3. These conditions are necessary only and come from known constructions: for C = 4, 2 | D would also be forced if c*(2) = 4, which is open.

Status: corollary of W19 Thm 1 + W33 (F(C) ≥ C−1) + Dirichlet; a restatement of BARRIERS rows 29/77/82 in the language of CP floors, not a new barrier.

*Proof.* Take a prime p with p ∤ D whose prime powers carry small-cap sets:
* c(PG(2,3^r)) = 4 for r ≥ 2;
* c(PG(2,4^s)) ≤ 5 and c(PG(2,2^r)) ≤ 6;
* c(PG(2,p^r)) ≤ p+1 for p odd, r ≥ 2 (wave-33 facts).

The residues p^r mod D run periodically through the cyclic subgroup ⟨p⟩ of (Z/D)^×. Each such unit class contains infinitely many primes (Dirichlet), so by hypothesis the chain covers that class. The class also contains p^r for infinitely many r. The chain is incidence-only, so it would refute PG(2,p^r) for large r, which contradicts c(PG(2,p^r)) ≤ C. ∎

Consequences:
1. The rounding loophole is real. A symbolic CP chain with period divisible by 3 is **not** covered by the W19 Tarski–Seidenberg barrier: q = 3^r lies in the class 0 mod 3, which contains no large primes. The same holds for 2^r and 4^s once 2 | D.
2. Shape of the loophole (necessary condition only; "narrow" is not quantified, and a period divisible by 3 is trivial to arrange). For C = 4 the rounded quantities must have a polynomial part whose denominator is divisible by 3 (mod-3 structure); the multipliers themselves may be non-constant rational functions. The only mod-3 phenomenon found in the repo (W28-p1-mod3stab) is that mod-3 stability is automatic for C = 4 and equals the first moment identity. For C ≥ 6 the period must include at least 2·3·5, and so on. As C grows, the required period grows like the primorial of C − 1.
3. The requested test "run the chain on q ≡ 1, 2 mod 3 and check that it fails on PG(2,27), PG(2,81)" is **vacuous** for the only chain found: k ∈ [q+1, Cq] is nonempty for every q, so it refutes nothing in any class. Every valid cut is satisfied by the 54-point cap-4 set of PG(2,27) (28 ≤ 54 ≤ 108) and by any cap-4 set of PG(2,81). Proposition D′ is the symbolic replacement: a chain that closes in a class ≡ 3^r (mod D) must fail.

**Extended-formulation remark (solid, classical in substance).** Add one-hot variables z_m for k = m and line-type indicators, and take the single quadratic identity Σ_L s_L² = k(q+k) as an axiom. Then C = 3 is refuted by an LP (rank 0): each coefficient m(q+m) − 4(q+1)m + 3N is positive, because the discriminant −3q² + 12q + 4 is negative for q ≥ 5. For C = 4 the same LP leaves the moment interval (discriminant 24q + 9 > 0), which is the BARRIERS "moments give c ≥ 4" row again. Linear reasoning over k-types adds nothing beyond the moments. Pure CP has to reach the quadratic identity through rounding, which is what makes it deep.

## 3. Pseudo-Boolean (CP-based CDCL) data: RoundingSat (numerical)

RoundingSat 2 (commit d4edbf7), built from source without SoPlex, run single-threaded at nice 19. The number of conflicts is a proxy for CP refutation length: each conflict yields one learned constraint, derived by CP addition, division and saturation. Proof logging (`--proof-log`) produced empty files in this build, which was not investigated, so **no refutation is certified**. Logs (progress lines stripped) are in `rs_logs/`. The OPB files can be regenerated with `python3 scripts/mkopb.py q C mode out.opb`.

| instance | truth | mode | result | conflicts | CPU s |
|---|---|---|---|---|---|
| q = 4, C = 3 | SAT (Baer subplane) | aggsb | SAT | 23 | 0.0 |
| q = 5, C = 3 | UNSAT (moments) | plain | UNSAT | 25,961 | 0.55 |
| q = 5, C = 3 | | aggsb | UNSAT | 7,477 | 0.14 |
| q = 7, C = 3 | UNSAT (moments) | plain | UNKNOWN (limit) | > 1,021,225 | 86 |
| q = 7, C = 3 | | aggsb | UNSAT | 1,037,633 | 85 |
| q = 8, C = 3 | UNSAT (moments) | aggsb | UNKNOWN (limit) | > 712,012 | 49 |
| q = 11, C = 4 | SAT (c(PG(2,11)) = 4) | plain / aggsb | UNKNOWN (limit) | > 1,201,275 / > 1,158,709 | 84 / 87 |
| q = 13, C = 4 | UNSAT (paper/pg13) | aggsb | UNKNOWN (limit) | > 1,514,998 | 151 |
| q = 17, C = 4 | open | — | not run (see below) | — | — |

Findings:
* **Sanity (q = 11).** No false UNSAT: the feasible instance stays feasible. The solver also fails to find a cap-4 set in 85 s. Local search does find one easily (repo witnesses), so CDCL-CP is poor in both directions here.
* Conflict counts are single runs and depend on the variable order (about 10–15% in the review's independent re-encoding: q = 5 plain 24,305, aggsb 6,530; q = 7 aggsb 969,773 UNSAT; q = 7 plain TIMELIMIT at 420 s with 2.93·10⁶ conflicts). They are not lower bounds on CP proof length.
* **C = 3 shows rapid growth for CP search** (numerical, two finished data points), although it has a degree-4 SoS refutation (W35 T1) and a rank-0 refutation in the k-type extended formulation (§2). From q = 5 to q = 7 the conflict count grows by a factor of about 140 (aggsb), and q = 8 is not finished at 7·10⁵ conflicts. Orbit aggregation helps by a factor of 3.5 at q = 5. At q = 7 the memo's own plain run stopped at 1.02·10⁶ conflicts, fewer than aggsb needed, so the memo data alone did not show that aggregation is needed; the review's 420 s plain rerun (still TIMELIMIT at 2.93·10⁶ conflicts) supports it. So the CP solver does not find the moment argument, and its refutation sizes measure search, not the arithmetic of q.
* **C = 4, q = 13:** no refutation within 1.5·10⁶ conflicts. The aggregated rows (k ≥ 14, k ≤ 52, stars) are the moment rows the paper's level-1 pruning already uses.
* **c(17) ≥ 5 as a CP decision procedure: not feasible** (heuristic extrapolation). C = 3 at q = 8, an instance much easier than C = 4 at q = 13, is already out of reach in a minute. The W31-q17-route estimate (≥ 2·10⁵ core-hours with xcc) has no reason to improve under CP search. The proposed "Singer-orbit cubes" are weak at q = 17: N = 17² + 17 + 1 = 307 is prime, so the Singer group has no proper nontrivial subgroups and its only invariant sets are ∅ and the whole plane. The only remaining invariant cubes come from the order-3 subgroups of the normaliser Z₃₀₇ ⋊ Z₃ (of order 921); they are weak but not trivial. This is consistent with W10-q17 (stabiliser order ≤ 3). The q = 17 run was therefore not started.

## 4. Assessment

* **Solid:**
  * Lemma U and Corollary U1: CG emptiness is decided on uniform points, i.e. on the k-window.
  * Proposition Q: symbolic floors are quasi-polynomial in q (per residue class, induction over levels).
  * Proposition D′: a symbolic CP chain for NO needs a period divisible by at least 3 for C = 4 and by every prime ≤ C − 1 for C ≥ 5, i.e. rounded quantities whose polynomial part has such a denominator. Corollary/restatement of W19 Thm 1 + W33 + BARRIERS rows 29/77/82.
  * The first-moment (linear) floors are polynomial, so they carry no arithmetic of q.
* **Numerical / heuristic:**
  * CG rank ≥ 2 at q = 5 and q = 7, C = 3 (full coefficient range K = q+2, review MIP, floating point).
  * CP-CDCL cost grows quickly on the C = 3 family. This shows that solver refutation size is search-dominated, not arithmetic.
  * No refutation was found at q = 13, C = 4.
* **Not obtained:** the minimal CG rank for any instance, and a cut chain. The Gomory loop with MIP separation did not complete one level within budget.
* **Refuted (by review):** the gloss that periodic floors arise only from constant-denominator multipliers (counterexample u = 1/(2q+1)).

How this relates to the requirement that a NO proof act at the centre of the window: by Corollary U1, every CG refutation is a shrinking of the k-window. The window that has to close is not [q+1, Cq]: for C = 4 the second-moment interval is 2q + 5/2 ± √(6q + 9/4), and the closing cuts must act there. Proposition D′ says that they must carry a mod-3 (C = 4) / mod-(primorial) arithmetic of q. The only arithmetic of q that the moment identities produce is polynomial. No candidate cut with denominator 3 that acts at the window centre was found.

ROUTE TO PROOF: no. Rounding can escape the polynomial-in-q barrier only through rounded quantities whose polynomial part has a denominator divisible by 3 (C = 4), or by every prime ≤ C − 1 (C ≥ 5) (Proposition D′, a restatement of W19 Thm 1 + W33); non-monic rational multipliers such as 1/(2q+1) also give periodic floors. The floors that actually arise from the first-moment rows are polynomial in q. Measured CP-solver refutations are search-dominated, grow rapidly on the moment-easy C = 3 family (two finished data points), and give nothing at q = 13, let alone q = 17.

## Files

* `scripts/plane.py`: PG(2,q) incidences and a Singer cycle.
* `scripts/cg.py`: CG separation MIP (Fischetti–Lodi, HiGHS), exact-rational certificate check, Gomory loop with Singer-orbit aggregation, uniform-interval test (Lemma U).
* `scripts/rank1.py`: rank-1 separation at uniform points. Outputs are `out_rank1_q5_C3.txt` and `out_rank1_q7_C3.txt`.
* `scripts/mkopb.py`: OPB writer (plain / agg / aggsb).
* `rs_logs/*.log`: RoundingSat logs.

## TRIED_LOG entry draft

### W39-cuttingplanes — Cutting planes: CG closures, symbolic floors, RoundingSat refutation sizes
- **Wave / dir:** wave 39, `2026-12-12_wave39_cuttingplanes/` (memo.md; scripts/plane.py, cg.py, rank1.py, mkopb.py; out_rank1_*.txt; rs_logs/)
- **Direction:** NO (proof-system shape), data
- **Method & exact parameters:**
  - CG closure of P = {x ∈ [0,1]^N : 1 ≤ s_L ≤ C}: symmetrisation lemma; Fischetti–Lodi separation MIP (HiGHS, |α_j| ≤ 3..4, 20–30 s per point) at uniform points for q = 5, 7 (C = 3); Gomory loop with Singer-orbit aggregation and exact-rational cut certificates (did not complete level 1 at q = 5 in 10 CPU-min).
  - Symbolic analysis of floors (Propositions Q, D′). Executes the W35 untried variant "W36-cuttingplanes".
  - RoundingSat 2 (d4edbf7, no SoPlex) on OPB encodings, plain and aggregated (k ≥ q+1, k ≤ Cq, stars q·x_P + k ≤ C(q+1), x_0 = 1): q = 4, 5, 7, 8 at C = 3; q = 11, 13 at C = 4; 85–240 s limits. About 37 CPU-min in total.
- **Outcome:**
  - SOLID (standard argument, not found in the repo): every CG closure is PGL-invariant, so P^(j) = ∅ iff the k-window [L_j, U_j] (attained at uniform points) is empty; U_{j+1} ≤ ⌊U_j⌋.
  - SOLID: the floors of the first-moment rows are polynomial (⌈N/(q+1)⌉ = q+1, ⌊CN/(q+1)⌋ = Cq); floors of symbolic chains are eventually quasi-polynomial per residue class, with period dividing the lcm over levels of the denominators of the polynomial parts (Prop. Q). Non-constant multipliers also give periods: u = 1/(2q+1) ⇒ k ≥ ⌊q/2⌋+1 (period 2).
  - SOLID (corollary of W19 Thm 1 + W33 F(C) ≥ C−1 + Dirichlet; restatement of BARRIERS rows 29/77/82 for CP floors): an incidence-only symbolic CP chain refuting C for all large primes needs at least 3 | D for C = 4 and every prime ≤ C − 1 dividing D for C ≥ 5 (Prop. D′). 2 | D for C = 4 is open (c*(2)).
  - NUMERICAL: CG rank ≥ 2 for C = 3 at q = 5 and q = 7 (midpoints t = 21/62 and 29/114 lie in P^(1); full-range rank-1 MIP with K = q+2, floating-point HiGHS, review run). Endpoint MIPs inconclusive (time limit; failed to find the known cut k ≥ 6). No exact CG rank; no cut chain.
  - NUMERICAL: RoundingSat conflicts for C = 3: q = 5: 25,961 (plain) / 7,477 (aggsb); q = 7: > 1.02·10⁶ (plain, limit; review rerun still TIMELIMIT at 2.93·10⁶) / 1,037,633 UNSAT (aggsb); q = 8: > 7.1·10⁵ (limit). q = 4 SAT in 23 conflicts. Single runs, order-dependent by about 10–15%. C = 4: q = 11 UNKNOWN (plain > 1,201,275, aggsb > 1,158,709; feasible; no false UNSAT); q = 13 UNKNOWN after 1.51·10⁶ conflicts (151 CPU s). Proof logging gave empty files, so nothing is certified.
  - Observation: 307 = 17² + 17 + 1 is prime, so only Z₃-invariant cubes from the normaliser remain at q = 17 (Singer subgroups trivial); the CP route for c(17) ≥ 5 was not run (hopeless by extrapolation).
- **Why it stopped:** CP search does not find even the moment argument (rapid growth on the C = 3 family, two data points). The MIP separation oracle is too slow for exact rank at N ≥ 31 within budget. The symbolic analysis shows that rounding adds arithmetic only through rounded quantities whose polynomial part has a denominator divisible by 3 (C = 4) or by every prime ≤ C − 1 (C ≥ 5), and no such cut acting at the window centre is known.
- **Untried variants:**
  - Exact CG rank at q = 5, C = 3 with an exact rational MIP and a longer budget (or the Exact solver with cutting-planes proof logging).
  - CP refutations over the k-type extended formulation (z_m, line types) with one quadratic axiom (C = 3 becomes rank 0; measure C = 4 at q = 13 there).
  - A search for mod-3 cuts (multipliers 1/3 on triples of star rows) acting at k ≈ 2q..3q for C = 4, tested against the q = 27 54-point set.
  - Fixing VeriPB logging in RoundingSat to certify the q = 5, 7 refutations.
