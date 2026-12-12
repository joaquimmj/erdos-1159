# Wave 27: the signed relaxation R1 restricted to the split-torus family K_r

Date: 12 December 2026. Scope: K_r-invariant weightings only (r = 2, 3). Nothing here bounds c(PG(2,p)).
Question (from W26-coding-R1, wave-26 memo §3): is R1 (integer multiplicities of any sign, every line sum in
[1, C]) strictly weaker than the 0/1 problem, tested on the family where the 0/1 answer is known exactly
(W24-kcensus, W25-kr1d-census)?
Novelty: the identity and lemma of §2 are not found in the repo (literature not checked; the Jacobi-sum input is
classical). Compute: nice 19, 3 cores, about 145 core-minutes in all. Local scratch (not committed) held the
binaries and run logs; the committed files are listed at the end.

## Verdict
**Restricted class: signed = 0/1.** For K_r-invariant weights **with side orbits 0, vertex weights in {0, 1} and
curve weights in {−1..2}**, the signed verdict equals the 0/1 verdict on every instance tested.
- Exhaustive within that class (all weight profiles that §2 allows): 40 instances at p = 23..61, C = 6, 7,
  r = 2, 3. Among them, 24 instances have no 0/1 solution and are also signed-infeasible in the class.
- Exhaustive for at most one negative orbit: 91 0/1-infeasible instances in 101..397. On 67 more, the
  nonnegative part is exhaustive and the one-negative run timed out.
- The theory in §2 explains this. In this class a signed weight costs second moment, and the budget is only about
  C²/4 − C. For C ≤ 5 (p > 17) the signed problem in the class is literally the 0/1 problem.

**K_r-invariant R1 with signed side orbits DOES separate at small p** (found in adversarial review; witness
rebuilt and stored here). Witness, K_2, p = 29, C = 7 (`witnesses/signed_side_kr2_p29_C7.txt`,
built by `scripts/side_witness.py`):
- vertices (0:1:0), (1:0:0) weight 1, (0:0:1) weight 0;
- curve orbits Γ_c = {(x, c x², 1) : x ≠ 0} for c ∈ {4, 18, 19}, weight 1 each;
- on the side x = 0, the point (0, y, 1) has weight +1 if y is a nonzero square mod 29 and −1 if a non-square.

114 points (14 of multiplicity −1), mass 86; all 871 lines have load in [1, 7], histogram
{1: 310, 2: 85, 3: 168, 4: 56, 5: 196, 7: 56} (own all-lines count and `scripts/plane_check.py`, both OK;
`results/side_witness_check.txt`). The K_2 0/1 problem is INFEASIBLE at p = 29, C = 7 (`results/small_p_scan.txt`).
Reviewer full-plane runs (not recorded here) found separating solutions at p = 29, 31, 37, 41, 43, 47, 53, 61
(r = 2, C = 7), and none at p = 59, 67..101 (r = 2, C = 7), (101, 2, 8), (131, 3, 7), (151, 3, 7), nor at
r = 3, C = 6, p = 31, 37, 43 (restricted runs: curve weights 0/1, side weights ±1, time-capped). So R1 restricted
to K_r is strictly weaker than 0/1; the separation seen so far is a small-p effect.

## 1. Set-up (solid)
- **The instance.** K_r = {diag(t, t^r, 1)}. Weights: w_c on the curve orbits Γ_c = {(x, c x^r, 1)}, and v_i on
  the vertices.
  - Side orbits get weight 0. This is part of the definition here (it is a restriction, see §5). For 0/1 it is
    forced by (K0) of `2026-12-12_wave25_singer_barrier/memo.md`; for signed weights it is not, and dropping it
    gives separating solutions (Verdict).
- **Vertex weights in {0, 1}: an assumption, not forced.** The three side lines give v₁+v₂, v₂+v₃, v₁+v₃ ∈ [1, C].
  Under the a priori restriction v_i ∈ {−1, 0, 1}, a value −1 would force another vertex weight to be 2, so then
  at most one vertex weight is 0 and none is negative. For integer vertex weights the side lines also allow
  (−1, 2, 2), (2, 0, 1), (2, 2, 2), etc. Lemma W and P4 use S3_j, S4_j ≥ 0, which needs v₁, v₃ ≤ 1, so they
  depend on this assumption. (Reviewer test, vertex weights in [−1, 2] with side orbits 0: no new solution at
  (29,2,7), (31,2,7), (31,3,6). With signed side orbits, solutions with a vertex weight 2 exist at p = 29, r = 2,
  C = 7.)
- **Line loads.** The 1-D reduction of W25 holds verbatim for signed weights (it is linear in w). With
  s = Σ_c w_c, g = gcd(r, p−1), g' = gcd(r−1, p−1), and S3_j / S4_j the sums of w over the cosets of the g-th /
  g'-th powers:
  - generic lines: L(γ) = Σ_c w_c N_r(cγ);
  - lines x = x₀z: v₂ + s;
  - lines y = βz: v₁ + g·S3_{[β]};
  - lines y = αx: v₃ + g'·S4_{[α]}.
  Every load must lie in [1, C].

## 2. Pencil-lemma analogue for signed weights (solid; numerical checks)
- **(P0) What survives of k ≤ C.** A line x = x₀z meets each Γ_c exactly once, so it gives v₂ + s ∈ [1, C].
  - This bounds only the net mass: s ∈ [1 − v₂, C − v₂].
  - The number of nonzero orbits k is not bounded by it, because a +1/−1 pair adds 0.
  - The mass count Σ_γ L(γ) = s(p−2) ≥ p−1 gives s ≥ 2.
- **(P1) Jacobi-sum spectrum.** The substitution v = 1/u turns the multiplicative Fourier coefficient into a
  Jacobi sum: N̂(χ) = Σ_{u≠0,−1} χ((u+1)/u^r) = Σ_v χ(1+v) χ^{r−1}(v).
  - If χ, χ^{r−1} and χ^r are all nontrivial, |N̂(χ)|² = p exactly.
  - It is 1 for the other nontrivial χ (those trivial on P_g or on P_{g'}).
  - Numerically: every non-special χ gives |N̂|²/p = 1.000 at p = 101..397, r = 2, 3.
- **(P2) Exact second-moment identity** (Parseval plus P1; the quotient Parsevals handle the special characters).
  For all integer w:
  Σ_γ L(γ)² = p·Σ_c w_c² + s²(p−2) − g·Σ_j S3_j² − g'·Σ_j S4_j².
  Check: 175 random integer w, p ∈ {101..241}, r ∈ {2, 3, 4, 5, 7}, 0 mismatches (`scripts/identity_check.py`).
- **(P3) Lemma W.** Combine three facts:
  - Σ(L−1)(C−L) ≥ 0;
  - 0 ≤ g·S3_j ≤ C and 0 ≤ g'·S4_j ≤ C (vertex pencils), so g·ΣS3² ≤ Cs and g'·ΣS4² ≤ Cs;
  - P2.

  Together they give, for any integer weights (not only −1..2):
  **Σ_c w_c² ≤ s(C+1−s) − C + (C + 2s(s−1))/p.**

  Consequences:
  - k ≤ Σw² ≤ (C−1)²/4 + O(C²/p). So k is bounded independently of p: the analogue of k ≤ C is quadratic in C.
  - The "defect" Σ_c (w_c² − w_c) is at most s(C−s) − C + ε ≤ C²/4 − C + ε. A weight −1 or 2 costs 2; a weight
    −2 or 3 costs 6.
  - All consequences below assume side orbits 0 and vertex weights in {0, 1}.
  - **C ≤ 5 and p > 17:** every weight is 0 or 1. The signed K_r problem is identical to the 0/1 problem.
  - **C = 6 (p > 18):** at most one weight outside {0, 1}.
  - **C = 7 (p > 31):** at most two such weights. For p ≤ 31, Lemma W at C = 7 also admits one weight −2 or 3
    (defect 6); the reviewer ran curve weights in [−3, 4] at (29,2,7) and (31,2,7) and found nothing.
  - **C = 8 (p > 32):** at most four.
  - The 0/1 case gives k ≤ 5 at C = 7 (needs p > 67) and k ≤ 6 at C = 8 (needs p > 92), sharper than (K1)
    k ≤ C. The census sets have k ∈ {3, 4}.
  - |m_P| ≤ C − 1 also follows from point pencils (p·m_P = Σ_{ℓ∋P} L_ℓ − Σm). It is weaker than Lemma W here.
- **(P4) Moment filter** (`scripts/moment_filter.py`, exact necessary conditions). For each weight profile
  (n orbits of weight −1, b of weight 2, net mass s) and each admissible vector of coset sums, P2 fixes
  Φ = Σ(L−1)(C−L) exactly. Φ must then be a sum of parts (L−1)(C−L) with the residue mod C−1 that the first
  moment forces. Surviving profiles for p = 101..997 (`results/moment_filter_101_397_997.txt`, p = 101, 397, 997):

  | r | C | no negative orbit | n = 1 | n = 2 | n = 3 | n = 4 |
  |---|---|---|---|---|---|---|
  | 2, 3 | 7 | positive weight ≤ 5, b ≤ 2 | ≤ 6, b ≤ 1 | ≤ 6, b = 0 | none | none |
  | 3 | 8 | ≤ 6, b ≤ 2 | ≤ 7, b ≤ 2 | ≤ 8, b ≤ 2 (b ≤ 1 at 101) | ≤ 8, b ≤ 1 (b = 0 at 101) | ≤ 8, b = 0 (none at p = 101) |
  | 2 | 8 | ≤ 6, b ≤ 2 | ≤ 7, b ≤ 2 | ≤ 8, b ≤ 1 | ≤ 8, b = 0 | none |

  These budgets make the search finite. They were used as prunes; this is rigorous, since they are necessary
  conditions.

## 3. Solvers and validation (solid as computation; solver verdicts, no certificate)
- **`kr_branch.c` (main).** It works in the exact 1-D reduction:
  - it enumerates the negative orbits first, normalised so that 1 is in M (for n = 2 also {1, c} ~ {1, 1/c});
  - it then adds positives by exact-cover branching on the smallest generic load, with overload pruning, the
    budgets of P4, and a vertex-pencil check at the leaves.
  - New code (not a copy of `kr1d_search.c`, whose pruning logic it extends).
- **Two other solvers for cross-checks.**
  - `kr_exact.c`: plain lexicographic DFS in the style of kr1d.
  - `kr_signed.c`: violation-driven branching on both signs, with 1 in the support. It is too slow for production
    runs.
- **Agreement, counted as classes up to scaling** (outputs not recorded in `results/`; the reviewer reproduced
  76, and (23, 3, 7, n = 1) = 9, (29, 3, 7, n = 1) = 1 with an independent model).
  - n ≤ 1, all three solvers: p = 41, C = 8: 76 classes; p = 41, C = 9: 12653; p = 47, C = 8: 40; p = 47, C = 9: 10398.
  - n = 2: p = 41, C = 9: 648 = 648 (kr_branch with the {1, 1/c} halving, against kr_exact without it).
- **0/1 reproduction.** The 0/1 runs (n = 0, weights {0, 1}) give 392/392 verdicts identical to the census:
  - kr:3, C = 7 and C = 8, p = 101..997;
  - kr:2, C = 7 and C = 8, p = 101..397.

  In particular kr:3 cap 7 is SOL at p = 101..149 except 131 and 137, and none at 151..997. kr:3 cap 8 is SOL on
  101..397 except 313, 349, 359..389, and none at 401..997. kr:2 cap 8 is SOL at 103 only. All 16 published
  class counts agree (e.g. 101/C7: 6, 109/C7: 15, 101/C8: 2872, 103/kr:2/C8: 20).
- **Independent plane check.** `scripts/plane_check.py` enumerates all p²+p+1 lines and sums the multiplicities
  directly, with no K_r structure.
  - It accepts the 0/1 set p = 101, T = {1, 81, 97}.
  - It rejects two negative controls (the wrong vertex pattern, and C − 1). These control runs were not recorded.

## 4. Results: 0/1 verdict against signed verdict (`results/verdicts.txt`, per prime)
| family | C | primes | 0/1 | signed (weights −1..2) |
|---|---|---|---|---|
| kr:3 | 7 | 101..149 | SOL at 8 (all but 131, 137) | SOL (contains 0/1) |
| kr:3 | 7 | 131, 137, 151..397 (45) | none | none with ≤ 1 negative orbit (exhaustive, ≤ 21 s each); n = 2 not run; SA: none at 151..397 (best 1..9 violations) |
| kr:3 | 8 | 101..397 except below | SOL | SOL |
| kr:3 | 8 | 313, 349, 359, 367, 373, 379, 383, 389 | none | none with ≤ 1 negative orbit (74–138 s each); n = 2..4 not run; SA: none (best 1..4) at 7 primes, no SA output at 389 |
| kr:3 | 7, 8 | 401..997 (90 each) | none | not run (budget) |
| kr:2 | 7 | 101..397 (53) | none | no nonnegative solution at all 53; none with one negative at 101..293 (37 primes), n = 1 timeout (30 s) at 307..397 (16 primes); SA output (none) at 101, 103, 107; no SA output at 109, 113 |
| kr:2 | 8 | 103 | SOL (20) | SOL |
| kr:2 | 8 | 101..397 except 103 (52) | none | no nonnegative solution at all 52; n = 1 done only at 109 (none), timeout (30 s) at the other 51 |
| kr:2, kr:3 | 6, 7 | 23..61 (10 primes, 40 instances) | 16 SOL, 24 none | **identical at all 40 within the restricted class** (curve weights −1..2, every n allowed by P4, side orbits 0, vertices {0,1}, no timeout); **not complete for R1 in K_r**: with signed side orbits, (2, 7) separates at p = 29..61 except 59 |

- **"No nonnegative solution".** Weights in {0, 1, 2}, with ≤ 2 orbits of weight 2 (P4). These runs were made only
  where 0/1 fails (158 instances), and found nothing. At small p the n = 0 counts equal the 0/1 counts exactly
  (e.g. 414 at p = 23, kr:3, C = 7). So multiplicity 2 never produced a solution.
- **Negative curve orbits do occur, but only where 0/1 already succeeds.** (Curve orbits only: negative side
  points occur in the separating side-orbit solutions, see Verdict.)
  - At small p: kr:3, C = 7 has 9 classes with one −1 orbit at p = 23 and 1 at p = 29. kr:3, C = 8 has 76 classes
    at p = 41.
  - Two such multisets are stored and pass the plane check: `witnesses/signed_kr3_p29_C7.txt` (171 points, 28 of
    multiplicity −1) and `witnesses/signed_kr3_p41_C8.txt` (283 points, 40 of them −1).
  - They are not separating examples (0/1 sets exist at the same p, C). Within the restricted class no separating
    example was found. The separating witness `witnesses/signed_side_kr2_p29_C7.txt` lies outside it (signed side
    orbit).
- **The SA rows are local search (`kr_sa.c`) with unrestricted curve support, weights in {−1, 0, 1, 2}, side
  orbits 0.** It is heuristic and weak: it finds the k = 3 set at p = 101, C = 7 quickly, but it does not reach the
  rare cap-8 kr:3 sets. A "none" from SA is **not evidence** and is listed only for the record.
- **SA provenance.** `run_all.sh` lists SA jobs on all 158 instances, but only a subset was run: kr:3 C = 7 at
  151..397 (43), kr:3 C = 8 at the 8 primes, kr:2 C = 7 at 101..113 (5): 56 jobs, 53 with output (no SUMMARY line
  at (109,2,7), (113,2,7), (389,3,8)). No SA at kr:2 C = 8, nor at kr:3 C = 7 131, 137.

## 5. What is and is not settled
- **Solid:**
  - P1–P3 (identity, Lemma W). C ≤ 5 gives signed = 0/1 in K_r with side orbits 0 and vertex weights {0, 1}.
  - K_r-invariant R1 with signed side orbits separates from 0/1 at p = 29, C = 7 (stored witness, two all-lines
    checks).
  - The P4 budgets: n ≤ 2 for C = 7 and n ≤ 4 for C = 8 (n ≤ 3 for r = 2), so the signed K_r problem is a finite search.
- **Solver verdicts (exhaustive, no certificate):**
  - all of §4's "none" entries within the stated profile;
  - the equality at 40 small-p instances, within the restricted class.
- **Not done:**
  - n = 2 at p ≥ 101 (C = 7: needed for completeness; roughly p/2 times the n = 1 cost, too slow here). Also
    n = 2..4 for C = 8.
  - kr:2 n = 1 beyond 30 s. Signed runs at 401..997.
  - Weights −2, 3 (allowed by Lemma W only at cost 6: for large p at most one for C = 8 and none for C = 7, but at
    C = 7, p ≤ 31 one such weight is admitted, so the small-p equality covers weights −1..2 only; reviewer found
    none with weights in [−3, 4] at (29,2,7), (31,2,7)). Weights in {−1..2} were the specification.
  - Vertex weights outside {0, 1}.
- **Gap: signed side orbits at p ≥ 101.** With signed weights, side orbits may carry weights whose side-line sums
  cancel (e.g. ±1 on the square / non-square halves of x = 0 when g = 2).
  - This does **not** break the 1-D reduction (an earlier draft said it did; that was wrong). The generic orbit
    x + b y + 1 = 0 meets x = 0 at (0, −1/b, 1) and z = 0 at (1, −1/b, 0), so the extra term depends only on the
    class of b (equivalently of γ); the β- and α-pencils pick up coset terms as well. The orbit on y = 0 has p − 1
    points on that line, so it is 0 once p − 1 > C + 1. The reduction stays 1-D with an extra coset term.
  - Side orbits were not searched at p ≥ 101 except the reviewer's spot checks ((101,2,7), (101,2,8), (131,3,7),
    (151,3,7): none). This is the actual open question behind the separation result.
  - Also, K_r-invariant R1 solutions are a proper subclass of R1 solutions (averaging is not integral), so none of
    this says R1 fails to separate in general.
- **Heuristic reading (restricted class only).** Lemma W says a signed K_r solution with side orbits 0 must have
  second moment Σw² about ≤ C²/4 − C + s. Every ±1 curve defect spends budget that the extremal loads cannot
  afford, so in that class R1 behaves like 0/1 with at most a couple of defects. Signed side orbits escape this:
  a ±1 split on a side costs nothing on the side line and shifts generic loads by a character term, which at small
  p is enough to separate. R1 restricted to K_r is therefore strictly weaker than 0/1, and a NO proof via R1 would
  have to exclude these solutions.

## Files
- `scripts/`:
  - solvers: kr_branch.c, kr_exact.c, kr_signed.c, kr_sa.c;
  - side_witness.py (builds and checks the separating side-orbit witness);
  - theory checks: moment_filter.py, identity_check.py;
  - plane_check.py (independent all-lines checker);
  - drivers: run_all.sh, small_scan.sh;
  - tables: tabulate.py, compare_census.py.
  - Build: `gcc -O3 -march=native`.
- `results/`:
  - raw_runs.txt (every job and solver summary line), verdicts.txt, census_compare.txt;
  - small_p_scan.txt, moment_filter_101_397_997.txt, identity_check.txt, side_witness_check.txt.
- `witnesses/`: the two non-separating signed multisets (K_3) and the separating side-orbit witness
  signed_side_kr2_p29_C7.txt (format `# p C`, then `x y z multiplicity`).
- `review.md`: the adversarial review.
- `SHA256SUMS` covers results/ and witnesses/.

## TRIED_LOG entry draft
```
### W27-r1-signed-kr — Signed relaxation R1 on the K_r family (r = 2, 3)
- **Wave / dir:** wave 27, 2026-12-12_wave27_r1_signed
- **Direction:** NO (relaxation test) / data
- **Method & exact parameters:** K_r-invariant integer weights in the exact 1-D reduction; main class: curve orbits in {-1,0,1,2}, vertex weights in {0,1} (an assumption, not forced: the side lines also allow e.g. (-1,2,2), (2,0,1)), side orbits 0. Exact identity sum L^2 = p sum w^2 + s^2(p-2) - g sum S3^2 - g' sum S4^2 (Jacobi sums |N^(chi)|^2 = p), giving Lemma W: sum w^2 <= s(C+1-s) - C + (C + 2s(s-1))/p, so k <= (C-1)^2/4 + O(C^2/p); exact moment filter (n <= 2 negative orbits at C = 7; at C = 8, n <= 4 for r = 3, n <= 3 for r = 2). Thresholds: C = 7 needs p > 31, C = 8 needs p > 32; the 0/1 bounds k <= 5 (C = 7) and k <= 6 (C = 8) need p > 67 and p > 92. New exhaustive solver kr_branch.c (exact-cover branching, budgets from the filter), cross-checked with two other solvers (cross-check counts not recorded). 0/1 census reproduced (392/392 verdicts, 16/16 counts). Signed runs: n = 0 with weight 2 and n = 1, on every 0/1-infeasible (p, r, C) in 101..397 (kr:2 n = 1 with a 30 s cap). Search at p = 23..61, C = 6, 7 complete within the class. Local search (weak, not evidence) on 56 instances, 53 with output. Independent all-lines checker. Adversarial review (review.md, full-plane CP-SAT model with side orbits) found the side-orbit separation below.
- **Outcome:** Restricted class (side orbits 0, vertices {0,1}, curve weights -1..2): signed verdict = 0/1 verdict everywhere tested; equality at 40 small-p instances (24 infeasible in both; at C = 7, p <= 31 Lemma W admits one weight -2 or 3, so this covers weights -1..2 only); exhaustive for <= 1 negative orbit at 91 0/1-infeasible instances (nonnegative part only at 67 more), e.g. kr:3 cap 7 at 131, 137, 151..397 and kr:3 cap 8 at 313, 349, 359..389. Weight-2 orbits never occur; negative curve orbits occur only where 0/1 already succeeds (two verified K_3 witnesses, p = 29 C = 7, p = 41 C = 8). Solid: C <= 5 (p > 17) makes signed = 0/1 in the class. **But K_r-invariant R1 with signed side orbits DOES separate at small p:** stored witness K_2, p = 29, C = 7 (vertices (0:1:0), (1:0:0) weight 1, (0:0:1) weight 0; curve orbits c in {4, 18, 19} weight 1; side x = 0 with (0,y,1) weight +1 for y a square, -1 for a non-square; 114 points, 14 at -1, mass 86, all 871 lines in [1,7]; K_2 0/1 infeasible there); separation also at p = 31, 37, 41, 43, 47, 53, 61 (r = 2, C = 7, reviewer runs); not found at 59, 67..101 (r = 2, C = 7), (101,2,8), (131,3,7), (151,3,7), r = 3 C = 6 at 31, 37, 43 (restricted, time-capped runs). Signed side orbits do not break the 1-D reduction (extra term depends only on the class of b). So R1 restricted to K_r is strictly weaker than 0/1, and a NO proof via R1 would have to exclude these. Reviewed (adversarial, review.md); required edits applied.
- **Why it stopped:** finished (budget); n >= 2 at p >= 101 too slow (about p/2 n = 1 runs).
- **Untried variants:** signed side orbits at p >= 101 through kr_branch.c with the extra coset term (the actual open question); vertex weights in [-1,2] together with signed side orbits; n = 2 (C = 7) and n = 2..4 (C = 8) at p >= 101; kr:2 n = 1 beyond 30 s; signed runs at 401..997; weights -2/3; R1 on Singer subgroups or other families (no Jacobi identity there, so Lemma W has no analogue yet).
```
