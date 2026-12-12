# Review: wave 27, signed relaxation R1 on the K_r family

Date: 12 December 2026. Reviewer computations ran at nice 19 on 3 cores or fewer, in local scratch (not committed).
Reviewer code is independent of the lead's code. It shares no source and no N_r table, and it does not use the moment filter:
- **Full-plane orbit model.** Every K_r point orbit of PG(2,p) gets one integer variable: the 3 vertices, the
  p − 1 curve orbits and all side orbits. Every line of PG(2,p) is a constraint, with orbit counts made by listing
  the line's p + 1 points. The model is solved with CP-SAT. It uses no 1-D reduction, so side-orbit weights can be
  turned on.
- **1-D enumeration model.** A CP-SAT enumeration model in my own 1-D derivation, used for class counts.
- **All-lines checker.** For each of the p² + p + 1 lines it lists the p + 1 points explicitly and sums the
  multiplicities.
- **Identity and Jacobi check.** Generic loads come from direct incidence counts, and the characters from discrete
  logs.

## Final verdict: NO-GO as written (GO after the required edits below)

The computations the lead reports are sound and reproduce. They cover **a restricted class**: curve-orbit weights
in {−1, 0, 1, 2}, vertex weights in {0, 1}, side orbits 0. The headline "R1 does not separate in the K_r family" is
not true for K_r-invariant R1 as R1 is defined (integer multiplicities, every line sum in [1, C]).

As soon as side orbits may carry signed weights (the gap §5 names but leaves open), K_2-invariant R1 solutions exist
where no K_2-invariant 0/1 set exists. Examples are C = 7 at p = 29, 31, 37, 41, 43, 47, 53, 61. Each is verified on
all lines by two checkers. In these cases the memo's own small-p scan reports "signed = 0/1 = none".

In this side-orbit mode the reviewer found no separation at p = 59 or at 67..101 (r = 2, C = 7), nor at
(101, 2, 8), (131, 3, 7), (151, 3, 7), or (31, 37, 43; r = 3, C = 6). So the separation seen so far is a small-p
effect. It does not touch the p ≥ 101 census region in the cases tried, but the headline and the TRIED_LOG entry
must be rescoped.

### Separating witness (reviewer; K_2, p = 29, C = 7)
- **Vertices:** (0:1:0) and (1:0:0) have weight 1; (0:0:1) has weight 0.
- **Curve orbits:** Γ_c = {(x, c x², 1) : x ≠ 0} for c ∈ {4, 18, 19}, weight 1 each (k = 3).
- **Side orbits:** on x = 0, the points (0, y, 1) have weight +1 when y is a nonzero square mod 29 and −1 when y is
  a non-square.

In total: 114 points, 14 of multiplicity −1, mass 86. All 871 lines have load in [1, 7], with histogram
{1: 310, 2: 85, 3: 168, 4: 56, 5: 196, 7: 56}. The reviewer checker and the lead's `scripts/plane_check.py` both give
OK.

In the same model with only 0/1 weights on all orbits (side orbits included), p = 29, r = 2, C = 7 is INFEASIBLE.
The restricted spec class (curve weights −1..2, side orbits 0) is INFEASIBLE too. So the side orbits make the
difference.

**Why the 1-D picture still applies.** The side line x = 0 contains the two vertices (0:1:0) and (0:0:1) and the
side points (0, y, 1). Weights ±1 split evenly cancel on that line, so its load is 2. A generic line x + b y + 1 = 0
meets x = 0 at (0, −1/b, 1). That adds ±χ(−b) to the generic load, where χ is the quadratic character. A line y = βz
picks up ±χ(β). So the reduction stays 1-D in γ, with an extra coset term.

## Per-claim verdicts

| # | Claim (memo section) | Verdict | Notes |
|---|---|---|---|
| 1 | Headline: R1 does not separate in the K_r family (Verdict, §5, TRIED_LOG) | **REFUTED as stated; CONFIRMED for the restricted class** | Signed side orbits give separating K_2-invariant R1 solutions at p = 29..61 (C = 7); see the witness above. |
| 2 | Vertex weights are forced into {0, 1} (§1) | **CONDITIONAL / overstated** | True only under the a priori restriction v_i ∈ {−1, 0, 1}. For integer vertex weights the side lines allow (−1, 2, 2), (2, 0, 1), (2, 2, 2), etc. Lemma W uses S3_j, S4_j ≥ 0, which needs v₁, v₃ ≤ 1. Reviewer test with vertex weights in [−1, 2] and side orbits 0: no new solution at (29,2,7), (31,2,7), (31,3,6). With side orbits signed, solutions with vertex weight 2 exist (p = 29, r = 2, C = 7). The `kr_exact.c` and `kr_sa.c` headers repeat "forced". |
| 3 | The 1-D reduction holds verbatim for signed curve weights (§1) | CONFIRMED | Re-derived. Generic orbit x + b y + 1 = 0: Γ_c contributes #{x : bc = −(x+1)/x^r}. Pencil loads v₂ + s, v₁ + g·S3, v₃ + g'·S4. Agrees with the full-plane model on every verdict below. |
| 4 | Jacobi spectrum: \|N̂(χ)\|² = p, or 1 for the special χ (P1) | CONFIRMED | All χ for p ∈ {31, 37, 43, 61, 73}, r = 2..5: no mismatch. |
| 5 | Exact identity Σ L² = pΣw² + s²(p−2) − gΣS3² − g'ΣS4² (P2) | CONFIRMED | 80 random integer w in [−2, 3], loads from explicit incidence counts: 0 mismatches. The lead's 175 checks use r ∈ {2, 3, 4, 5, 7}; a summary that says "r = 2..7" is wrong about r = 6. |
| 6 | Lemma W: Σw² ≤ s(C+1−s) − C + (C + 2s(s−1))/p (P3) | CONFIRMED (conditional on v ∈ {0,1}) | Derivation re-done. Consequences: C ≤ 5 needs p > 17 ✓; C = 6 needs p > 18 ✓; C = 7 needs p > 31 ✓; C = 8 needs **p > 32** (not stated). The 0/1 bounds need **p > 67** for k ≤ 5 at C = 7 and **p > 92** for k ≤ 6 at C = 8 (not stated). At C = 7 and p ≤ 31, Lemma W allows one weight −2 or 3 (defect 6). Reviewer ran curve weights in [−3, 4] at (29,2,7) and (31,2,7): INFEASIBLE. |
| 7 | Moment filter P4: n ≤ 2 at C = 7, n ≤ 4 at C = 8, finite search | CONFIRMED (code review; necessary conditions) | The conditions are necessary, given weights in {−1, 1, 2} and v ∈ {0,1}. The n = 4 column holds for r = 3 only: `results/moment_filter_101_397_997.txt` gives nmax = 3 for r = 2 at p = 101, 397, 997. The table does not say which r. |
| 8 | 0/1 census reproduced: 392/392 verdicts, 16/16 counts (§3) | CONFIRMED | Matches `census_compare.txt`, `raw_runs.txt` and the wave-25 census table. Reviewer independent count: (23, 3, 7) 0/1 = 414 classes. The reviewer checker confirms the set p = 101, T = {1, 81, 97}. |
| 9 | Three-solver agreement: 76, 12653, 40, 10398, 648 classes (§3) | UNVERIFIABLE FROM FILES; 76 reproduced | These numbers are not in `results/`. Reviewer CP-SAT enumeration (own 1-D model, no positive-weight budget) gives (41, 3, 8, n = 1) = 76, (23, 3, 7, n = 1) = 9 and (29, 3, 7, n = 1) = 1, all matching. |
| 10 | Small-p scan: 40 instances, signed = 0/1, complete (§4) | CONFIRMED within the restricted class; **not complete for R1 in K_r** | Reviewer full-plane CP-SAT, any number of negative orbits, weights −1..2, no filter: (23,2,6) SOL; (29, 31, 37, 41, 43, 47, 53, 59; 2, 6) none; (29,2,7), (31,2,7) none; (31, 37, 43; 3, 6) none; (23,3,7) SOL. (37..47, 2, 7): UNKNOWN at 150 s. With signed side orbits, (2, 7) at p = 29..61 except 59 is SOL (claim 1). |
| 11 | n ≤ 1 exhaustive at 91 instances; n = 0 (weights 0..2) at 67 more (§4) | CONFIRMED on a sample | Counts 45 + 8 + 37 + 1 = 91 and 16 + 51 = 67 match `verdicts.txt`. Reviewer full-plane CP-SAT, one orbit fixed at −1 and the others in {0, 1, 2}, no budget: INFEASIBLE at (131,3,7), (137,3,7), (151,3,7), (199,3,7) and (101,2,7). UNKNOWN at 300 s for (109,2,8), (313,3,8), (307,2,7) and (101,2,8); the lead's verdict stands but is not independently confirmed there. Weights in {0, 1, 2}, no budget: INFEASIBLE at (137,3,7) and (101,2,7), UNKNOWN at (313,3,8). All agree with `verdicts.txt`. |
| 12 | SA rows (§4 table) | **PARTLY WRONG** | kr:2, C = 7 "SA: none at 101..113": SA gave output only at 101, 103 and 107. At 109 and 113 the job ended with no SUMMARY line after 5.1 s and 3.9 s (logged as TIMEOUT). kr:3, C = 8 "SA: none (best 1..4)": no output at 389 (24.3 s). |
| 13 | Driver reproduces the runs (`run_all.sh`) | **NO** | `run_all.sh` issues SA jobs on all 158 instances. `raw_runs.txt` has 56 SA lines: kr:2 C = 7 at 101..113 only, none for kr:2 C = 8, none at kr:3 C = 7 131 and 137. The z01, n0w2 and n1 counts (392, 158, 158) match. |
| 14 | Negative orbits occur only where 0/1 already succeeds (§4, TRIED_LOG) | CONFIRMED for curve orbits only | Negative side points occur in separating solutions (claim 1). |
| 15 | Witnesses `signed_kr3_p29_C7.txt` and `signed_kr3_p41_C8.txt` | CONFIRMED | Reviewer all-lines checker. p = 29: 171 points, 28 of them −1, mass 115, all 871 lines in [1, 7]. p = 41: 283 points, 40 of them −1, mass 203, all 1723 lines in [1, 8]. Both are K_3-invariant (3 vertices plus 6 or 7 curve orbits, one at −1). |
| 16 | Gap: signed side orbits "break the 1-D reduction" (§5) | **WRONG** | Side orbits on x = 0 (cosets of P_g) and on z = 0 (cosets of P_g') add a term that depends only on the class of γ (the generic orbit x + b y + 1 = 0 meets x = 0 at (0, −1/b, 1) and z = 0 at (1, −1/b, 0)). They also add terms to the β- and α-pencils. The orbit on y = 0 has p − 1 points on that line, so it is 0 once p − 1 > C + 1. The reduction stays 1-D; the gap is cheap to close (the reviewer's model covers it), and closing it gives claim 1. |
| 17 | `sha256sum -c SHA256SUMS` | OK | 8/8 files OK. |
| 18 | Hygiene | OK | No absolute paths and no environment-specific references in any file. The directory is excluded from git (`.git/info/exclude`), so nothing is added. |
| 19 | Labels | Minor | "(K0) of the wave-25 memo": there are several wave-25 memos. (K0) and (K1) are in `2026-12-12_wave25_singer_barrier/memo.md`; name it. W24-kcensus, W25-kr1d-census and W26-coding-R1 exist in TRIED_LOG, and the census numbers match. |

## REQUIRED edits

1. **Rescope the headline** (Verdict, §5 "Heuristic reading", TRIED_LOG draft "Outcome"). Replace "R1 does not
   separate in the K_r family" with: signed = 0/1 for K_r-invariant weights **with side orbits 0, vertex weights in
   {0,1} and curve weights in {−1..2}**.
   Add that K_r-invariant R1 with signed side orbits **does separate** at small p. Give the reviewer witness:
   p = 29, r = 2, C = 7, with SOL also at 31, 37, 41, 43, 47, 53 and 61. Add that none was found at 59 and 67..101
   (r = 2, C = 7, curve weights 0/1, side weights ±1), nor at (101,2,8), (131,3,7), (151,3,7). Store the witness
   (`witnesses/`, reviewer description above) and add it to SHA256SUMS.
2. **§1 vertex weights.** State v_i ∈ {−1, 0, 1} (or {0,1}) as an assumption, not as "forced". Note that Lemma W
   and P4 depend on v₁, v₃ ≤ 1. Fix the "forced, see memo" comments in `kr_exact.c` and `kr_sa.c`.
3. **§5 gap.** Correct the claim that signed side orbits break the 1-D reduction (claim 16). Restate the gap as
   "side orbits not searched at p ≥ 101 except the reviewer's spot checks".
4. **Lemma W consequences.** Add the missing p thresholds: C = 8 needs p > 32; the 0/1 bound k ≤ 5 at C = 7 needs
   p > 67; k ≤ 6 at C = 8 needs p > 92. State that the small-p "complete" claim covers weights in {−1..2} only: at
   C = 7, p ≤ 31, Lemma W admits one weight −2 or 3. The reviewer found none at (29,2,7) and (31,2,7).
5. **SA claims.** For kr:2, C = 7 say "SA output at 101, 103, 107; no output at 109, 113". For kr:3, C = 8 say "no
   SA output at 389". Change "56 instances" to "53 with output".
6. **Provenance.** Either make `run_all.sh` issue exactly the SA jobs that were run, or say in the memo which subset
   was run. Store the cross-check outputs (76 / 12653 / 40 / 10398 / 648) and the plane_check control runs in
   `results/`, or mark them "not recorded". Then regenerate SHA256SUMS.
7. **P4 table.** Label it by r. For r = 2 the filter gives n ≤ 3 at C = 8 (p = 101, 397, 997); the n = 4 column is
   r = 3.
8. **Label.** "(K0) of the wave-25 memo" should be "(K0) of 2026-12-12_wave25_singer_barrier/memo.md".

## Optional
- **Probe larger p with signed side orbits.** Run the side-orbit version of the 1-D reduction (claim 16) through
  `kr_branch.c` at p ≥ 101. It costs little and is the actual open question behind claim 1.
- **Vertex weights −1 or 2 together with signed side orbits.** These appear in separating solutions (for example
  a reviewer solution at p = 29, r = 2, C = 7 with (0:0:1) and (0:1:0) both at weight 2), so a complete small-p R1-in-K_r scan should let vertex weights
  range over [−1, 2].
