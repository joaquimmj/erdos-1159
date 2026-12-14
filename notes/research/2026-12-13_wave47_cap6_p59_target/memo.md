# Wave 47 — cap-6 target at p = 59 (W47-cap6-p59-target)

Status: research memo, reviewed (review.md); c(PG(2,59)) <= 6 SOLID (175 points, mu_12-invariant mixed torus, independently re-verified; previous best 7), non-discriminating between bounded and logarithmic C; no route. Review edits R1–R7 applied.

Question: is c(PG(2,59)) <= 6? Before this note the repo had a cap-7 set at 59 (A5, 195 points) and no cap-6 set at
59, 71 or 73. The A5, Klein, Hesse and C_d:C_3 cap-6 UNSATs at these primes are uncertified solver verdicts.

## 1. Result (SOLID): c(PG(2,59)) <= 6

- File `witnesses/p59_K6_gl2_12_0.txt`, 175 points.
  - sha256 `5a4fda18f988fcbdc0b075b7c9cbd963867e42998ce3de3f26cc89f32e47ce7b`.
- Every line of PG(2,59) meets it in 1 to 6 points. Line histogram:
  {1: 882, 2: 804, 3: 600, 4: 396, 5: 528, 6: 331} (sum 3541).
- Checkers (corrected count, review R3):
  - three checkers in `scripts/verify_all.sh` (log `out/verify_all.txt`): `src/verify.py` (line enumeration),
    `compute/sweep/verify_pairs.py` (pair counting) and `scripts/check_dual.py`, written for this note (it lists the
    p+1 lines through each point of S from an explicit basis of P^perp, and checks the incidence total |S|(p+1));
  - `compute/lsinv/verify_lines.py`, run separately (not in `verify_all.sh`; re-run in review and again when the review
    edits were applied: OK);
  - the reviewer's independent brute-force line enumeration (no repo code): same histogram, sha256 matches.
  - `check_dual.py` uses the same per-point pencil method as `verify_lines.py`, so those two are not independent in
    method.
- Symmetry: S is invariant under H = mu_12 < F_{59^2}^*. H acts on AG(2,59) = F_{59^2} by multiplication. As a
  subgroup of PGL(3,59) it is blockdiag(M^(3480/12), 1), with M a Singer cycle of GL(2,59). It fixes O = (0:0:1) and
  the line l_inf: z = 0. This is a subgroup of the mixed torus F_{p^2}^* of W26-alg-mixedtorus (spec `gl2:12:0` in
  `scripts/mygroups.py`). The structure, from `scripts/describe.py`:
  - |S| = 1 + 6 + 14·12, so 16 H-orbits:
    - O;
    - one H-orbit of 6 points on l_inf. H acts on l_inf through its image of order 12/gcd(12,58) = 6;
    - 14 affine H-orbits of size 12.
  - S is not invariant under the Frobenius of F_{59^2}, nor under mu_24 or mu_60.
- How it was found: `lsinv` weighted tabu search on the 301-orbit instance, seed 1, after 10.8 s. Six more seeds at
  20 s each failed (best = 1 or 2 violated line orbits), so such sets may be rare even inside this group (HEURISTIC:
  7 seeds give no rate estimate; review R7). `lsinv dfs
  count` found no solution in 90 s. The sweep also left gl2:12:1 (the Frobenius extension, 181 orbits) open: UNKNOWN.
- Consequence for the repo table: the best known cap at p = 59 drops from 7 to 6. Novelty: not found in the repo or
  the literature read (review R4). The Illés–Pisinger tables are still unread (Springer login wall, see wave 25).
  Related repo work: W43-p5-seed-lift already ran mu_r-torus SAT at p = 11..101 with the extra ε = 0 (tangent-free)
  constraint; that is a different constraint, so this is not a repeat.

The size 175 = 2.97p lies just below the window [3.0p, 3.3p] that the lens prescribes for unrestricted search. The
group search does not constrain the size.

## 2. Calibration (required before reading any miss)

| method | p = 37 | 41 | 43 | 47 | 53 | 61 | 59 (target) |
|---|---|---|---|---|---|---|---|
| unrestricted lsfull (flip + swap, window [3.0p, 3.3p]) | found, 0.0 s | found, 2.3 s (tuned) | found, 0.8 s | best 1–3 violated lines (35–100 s) | best 13 (120 s) | best 40 (120 s) | best 31 (300 s); best 32 from the A5 cap-7 seed (100 s) |
| lsinv ls, trivial group (`singer:1:0`) | | | | NOSOL (45 s) | | | |
| lsinv ls on C_3 Frobenius orbits (`singer:1:1`) | | | | NOSOL (753 orbits, 45 s) | | | UNKNOWN (1181 orbits, 150 s ls + 60 s CP-SAT) |
| group pipeline `ginst.py`, repo groups (octa, singer:37:1 / 7:1 / 13:1) | | | | octa 129 pts, singer:37:1 148 pts (< 0.2 s) | singer:7:1 154 pts | singer:13:1 195 pts | (swept before: SW-sweep, W22B) |
| group pipeline, families of this note | | | | gl2:6:1 (151), gl2:8:0 (149), gl2:12:0 (139) | mm:4 (211), gl2:24:0 (151), gl2:8:1, gl2:12:0 | gl2:8:{0,1} NOSOL (20 s); also NOSOL for all 18 admissible gl2 specs (d >= 8) at 67 and 79 | gl2:12:0 (175) |

All calibration hits were saved in `witnesses/` and pass the three checkers (`scripts/verify_all.sh`, output in
`out/verify_all.txt`).

Calibration reading:
- The group pipeline recovers the known cap-6 sets at 47, 53 and 61 in under a second.
- Unrestricted local search finds cap 6 easily up to p = 43. It fails already at 47, 53 and 61, where cap-6 sets
  exist. Its failure at 59 (31 violated lines) carries no information.

Tuning that mattered: the clause-weight smoothing period. With smoothing every 400 bumps the search fails at 41; with
smoothing every 10^4 bumps it succeeds at 41 and 43.

## 3. Searches at 59, 71, 73 (families not swept before)

Families (`scripts/mygroups.py`):
- `mm:m`: C_m x C_m = <diag(z,1,1), diag(1,z,1)>, no coordinate permutation.
- `mm2:m`: the same plus the transposition x <-> y.
- `aff:k`: the Frobenius group C_p : C_k = {t -> at+b, a in mu_k} < PGL(2,p), acting through the conic representation
  Sym^2 (the conic Y^2 = XZ is a union of orbits).
- `gl2:d:f`: mu_d < F_{p^2}^* (mixed torus); with f = 1 it is extended by the field Frobenius, giving the
  Frobenius-type C_d : C_2.
  - `gl2:d:0` is the W26 mixed-torus family. W26 ran it at 41, 53, 61, 73, 83, 101 (d = 12, 24 and d >= p/4), not
    at 59 or 71.
  - `gl2:d:1` is not found in the repo. For d | p+1, mu_d is the norm-1 part; an eigenvalue comparison (x, x^-1, 1)
    shows it is conjugate to the cyclic part of the conic stabiliser. With f = 1 it is then the dihedral cnd group of
    W22B, which was already swept. (UNCHECKED: the eigenvalue argument is a sketch; review R7.)
  - `gl2k:d:k` was dropped as a duplicate: diag(1,1,l) lies in the GL(2) Singer cycle, so gl2k:d:k = gl2:lcm(d,k):0.
    At p = 47 the orbit counts and witnesses are identical.
- `singer:1:1`: C_3 alone. N = p^2+p+1 is prime at 59 and 71, so there is no other Singer-normaliser subgroup.

Per spec: orbinc (repo) builds the instance, then lsinv ls (seed 1), lsinv dfs, and CP-SAT with 1 worker.
- p = 59: budgets 15/15/20 s, all 72 specs (`out/p59_newfamilies.txt`).
- p = 71, 73: budgets 10/10/15 s on the pruned list (`out/p71_p73_newfamilies.txt`).
- p = 71: an extra 3 seeds x 15 s on the admissible gl2 groups (`out/p71_gl2_multiseed.txt`).

Verdicts (solver verdicts on G-invariant sets only; no certificate; UNKNOWN/NOSOL = no evidence):

| p | SOL | EXHAUSTED / TRIVIAL_UNSAT | UNKNOWN / NOSOL | skipped (< 8 orbits or > 1500) |
|---|---|---|---|---|
| 59 | 1 (gl2:12:0) | 16 / 26 | 16: mm:2, mm2:2, gl2:{2:1, 3, 4, 5, 6, 8, 10}:{0,1}, gl2:12:1 | 13 |
| 71 | 0 | 19 / 14 | 17: mm:2, mm2:2, mm:5, gl2:{2:1, 3:1, 4, 5, 6, 8, 12, 15}:{0,1} (CP-SAT UNKNOWN); gl2:{8,12,15}:{0,1} also NOSOL with 3 more seeds, gl2:12:0 also NOSOL with 10 more seeds x 20 s | 6 |
| 73 | 0 | 21 / 5, plus gl2:6:1 INFEASIBLE (CP-SAT, 495 orbits) | 11: mm:{2,3,4}, mm2:{2,3,4}, gl2:2:1, gl2:3:1, gl2:4:{0,1}, gl2:6:0 | 6 |

### Admissibility lemma (SOLID; it restates the proof of Theorem T of W15-sq-lemmaP-thmT)
Let S be a (1..C)-set invariant under mu_d < F_{p^2}^* acting on AG(2,p). Put h = gcd(d, p-1). Then h <= C and
d/h <= C.

Proof.
- mu_h = mu_d ∩ F_p^* consists of homologies with centre O and axis l_inf. Lemma P (W15) gives h <= C. Directly: a
  line through O off the axis has its p-1 points other than O and the axis point split into mu_h-orbits of size h. If
  h > C, every such line meets S only in O or on l_inf, and then some line misses S.
- The image of mu_d in F_{p^2}^*/F_p^* has order d/h and acts semiregularly on the p+1 points of l_inf. So
  |S ∩ l_inf| is a positive multiple of d/h, and d/h <= C.

Consistency check (`scripts/admissible_check.py`; review R5):
- Command (from this directory): `python3 scripts/admissible_check.py 6 out/calib_newfamilies_p47_53_61.txt
  out/p59_newfamilies.txt out/p71_p73_newfamilies.txt`. It prints "checked 268 gl2/mm results: 0 contradictions; 0
  inadmissible specs left open" (124 + 68 + 76 lines). The draft's figure 254 is not reproduced by any combination of
  the saved logs (it was most likely taken from the calibration log before that job was stopped); 268 is the
  reproducible count. Adding `out/p71_gl2_multiseed.txt` gives 284, also with 0 contradictions.
- Over these results at p = 47, 53, 59, 71, 73, every inadmissible spec was closed by the solvers
  (TRIVIAL_UNSAT, EXHAUSTED or too few orbits). No inadmissible spec gave SOL.
- This is a code check of the pipeline, not new mathematics.

Admissible mixed-torus orders with d >= 6 at C = 6:
- 59: 6, 8, 10, 12;
- 61: 6, 8;
- 67: 6, 8, 12, 24;
- 71: 6, 8, 12, 15;
- 73: 6 only;
- 79: 6, 8, 10, 12, 15, 24, 30;
- 83: 6, 8, 12;
- 89: 6, 10, 12, 20;
- 97: 6 only;
- 101: 6, 8, 12, 15, 24;
- 103: 6, 8, 12, 24;
- 107: 6, 8, 12;
- 109: 6, 8, 10, 15, 20, 30;
- 113: 6, 12.

At p = 73 and 97 the family has no small-orbit member: d <= 6 gives > 800 orbits, where local search is weak (§2).

## 4. Extension: admissible gl2:d:f, d >= 8, at primes with no recorded cap-6 set
2 seeds x 20 s of lsinv ls per spec, f in {0, 1}, at p = 83, 89, 101, 103, 107, 109, 113 (`out/extension_gl2_p83_113.txt`).
Result: 39 NOSOL, 2 skipped (> 1500 orbits), no SOL. In addition gl2:12:0 (the type of the 59 hit, h = 2, e = 6)
had 10 more seeds x 20 s at 71, 83 and 107: NOSOL (`out/gl2_12_0_moreseeds_p71_83_107.txt`). No evidence of anything.
Also, for comparison: at p = 61, 67, 79, where cap-6 sets are known, every admissible gl2:d:f with d >= 8 gave
NOSOL in 20 s (`out/calib_gl2_p61_67_79.txt`). The family hits at 47, 53, 59 and misses at 61, 67, 79 under the same
budget, so it is a thin lottery and its misses carry no information.

## 5. What a cap-6 hit or miss means (data only)
- The hit at 59 is one more value of an upper bound. Every model in the repo predicts cap-6 sets at 59:
  - first-moment model threshold p_6 ≈ 79 (TRIED_LOG, first-moment entry: p_C = 11, 31, 79, 181, ... for C = 4, 5, 6, 7, ...);
  - the reproducible fit of the best known cap, 1.07 ln p + 1.4 ≈ 5.8 at p = 59 (W15 first-moment entry, C = 4..7;
    review R6). The 1.05 slope quoted in a draft is the model's fitted slope, not a cap formula;
  - the random-construction O(log p).

  So the hit does not discriminate between "C bounded" and "C ~ log p" (non-discriminating). It removes an apparent
  non-monotonicity of the table: best known caps over 41..79 now read 5, 5, 6, 6, **6**, 6, 6, 7, 7, 6 (p = 41, 43, 47,
  53, 59, 61, 67, 71, 73, 79).
- The holes at 59, 71 and 73 were holes of the search catalogue, not of the plane (HEURISTIC). These are exactly the
  primes in **47..80** where N = p^2+p+1 is prime (59, 71) or 3·prime (73), so the Singer-subgroup lottery has no
  tickets there (review R1). The heuristic does not extend below 47: 41 (N = 1723 prime) and 43 (N = 1893 = 3·631) also
  qualify, but cap 5 is known there and unrestricted local search still works (calibration up to 43). Every
  cap-6 set in the repo for 47..79 came from a Singer subgroup, the octahedral group, or (now) the mixed torus.
  - The mixed-torus ticket exists at 59 (h = 2, e = 6).
  - At 73 the family is nearly empty (only d <= 6).
  - At 71 the tickets d = 8, 12, 15 failed (NOSOL, no evidence).
- A miss (71, 73, the extension primes) means only that these searches failed. Unrestricted search is calibrated to
  fail from p = 47 on, and group searches are lotteries over orbit-union families.
- Trend of the best known cap vs p, from repo records as read plus this note:
  - c = 4 at p = 11; c = 5 at 13;
  - 5 at 17, 19, 23, 29, 31, 37, 41, 43;
  - 6 at 47..67 and 79 (59 now included);
  - 7 at 71, 73, 83..149 (several), and also at 163, 173, 191, 197;
  - 8 at most primes up to 461 (exceptions: no cap-8 set is known at 349, 367..389 or 401..457, where the best is 9;
    see W28-p4 / W25-cap8-401); 9 up to 1229.
  (Trend line corrected per review R2.)

  This is consistent with slow (log-type) growth of the best found cap, which is a property of the search methods.
  Nothing here bears on boundedness.

## 6. Labels
- SOLID: c(PG(2,59)) <= 6 (175 points; 3 checkers in verify_all.sh, verify_lines.py separately, and the reviewer's
  independent brute force). Calibration facts of §2 (reproducible with the scripts and seeds
  given). The admissibility lemma (a restatement; probably folklore).
- HEURISTIC: "the 59/71/73 holes reflect the catalogue" (supported by N's factorisation on 47..80 and by the hit; not a
  theorem; it fails as a pattern at 41, 43). "Such sets are rare inside the group" (7 seeds). UNCHECKED: gl2:d:1 ≅ cnd
  for d | p+1.
- NOT EVIDENCE: every UNKNOWN / NOSOL / DFS_TIMEOUT. EXHAUSTED / TRIVIAL_UNSAT / INFEASIBLE are solver verdicts on
  invariant sets only, without certificates (the inadmissible ones are also implied by the lemma).
- Nothing in this note uses that p is prime beyond the field arithmetic. ROUTE TO PROOF: no.

## 7. Other checks
- Prime powers (lens-neutral calibration of unrestricted search with the repo's `src/ls.c`, 12 s each,
  `out/unrestricted_q9_q27.txt`):
  - q = 9, C = 4: found;
  - q = 27, C = 6: found;
  - q = 27, C = 5: best cost 10;
  - q = 27, C = 4: best cost 22, although c(PG(2,27)) = 4 is known (two-graph construction).

  Unrestricted local search finds the structured optimum at q = 27 no better than at primes. The mixed-torus family
  needs prime p in this code (orbinc), so it was not run at q = 9, 27.
- Near-miss + asymmetric repair (`scripts/nearmiss.py` then lsfull) was tried once, at p = 53 with gl2:24:1. The
  invariant optimum has one line with excess 12, and lsfull did not repair it in 60 s. It was not pursued at 59
  (calibration negative).

## Files
- `scripts/lsfull.c`: unrestricted weighted local search (flip + swap moves, size window).
- `scripts/mygroups.py`: the new families.
- `scripts/ginst.py`: the group pipeline (orbinc + lsinv from compute/lsinv, CP-SAT).
- `scripts/nearmiss.py`: invariant near-miss by CP-SAT, as a seed for lsfull. One calibration run only: at p = 53
  gl2:24:1 the optimum leaves 1 line with excess 12, and lsfull did not repair it in 60 s.
- `scripts/check_dual.py`: third checker.
- `scripts/verify_all.sh`: runs the checkers on `witnesses/`.
- `scripts/describe.py`: orbit structure of a mixed-torus witness.
- `scripts/admissible_check.py`: the lemma vs the solver verdicts.
- `scripts/run_extension.sh`: §4.
- `witnesses/`: p59_K6_gl2_12_0.txt (the result) and the calibration sets at 47, 53, 61.
- `out/`: all RESULT logs.

Compute: at most two cores at nice 19, 06:51–08:05 UTC wall time (about 74 min), about 2.1 core-hours in all.
The calibration job at 53 was stopped by hand (a redundant family), so 61 was not run with the new families in that
job; §4 covers 61 for gl2.

## TRIED_LOG entry draft

### W47-cap6-p59-target — cap-6 search at p = 59 (then 71, 73): unrestricted LS + unswept groups
- **Wave / dir:** wave 47, 2026-12-13_wave47_cap6_p59_target
- **Direction:** YES (construction), upper bounds only
- **Method & exact parameters:**
  - Calibration at 37..61. Unrestricted `lsfull.c` (clause-weighted flip + swap moves, |S| in [3.0p, 3.3p], smoothing
    every 10^4 bumps, tenure 3) ran at 37, 41, 43, 47, 53, 61; repo groups via `ginst.py` (orbinc/lsinv) at 47, 53, 61.
  - Unrestricted at 59: 300 s random start, plus 100 s from the A5 cap-7 set.
  - Families not swept before:
    - mm:m = C_m x C_m monomial, mm2:m = the same plus a transposition;
    - aff:k = C_p : C_k on the conic;
    - gl2:d:f = mixed torus mu_d < F_{p^2}^* (f = 1 adds the Frobenius: C_d : C_2);
    - singer:1:1 = C_3 alone (N is prime at 59 and 71).
  - Solvers: lsinv ls / dfs and CP-SAT with 1 worker. Budgets 15/15/20 s at 59 (72 specs), 10/10/15 s at 71, 73 on
    the admissible list.
  - Extension: admissible gl2:d:f with d >= 8 at 83, 89, 101, 103, 107, 109, 113 (2 x 20 s). gl2:12:0 got 10 more
    seeds at 71, 83, 107.
  - Checkers: src/verify.py, verify_pairs.py, verify_lines.py, and a new check_dual.py.
- **Outcome:**
  - SOLID: c(PG(2,59)) <= 6.
    - 175 points, invariant under mu_12 of the mixed torus (spec gl2:12:0): O, plus one 6-point orbit on l_inf, plus
      14 affine orbits of size 12.
    - Line histogram {1: 882, 2: 804, 3: 600, 4: 396, 5: 528, 6: 331}; 3 checkers in verify_all.sh plus
      verify_lines.py and the reviewer's independent brute force OK; sha256 5a4fda18…47ce7b.
    - Found by lsinv ls seed 1 in 10.8 s; 6 other seeds failed (HEURISTIC: may be rare).
    - Not found in the repo or the literature read; Illés–Pisinger still unread. Cf. W43-p5-seed-lift (mu_r torus with
      ε = 0, a different constraint).
  - Calibration:
    - Unrestricted LS finds cap 6 up to p = 43 but fails at 47 (1–3 violated lines), 53 (13) and 61 (40). At 59 it
      reached 31, so it carries no information there.
    - C_3-orbit LS fails already at 47.
    - The group pipeline recovers the known cap-6 sets at 47, 53, 61 in < 1 s.
    - The mixed torus hits at 47 (3 groups) and 53 (mm:4 too) but misses at 61, 67, 79 (20 s/spec).
  - 71 and 73: no SOL. UNKNOWN/NOSOL on the large-orbit specs. gl2:6:1 at 73 INFEASIBLE (CP-SAT, uncertified).
  - Extension 83..113: 39 NOSOL, no SOL.
  - Admissibility lemma (restates W15 Theorem T's proof): gcd(d, p−1) <= C and d/gcd(d, p−1) <= C. All 268 gl2/mm
    verdicts in the three family logs are consistent with it (0 contradictions; the draft's 254 was not reproducible).
  - Trend: best known cap is now 6 at every prime 47..67 and at 79; 7 at 71, 73. Within 47..80 the 59/71/73 holes
    coincided with N prime or 3·prime (no Singer subgroups), i.e. with the catalogue (HEURISTIC; 41 and 43 also have N
    prime / 3·prime but cap 5 is known there).
- **Why it stopped:** Budget (90 min, 2 cores). The hit answers the lens question at 59.
- **Untried variants:**
  - gl2:12:0-type groups (h = gcd(d, p−1) = 2, e = 6) with many seeds or longer runs at 71, 83, 107, 131, ... (only
    13 x 20 s per prime so far).
  - gl2:12:1 at 59 (181 orbits, UNKNOWN at 20 s CP-SAT).
  - Mixed-torus groups at prime powers (needs an orbinc for F_q).
  - Unions of mu_d-orbits with a second, conjugate mixed torus (two antiflags).
  - Certificates for the 73 INFEASIBLE / EXHAUSTED verdicts.
  - Cap 5 at 59 with the same family (admissible needs h, e <= 5: d in {2..5, 8, 10}).
  - The lens asked "does a cap-6 hit change anything?": no, by itself (see §5).
- **ROUTE TO PROOF:** no. This is an upper bound at one prime, from a known small-group family at an untried prime; it
  is predicted by every growth model and does not separate bounded from logarithmic C.
