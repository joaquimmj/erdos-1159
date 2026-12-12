# Wave 24, Lead A (kcensus): census (complete at K = 7 except 20 classes; K = 8 mostly unresolved at T = 3-5 s) of the split-torus family K_r, primes 101..400, cap 7 and cap 8

Scope: this memo is about the family K_r = <diag(g, g^r, 1)> only (cyclic, order p-1, one r per class of
`compute/lsinv/groups.py kr_classes`). It proves nothing about c(PG(2,p)). A missing K_r solution says nothing
about sets that are not K_r-invariant.

Run: local, 4 cores, about 75 min of wall time. Solver: `compute/lsinv/lsinv.c` in `dfs 0` mode (complete search),
built outside the repo. Instances come from `build_instance.py` and orbinc, both unchanged. Raw tables, scripts
and instances are in scratch:w24/kcensus/ (res0_pilot.txt, res1.txt, res2.txt, res3.txt, census_full.csv,
fm_all.txt, cpsat_res.txt, ver_new.txt, ver_old.txt).

## 1. The class list is complete for the family (proved, short)
- **The gcd filter is exact.** `kr_classes` drops r with gcd(r, p-1) > K or gcd(r-1, p-1) > K. Such an r has no
  cap-K invariant blocking set (this is wave 9 L2). The argument:
  - Let d = gcd(r-1, p-1). The non-side lines through the vertex (0,0,1) are permuted by y/x -> g^{r-1} y/x. So the
    stabiliser of such a line ℓ is the subgroup of order d, {diag(t, t^r, 1) : t^{r-1} = 1} = {diag(t, t, 1)}.
  - That stabiliser acts on the p-1 points of ℓ outside the two sides through (0,0,1) by (a, b, s) -> (a, b, s/t).
    It acts semiregularly there. So for an invariant S, |S ∩ ℓ| off the triangle is a multiple of d.
  - If d > K, S contains no point of ℓ off the triangle. Every point off the triangle lies on such a line, so
    S is contained in the three sides.
  - Each side is a line, so it holds at most K points of S, and |S| <= 3K <= 24. But a blocking set has at least
    p + sqrt(p) + 1 > 24 points. So there is no solution.
  - For gcd(r, p-1) > K, the same argument works at the vertex (1,0,0), whose pencil is permuted by z/y -> g^{-r} z/y.
- **The range is complete.** r runs over 2..p-2. That is every residue mod p-1 except 0 and 1, and those two have
  gcd = p-1 > K. The group does not depend on the primitive root g: it is {diag(t, t^r, 1) : t in F_p^*}.
- **Equal canonical forms give isomorphic instances.** `kr_canon` takes the minimum, over the 6 coordinate
  permutations, of the exponent set {(i, ri)}. Each map is a projective coordinate permutation followed by
  normalising the third coordinate to 1 (e.g. swapping x and z sends (i, j) to (-i, j-i)). So equal canon means the
  groups are conjugate by a permutation matrix. The orbit-incidence instances are then isomorphic, and so are their
  solution sets. One r per class therefore loses nothing.
- **Caveat on what "the family" means.** Cyclic subgroups diag(t^a, t^b, 1) of order p-1 in which none of a, b, a-b
  is a unit mod p-1 are not of the form K_r. In every such group all three vertex-pencil stabilisers are
  nontrivial. They are outside this census.

## 2. Census (3017 instances at K = 7, 3114 at K = 8; 53 primes, every prime in 101..397)
The per-instance timeout T was tiered, to cover every prime within the budget:
- **K = 7:** T = 60 s for all instances.
- **K = 8:** T = 5 s for p <= 251 and T = 3 s for p >= 257.
- Earlier pilot runs (identical solver and instance files) at T = 60 s for p = 211 and 307 are merged in.
- kr:3 at the primes where it had timed out was rerun with T = 120 s.
- **Deviation:** the judgement set T = 600 s for local runs. All tiers here are far below that (K = 8 at only 3-5 s),
  so the K = 8 timeouts are not resolved verdicts.

| K | SOL | EXHAUSTED | TRIVIAL_UNSAT | DFS_TIMEOUT |
|---|---|---|---|---|
| 7 | 44 | 2949 | 4 | 20 (T = 60 s; kr:2 at every p >= 307, kr:3 at 347, 353, 383, 389) |
| 8 | 838 | 254 | 0 | 2022 (1729 at T = 3 s, 287 at T = 5 s, 6 at T = 60 s) |

- **Consistency checks:**
  - Every K = 7 SOL is also SOL at K = 8 (44/44).
  - No K = 8 EXHAUSTED class is SOL at K = 7.
  - No class got conflicting verdicts across passes.
- **Last p with a SOL:**
  - **K = 7: p = 197** (kr:19, kr:68; 786 points).
    - SOL primes: 101, 103, 107, 109, 113, 127, 139, 149, 173, 197.
    - Every K = 7 class at the 33 primes 199..397 is resolved (EXHAUSTED or TRIVIAL_UNSAT), except the 20 timeouts
      listed in the table, all of them kr:2 or kr:3.
    - So, group-only: apart from those 20, no K_r-invariant cap-7 blocking set exists at any prime in 199..397.
  - **K = 8: p = 397** (kr:3, the known wave-23 set).
    - Every prime in 101..353 has a K = 8 SOL, except 349.
    - No SOL was found at 349, 359, 367, 373, 379, 383 or 389. Almost all of those classes timed out at 3 s, so
      this is **not evidence** that none exist.
- SOLs are found fast: at K = 8, a SOL took a median of under 0.01 s, and a cap-8 EXHAUSTED took 0.07-80 s at p >= 300.

### kr:3 at K = 8 (step 6)
- SOL at every prime 101..347, and at 353 and 397, except 313. The solution dfs found always has 6 orbits; this is
  the dfs solution found, not a proven minimum number of orbits. The size is always 4p - 2 (for example,
  101: 402, 307: 1226, 397: 1586).
- **EXHAUSTED** (T = 120 s): 313 (38 s), 349 (51 s), 359 (68 s), 367 (56 s), 373 (55 s), 379 (56 s), 383 (78 s),
  389 (80 s).
  - These eight EXHAUSTED verdicts have no second-solver confirmation: CP-SAT returned UNKNOWN at 300 s on 313.
- With the known pair (397 SAT, 401 EXHAUSTED), kr:3 is irregular: SAT at 397, none at 389 or 313.

## 3. Verification of SOLs (step 3)
- **What was checked:** the smallest SOL per (p, K), 56 sets in all. Each was expanded to points
  (`build_instance.expand`), and its size was checked against the orbit sizes.
  - All 56 pass `compute/lsinv/verify_lines.py` and `compute/sweep/verify_pairs.py`.
- **Witnesses not found in the repo.** Six of the 56 are not found in the repo (literature, e.g. the Illés-Pisinger
  2001 tables, not checked): no repo witness with K' <= K exists at that p. These are cap 8 at
  p = 151, 157, 167, 179, 181, 193, all kr:3, with 602, 626, 666, 714, 722 and 770 points.
  - These six also pass `src/verify.py` and the scratch independent checker (`python3 -I scratch:indep_check.py`):
    four checkers, all OK.
  - They are in witnesses/, with SHA256SUMS.
  - **Solid:** c(PG(2,p)) <= 8 at those six primes. This is weaker than the known cap-7 results at many nearby primes.
- **Not done:** `src/verify.py` and the independent checker were not run on the other 50 sets. All 50 are at
  (p, K) pairs that already have a repo witness at the same or a better cap, so they are not stored.

## 4. Independent cross-check of EXHAUSTED (step 4)
- **Solver:** CP-SAT (ortools 9.15, 1 worker), on the same instance files, with model 1 <= Σ w x <= K per line orbit
  (scratch:w24/kcensus/cpsat.py).
- **Agreement 9/9:** INFEASIBLE agrees with lsinv EXHAUSTED on all nine instances:
  - (307, 8, kr:6/11/42), 1.4-7 s;
  - (367, 8, kr:80/104);
  - (389, 8, kr:94);
  - (397, 7, kr:5/7/101), each < 0.2 s.
- **Extra verdicts (group-only):** in a short side run over the K = 8 timeouts, with a 15 s limit each, CP-SAT also
  proved INFEASIBLE for (337, 8, kr:6/7/18/45). These four are dfs timeouts in census.csv.
- CP-SAT was UNKNOWN on the other 24 tried. It is no faster than dfs on the hard cap-8 instances.

## 5. Per-instance first moment (step 5): heuristic, not evidence
**Models.** Two models were computed:
- **x1 (asked for).** Usable orbits (all line counts <= K) are chosen independently with probability ρ.
  - log E = max over ρ of [n_u·h(ρ) + Σ_j ln P_ρ(1 <= X_j <= K)].
  - P_ρ is exact per line orbit: a DP over the orbits meeting the representative line.
  - **Approximation:** the line orbits are treated as independent.
- **fixr (wave 22).** The same, with a uniformly random r-subset of the usable orbits, summed over r.
- Both are in census.csv: log10E_x1, rho_star, log10E_fixr.

**Calibration.** The fraction of SOL is taken among resolved instances. Timeouts are excluded, so at K = 8 the
fractions are biased upward.

| log10 E_x1 | < -20 | [-20,-15) | [-15,-10) | [-10,-5) | [-5,0) |
|---|---|---|---|---|---|
| K = 7 SOL / resolved | 0/1827 | 1/500 | 13/418 | 26/248 | 4/4 |
| K = 8 SOL / resolved | 1/52 | 28/119 | 198/256 | 442/496 | 169/169 |

| log10 E_fixr | < -4 | [-4,-3) | [-3,-2) | [-2,-1) | [-1,0) | [0,0.5) | >= 0.5 |
|---|---|---|---|---|---|---|---|
| K = 7 SOL / resolved | 0/2045 | 2/344 | 7/214 | 9/234 | 10/103 | 15/56 | 1/1 |
| K = 8 SOL / resolved | 0/69 | 7/59 | 30/45 | 66/131 | 222/263 | 134/142 | 379/383 |

- **Headline: x1 is useless here.** It underestimates by 5-15 orders of magnitude: SOLs occur at E_x1 = 10^-15.5
  (K = 7) and 10^-22 (K = 8). This is the wave-22 "few-orbit lottery" again: the solutions found have 5-7 orbits.
- **fixr: ranking only.** SOL fraction increases monotonically with E_fixr (ranking only). E is not a calibrated
  count. Solutions come in T/K_r-orbits of size up to p-1, and exact counts at (101,7,kr:3) and (197,7,kr:19) are
  700 and 196, against E_fixr = 3.3 and 0.004.
  - For the record (not to be read as count comparisons): at K = 7, the sum of E_fixr over 101..199 is 136; over
    199..397 it is 0.23 (max log10 E_fixr = -2.2). At K = 8, E_fixr sums to 9.9 over 300..397 (4.7 on resolved
    classes).
- None of this is evidence about c(PG(2,p)).

## Summary by strength
- **Solid:**
  - six verified cap-8 sets not found in the repo (literature, e.g. the Illés-Pisinger 2001 tables, not checked;
    p = 151, 157, 167, 179, 181, 193; 4 checkers);
  - the gcd filter and class canonicalisation are exact (section 1).
- **Group-only (solver verdicts, no certificate; 9/9 CP-SAT agreement on a sample):**
  - no K_r-invariant cap-7 set at p = 199..397, except the 20 timed-out classes (kr:2, kr:3);
  - kr:3 has no cap-8 set at 313, 349, 359..389;
  - 254 K = 8 classes are EXHAUSTED.
- **Not evidence:**
  - the 2022 K = 8 DFS_TIMEOUTs, in particular "no cap-8 K_r SOL at 349, 359..389";
  - all first-moment numbers (E_fixr gives a ranking only; it is not a calibrated count).
- **Not done:**
  - K = 8 at T >= 120 s (the budget allowed only 3-5 s per class);
  - src/verify.py on the 50 non-stored SOL sets;
  - Lead A step 5 (krm).
