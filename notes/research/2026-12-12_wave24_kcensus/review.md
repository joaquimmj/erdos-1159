# Review of wave 24, Lead A (kcensus)

Adversarial review of `memo.md`, `census.csv` and `witnesses/` in this directory. Nothing was taken from the
census run on trust: I rebuilt the solver from `compute/lsinv` outside the repo, rebuilt instances, and wrote my own
orbit code, line checker, CP-SAT model and first-moment code. None of these share code with `orbinc.c`,
`build_instance.py` or `fm.py`. My scripts and outputs are in scratch:w24/kcensus_review/ (`mychk.py`,
`indep_orb.py`, `step3.py`, `myfm.py`, `cpchk.py`, `solchk.py`, `rerun.txt`, `cpchk.txt`, `s3_*.txt`,
`conj_small.txt`).

## Verdict: GO for committing the directory after the text edits M1-M5 below (NO-GO as it stands)
- The data hold up: the witnesses, census.csv and the re-run verdicts are fine.
- The memo has one overclaim that must be fixed (first-moment "calibration", M1), a novelty word (M2), the title
  (M3) and some small factual slips (M4, M5).
- Before committing, note that the directory is listed in `.git/info/exclude`. It needs `git add -f` or that line
  removed.

## Per-claim verdicts

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | census.csv has one row for every class of `kr_classes(p, K)`, for all 53 primes 101..397 and K = 7, 8 (3017 + 3114 = 6131 rows) | **CONFIRMED** | I recomputed `kr_classes` at every (p, K): the sets are identical and there are 0 mismatches. |
| 2 | Status counts (K = 7: 44 / 2949 / 4 / 20; K = 8: 838 / 254 / 0 / 2022) and the timeout tiers (1729 at 3 s, 287 at 5 s, 6 at 60 s) | **CONFIRMED** | Re-tallied from census.csv. Every census row also appears in the raw tables res0..res3, with no conflicting non-timeout verdicts. Consistency checks: 44/44 K = 7 SOLs are also SOL at K = 8, and no K = 8 EXHAUSTED class is SOL at K = 7. |
| 3 | Re-run of 10 random and frontier rows | **CONFIRMED 10/10** | Instances rebuilt from repo code are byte-identical to the census instances. lsinv was rebuilt from the repo source (dfs 0). Results are in the table below the main table. |
| 4 | The 6 witnesses are valid cap-8 blocking sets, and SHA256SUMS is correct | **CONFIRMED** | `sha256sum -c`: 6/6 OK, and the directory holds no files outside the list. Details below. |
| 5 | The gcd filter is exact (wave 9 L2 argument in memo §1) | **CONFIRMED** (by proof and by brute force) | The proof is checked below. Brute force at p = 31, 37, 43 also confirms it. |
| 6 | Equal `kr_canon` means the groups are conjugate by a coordinate permutation, so their instances are isomorphic, and one r per class loses nothing | **CONFIRMED** | Direct check at p = 31, 37, 41, 43, 101 and 151. Brute force agrees. Details below. |
| 7 | Range r = 2..p-2 is complete; the group does not depend on g; caveat about cyclic diagonal groups that are not K_r | **CONFIRMED** | Elementary. A unit exponent among a, b, a-b reparametrises or permutes the group into K_r form. |
| 8 | Last SOL p = 197 at K = 7 (kr:19, kr:68); SOL primes at K = 8 (every prime 101..353 except 349, plus 397) | **CONFIRMED** (group-only) | From census.csv. I re-ran (197, 7, kr:19): SOL with 786 points, which my checker verifies. |
| 9 | "Every K = 7 class at the **28** primes 199..397 is resolved except 20 timeouts" | **CONFIRMED with an error** | There are **33** primes in 199..397, not 28. The 20 timeouts are exactly kr:2 at the 16 primes from 307 up, plus kr:3 at 347, 353, 383 and 389. |
| 10 | kr:3 at K = 8: SOL (6 orbits, 4p-2 points) at 101..347 except 313, and at 353 and 397; EXHAUSTED at 120 s at 313, 349, 359..389 | **CONFIRMED as solver verdicts; 313 single-solver** | My rerun of (313, 8, kr:3) gives EXHAUSTED in 35.8 s (1,581,382 nodes; the memo says 38 s). CP-SAT on my independent instance gives UNKNOWN after 300 s. So the 313 verdict, like the other seven kr:3 EXHAUSTED verdicts, rests on lsinv dfs alone. "6 orbits" is the solution dfs found, not a proven minimum, so step 4's "minimum k" was not delivered. |
| 11 | CP-SAT agrees with lsinv EXHAUSTED on 9/9 instances | **CONFIRMED, and extended** | The original check used the shared instance files. I ran CP-SAT on my own instance construction and got INFEASIBLE at (199,7,48), (367,7,23), (367,8,80), (397,7,5) and (251,8,73), in 0.1-4.9 s. (251,8,73) is a census DFS_TIMEOUT at 5 s; my lsinv rerun resolves it EXHAUSTED in 22 s. |
| 12 | The six sets are "new": no repo witness with K' <= K at that p | **CONFIRMED for the repo, novelty overclaimed** | I found no witness files and no memo claims of cap <= 8 at 151, 157, 167, 179, 181 or 193 in the repo. Wave 22 B states "nothing <= 7 at 151". But the Illés-Pisinger 2001 tables were not read, so the memo must say "not found in the repo; literature not checked", not "new" (M2). |
| 13 | First-moment numbers (log10E_x1, rho_star, log10E_fixr) in census.csv are computed correctly | **CONFIRMED** | My own recomputation agrees with census.csv on all four instances checked. Details below. |
| 14 | Calibration tables in memo §5 | **MOSTLY CONFIRMED, transcription slips, bins omitted** | Corrected cells and omitted bins are listed below (M4). |
| 15 | "Sum of E_fixr over 200..397 is 0.23 (max log10 E = -2.2)" | **WRONG RANGE** | 0.23 and -2.24 are the values for 199..397. For 200..397 the values are 0.136 and -2.58. The 101..199 sum of 136 is correct (136.2 for 101..197). |
| 16 | "x1 underestimates by 5-15 orders" | **CONFIRMED, and if anything understated** | Exact solution counts (CP-SAT enumeration on my instances): (101,7,kr:3) has **700** solutions (500 with 5 orbits, 200 with 6), against E_x1 = 10^-4.6. (197,7,kr:19) has **196** solutions, against E_x1 = 10^-14.0. |
| 17 | "fixr is roughly calibrated" (with 136 vs 44 and 0.23 vs 0 read as counts, and "E counts solutions, not classes" as the explanation) | **REFUTED as stated** | The same two instances have E_fixr = 3.3 and 0.004, against 700 and 196 actual solutions. That is an underestimate by factors of about 200 and about 5·10^4, not an overestimate. Solutions come in clumps: the full diagonal torus T normalises K_r, and T/K_r (order p-1) permutes the solution sets. Both counts are multiples of p-1 (700 = 7·100 and 196 = 1·196). Read as counts, "136 vs 44 classes" points the wrong way. Only the monotone *ranking* (SOL fraction rising with E_fixr) survives (M1). |
| 18 | "A cap-8 EXHAUSTED took 1-80 s at p >= 300" | **MINOR ERROR** | The range is 0.07-80 s over 93 instances; e.g. (367,8,80) took 0.87 s. |
| 19 | Timeouts are not counted as "none"; K = 8 at 349 and 359..389 is "not evidence" | **CONFIRMED (correctly hedged)** | However, the timeouts at 3-5 s are far below the T = 600 s the judgement set for local runs. My (251,8,73) rerun shows such timeouts are often cheap to resolve. |
| 20 | Hygiene: no tool or assistant names and no raw scratch paths in memo.md, census.csv or witnesses/ | **CONFIRMED** | grep found none. Paths are written as scratch:... One slip: `scratch:indep_check.py` is at the scratch root, not under w24/kcensus/, which is inconsistent but harmless. |

### Rerun table (claim 3)
| (p, K, kr) | census | rerun |
|---|---|---|
| (107, 7, 14) | SOL 426 | SOL, 426 points |
| (197, 7, 19) | SOL 786 | SOL, 786 points |
| (263, 8, 60) | SOL 1050 | SOL, 1050 points |
| (269, 8, 3) | SOL 1074 | SOL, 1074 points |
| (199, 7, 48) | EXH | EXH, 0.63 s |
| (367, 7, 23) | EXH | EXH, 9.99 s |
| (367, 8, 80) | EXH | EXH, 0.86 s |
| (313, 8, 3) | EXH | EXH, 35.8 s |
| (389, 7, 94) | TRIVIAL_UNSAT | TRIVIAL_UNSAT; my own orbit code finds 392 of 395 orbits bad and 388 line orbits with only bad orbits |
| (251, 8, 73) | DFS_TIMEOUT at 5 s | EXH, 22.5 s |

- Every SOL was expanded with my own orbit code, independent of `build_instance.expand`.
- Each expanded set passes my brute-force checker: every line meets it in 1..K points, and the sizes match census.csv.

### Witness check details (claim 4)
- **Checker:** `mychk.py` checks all p²+p+1 lines by brute-force matrix product. It shares no code with the repo
  verifiers. It correctly rejects two corrupted sets: one with a line added, one truncated.
- **Results:** all six witnesses pass with min 1 and max 8. Sizes are 602, 626, 666, 714, 722 and 770 (= 4p-2).
  The line-count histograms are identical to the `verify_pairs` output in ver_new.txt.
- **Structure:** each set is a union of 6 full K_3 orbits (4 of size p-1, plus 2 vertices), checked with my own
  orbit code.

### Proof check for the gcd filter (claim 5)
- **Vertex (0,0,1).** diag(t, t^r, 1) sends the line y = mx to y = m t^{r-1} x. So the stabiliser of the line is
  {t^{r-1} = 1} = {diag(t, t, 1)}, of order d = gcd(r-1, p-1). It acts on the p-1 points (1, m, s), s != 0, by
  s -> s/t, which is semiregular.
  - Hence d > K forces S off the triangle to be empty. Then |S| <= 3K < p+1, which is impossible for a blocking set.
- **Vertex (1,0,0).** The same argument works with the stabiliser diag(t, 1, 1), of order gcd(r, p-1).
- **Vertex (0,1,0).** Its stabiliser is trivial, so it adds no filter.
- **Brute force.** At (p, K) = (31,5), (31,6), (37,5), (37,6) and (43,6) I built every r in 2..p-2 with my own
  orbit code and solved it with CP-SAT:
  - all 14 + 6 + 14 + 10 + 10 filtered r are INFEASIBLE;
  - the canon classes of the kept r coincide with `kr_classes`, with identical representatives.

### Canonicalisation check details (claim 6)
- **Direct check.** At p = 31, 37, 41, 43, 101 and 151 I built the groups as sets of projective matrices and
  applied all 6 coordinate permutations. The set of r' with K_r' conjugate to K_r equals the `kr_canon` class of r
  for every r (0 mismatches).
- **Brute force.** In the 5 runs above, all members of each class have identical (nP, nL, number of solutions,
  solution-size distribution). Examples:
  - [5, 8, 29, 32] at p = 37, K = 6: 216 solutions each;
  - [8, 14, 17, 23] at p = 31, K = 6: 390 each.

### First-moment recomputation (claim 13)
My own orbit construction and DP give the following, against the census.csv values:

| instance | log10 E_x1 (mine) | log10 E_x1 (csv) | log10 E_fixr (mine) | log10 E_fixr (csv) |
|---|---|---|---|---|
| (101, 7, kr:3) | -4.606 | -4.605 | 0.516 | 0.516 |
| (197, 7, kr:19) | -14.002 | -14.001 | -2.403 | -2.403 |
| (263, 8, kr:60) | -13.722 | -13.722 | -0.721 | -0.721 |
| (367, 8, kr:80) | -20.337 | -20.337 | -2.280 | -2.280 |

- The rho* values agree to 3 digits.
- The model definitions in fm.py are sound as stated: one constraint per line orbit, bad orbits forced to 0, and an
  exact hypergeometric for fixr. Truncating at rmax = 60 is harmless, because a cap-K set uses about K orbits.

## Required edits before commit
- **M1 (§5, Summary).**
  - Replace "fixr is roughly calibrated, as a ranking" and the count comparisons with this: "SOL fraction increases
    monotonically with E_fixr (ranking only). E is not a calibrated count. Solutions come in T/K_r-orbits of size up
    to p-1, and exact counts at (101,7,kr:3) and (197,7,kr:19) are 700 and 196, against E_fixr = 3.3 and 0.004."
  - Drop "E counts solutions, not classes" as an explanation of 136 vs 44.
- **M2 (§3, Summary).**
  - Change "new" to "not found in the repo (literature, e.g. the Illés-Pisinger 2001 tables, not checked)".
- **M3 (title).**
  - Change "exact census" to "census (complete at K = 7 except 20 classes; K = 8 mostly unresolved at T = 3-5 s)".
  - Note the deviation from the judgement's T = 600 s.
- **M4 (numbers).**
  - "28 primes" should be 33.
  - The 0.23 / -2.2 figures are for 199..397, not 200..397.
  - "1-80 s" should be "0.07-80 s".
  - Fix the calibration table cells:
    - x1, K = 8, [-20,-15): 28/119, not 28/116;
    - fixr, K = 8, [-2,-1): 66/131, not 66/128;
    - fixr, K = 8, [-1,0): 222/263, not 222/258.
  - Add the omitted bins:
    - x1, K = 7, below -20: 0/1827;
    - x1, K = 8, below -20: 1/52;
    - fixr, K = 7, below -4: 0/2045, and at 0.5 and above: 1/1;
    - fixr, K = 8, below -4: 0/69, and at 0.5 and above: 379/383.
- **M5 (§2 kr:3).**
  - Say that "6 orbits" is the dfs solution found, not a minimum.
  - Say that the eight kr:3 EXHAUSTED verdicts (313, 349, 359..389) have no second-solver confirmation: CP-SAT
    returned UNKNOWN at 300 s on 313.

## Not checked
- The 50 non-stored SOL sets.
- The CP-SAT side run at (337, 8, kr:6/7/18/45).
- Any literature.
