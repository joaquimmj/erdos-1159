# Wave 23 review: `compute/lsinv/` (build) and the local run at 199 <= p <= 397

Date: 12 December 2026. Not committed. Adversarial review: every claim was recomputed where possible, with code
written for this review (`scratch:w23rev/`: `mycheck.c`, `orbcheck.py`, `grpcheck.py`, `fuzz.py`, `brute.py`,
`cpx.py`, `cpenum.py`, `ver_one.sh`; scratch = the session scratchpad, not committed).

## Bottom line
- **Solid.** All 34 cap-8 witness files of the local run (27 primes, 199..397) pass five checkers: `src/verify.py`,
  `compute/sweep/verify_pairs.py`, `indep_check.py`, `compute/lsinv/verify_lines.py`, and a new C checker written
  for this review. The same holds for the two cap-7 sets in the repo (p = 173, 197). So c(PG(2,p)) <= 8 at those
  27 primes. Whether these are new is not known: the Illés–Pisinger tables are still unread.
- **Not evidence.** No cap-7 set was found at any p in 199..397. That is a failed search, made mostly of local-search
  timeouts. It does not show that cap-7 sets are absent there.
- **`compute/lsinv` is correct and safe.** It may be committed and dispatched after the small fixes listed at the
  end. Two of those fixes concern how results are read, and one concerns coverage (the K_r family is missing).

## 1. Review of `compute/lsinv/`

### 1.1 Re-verification of claimed SATs: independent of the search — CONFIRMED
- `run.sh` checks every witness file with three things:
  - `verify_lines.py`: pure stdlib, shares no code with the search;
  - the repo's `compute/sweep/verify_pairs.py`;
  - `src/verify.py`, for p <= 260 only.
- `driver.py` writes the points from a BFS expansion. It asserts that the expanded size equals the sum of the orbit
  sizes. That assert is a consistency check, not a verification, and is not presented as one.
- Every verifier reads the plain `x y z` file, and the WITNESS log line carries the full coordinates.
- Test: I re-checked the WITNESS line of my own test run (below) after parsing it back from the log. My checker
  printed OK. So the log alone is enough to recover and re-verify a witness.
- Reading of `verify_lines.py`:
  - each point's pencil comes from a basis of its dual line;
  - the 2-dimensional span is listed as u + t·w for t in F_p, plus w itself, which gives p+1 lines, asserted
    distinct;
  - it double-counts incidences, then checks min >= 1 and max <= C.
  - Correct.

### 1.2 Instance builder (orbits and incidences) — CONFIRMED at p = 43 and p = 211
`orbcheck.py` is my own code. The only thing it takes from the code under test is the generator matrices. It:
- normalises points differently (last nonzero coordinate = 1);
- moves lines as point sets, as the join of the images of two of their points, rather than by cofactor matrices;
- computes the incidence row of every line, not just one per orbit, and asserts that it is constant on each line
  orbit;
- compares orbit sizes and the multiset of rows with the instance file.

Results:
- **p = 43:** 14 specs, all match. These were tetra, octa, hesse, hesse_sub, klein, torus:3/6, toruscyc:3/6,
  singer:3:0/1, singer:631:0/1 and singer:1893:0.
- **p = 211:** 16 specs, all match: tetra, icosa, hesse, hesse_sub, klein, torus:3/5/6, toruscyc:5/6,
  singer:93:1, 111:1, 403:0, 1443:1, 3441:0 and 37:0. In each case nP = nL.

The groups were checked separately by `grpcheck.py`:
- At p = 43 and 211, every spec of order <= 20000 has a PGL closure order equal to its nominal order. This used my
  own BFS over projectively normalised matrices.
- At p = 43, 211, 397 and 997:
  - the Singer matrix has order exactly p^2+p+1 in PGL(3,p);
  - the Frobenius matrix F has F^3 scalar and F M F^{-1} = M^p, so it normalises the cycle.
- The new speed-up skips norms a that are cubes when p = 1 mod 3. This is valid: the norm of a generator of
  GF(p^3)*/GF(p)* generates GF(p)*/(GF(p)*)^3, so it is never a cube. The search order is otherwise that of gsweep.

### 1.3 Solver `lsinv.c` — CONFIRMED, with one documentation error
- **`dfs` is complete for existence (proof by reading).** Take any solution S. The branch that always picks the
  first candidate lying in S keeps chosen ⊆ S and excluded ∩ S = ∅, so every candidate fits. It reaches a node with
  all rows blocked and returns a subset of S, which is itself a solution. Pruning is sound in two places:
  - the `break` once a row has load 0 and no open orbit left;
  - the exclusion of `bad` orbits.
- **Fuzz test.** 600 random instances with up to 14 variables, of which 269 were satisfiable. Compared with brute
  force, `dfs` gave 0 false SOL, 0 false EXHAUSTED and 0 timeouts; `ls` gave 0 false SOL.
- **Against CP-SAT (OR-tools 9.15) on real instances:**
  - p = 199, cap 7: hesse and torus:6 are INFEASIBLE in CP-SAT and EXHAUSTED in lsinv.
  - p = 211, cap 7: hesse, torus:6, singer:93:1 and singer:111:1 are INFEASIBLE in CP-SAT and EXHAUSTED in lsinv.
    Klein is EXHAUSTED in lsinv; CP-SAT timed out at 60 s.
  - p = 211, cap 8: torus:6 is INFEASIBLE in both. Hesse, singer:93:1 and singer:111:1 are SAT in both.
- **Documentation error: `count` does not count all solutions.** It counts the leaves of the branching. A solution
  that strictly contains a leaf, with the extra orbits still open, is never counted. Against brute force at p = 43:

  | instance | brute force | `count` |
  |---|---|---|
  | klein, cap 8 | 22 | 16 |
  | toruscyc:6, cap 8 | 65 | 13 |
  | hesse, cap 10 | 10 | 6 |

  Existence (zero or nonzero) always agreed. The specific numbers in the build report are nevertheless right:
  CP-SAT full enumeration gives 2 solutions for singer:127:1 and 182 for singer:127:0 at p = 107, as reported. So
  the counts are correct in those cases, but the README and header wording ("counting all solutions") is wrong in
  general. The driver never uses `count`.

### 1.4 Run contract against `.github/workflows/compute.yml` and `compute/sweep/run.sh`
These items match:
- the call `bash compute/<name>/run.sh <chunk> <chunks>` from the repo root;
- chunk i reads line i+1 of `params.txt`, and `<chunks>` is ignored (as in sweep);
- `mkdir -p out`, and "no params" ends with exit 0;
- results are printed to the log (the WITNESS line has full coordinates; SHA is printed);
- the script is pipefail-safe: verifier failures sit inside `$(...)` and the driver call has `|| echo`;
- `tools=no` is enough, since only gcc and python3 are used and there is no numpy or `$TOOLS`.

My own run used a copy of the repo layout and the real `run.sh`, with `set -o pipefail` and tee as in the workflow:
- **chunk 0:** `199 7 300`, a real params line with the budget cut from 18000 to 300. It built 15 instances in 1 s
  and settled 6 groups: 4 Singer groups trivially, plus hesse and torus:6 EXHAUSTED. The other 9 timed out, and it
  printed NOT_FOUND at 300 s. This matches the build report.
- **chunk 1:** `211 8 300`. It found singer:111:1 in 1 s (777 points). All three run.sh verifiers printed OK, and so
  did indep_check and my checker. sha256 866a0f0c...c765.
- **chunk 2:** printed "no params" and exited 0.

**One deviation from the workflow's stated evidence standard.** The standard is "SAT only with src/verify.py OK",
but run.sh skips `src/verify.py` for p > 260. The skip is reasonable: `src/verify.py` enumerates p^3 vectors and
then N·|S| products. Measured, all five checkers together took 207 s at p = 397. By that scaling, `src/verify.py`
alone needs roughly 1 hour at p = 997; that figure is an estimate, not a measurement. Even so, a hit at p > 260
would show only two verifiers OK in the log. The README says so, but it must also say plainly that such a hit is not
"solid" until `src/verify.py` has been run offline on the WITNESS coordinates. See the fixes at the end.

Two smaller points:
- `FOUND` and `SUMMARY ... FOUND` are printed before verification. Someone grepping SUMMARY could count an
  unverified hit. This is cosmetic, because the VERIFY lines follow in the same log.
- **Timing.** The driver counts build time inside the 18000 s budget. A process still running is killed 30 s after
  the deadline. Verification needs about 1 minute at p = 997 with `src/verify.py` skipped. Total: about 302 min out
  of 355. OK.

### 1.5 Safety on a public repository — CONFIRMED
- **No network calls.** A grep for urllib, socket, requests, http, curl, wget, pip and git finds nothing.
- **No third-party code.** Everything is new or copied from repo files (gsweep, groups3, ls2.c).
- **Tool or attribution mentions:** none (case-insensitive grep over all files).
- **Writes:**
  - `out/p<p>/` (the witness files);
  - the two compiled binaries and `__pycache__/` inside `compute/lsinv/`, all covered by `.gitignore`;
  - a `tempfile.mkdtemp` directory and temporary `.gens` files in the system temp directory. Both are removed at the
    end, except if the driver crashes. That is harmless on a runner.
- **No binaries in the directory now.**

## 2. Re-verification of every reported witness

All 36 files pass all five checkers: `src/verify.py`, `verify_pairs.py`, `indep_check.py` (`python3 -I`),
`verify_lines.py` and my `mycheck.c`.
- **My checker** lists all p^2+p+1 lines and gets the p+1 points of each from cross products. Before use it was
  checked to FAIL on a truncated set and on a set with one point added.
- **Checksums:** the sha256 sums in `scratch:w23/local/wit/SHA256SUMS` match (the same files are now copied to `witnesses/`).
- **Sizes:** every size in the memo's table matches.
- **The two p = 283 files** (singer:1101:1 and singer:367:1) are the same 1101-point set, as the memo says.
- **The p = 211 cap-8 set** found by my lsinv test run is a different set (another singer:111:1 set, 777 points).
  It is also verified.

Per-file results (p, K, spec, |S|, verdict):
- **cap 8, all OK on 5 checkers:**
  - 199 toruscyc:6 (777);
  - 211 singer:111:1 (777), singer:39:1 (819), singer:93:1 (837);
  - 223 torus:6 (777);
  - 227 singer:73:1 (876);
  - 229 singer:291:1 (873), singer:97:1 (873);
  - 233 kr:3 (930);
  - 239 toruscyc:7 (934);
  - 241 toruscyc:6 (921);
  - 251 kr:3 (1003);
  - 257 singer:61:1 (976);
  - 263 singer:109:1 (981), singer:91:1 (1092);
  - 269 singer:151:1 (906);
  - 271 kr:3 (1082);
  - 277 kr:3 (1107);
  - 281 singer:109:1 (981);
  - 283 singer:1101:1 (1101), singer:367:1 (1101), singer:73:1 (1022);
  - 293 kr:3 (1170), krmu m4 r9 (1171);
  - 307 singer:129:1 (1161);
  - 311 kr:3 (1242);
  - 313 kr:22 (1251);
  - 317 kr:3 (1266);
  - 331 kr:3 (1323);
  - 337 singer:129:1 (1290);
  - 347 kr:3 (1387);
  - 353 kr:3 (1411);
  - 359 singer:499:1 (1497);
  - 397 kr:3 (1587).
- **cap 7, already in the repo, OK on 5 checkers:**
  - p = 173 (691 points);
  - p = 197 (787 points).

## 3. Claims, one by one

### Build report
| Claim | Verdict |
|---|---|
| Every SAT is re-verified by code independent of the search | CONFIRMED. At p > 260 only 2 verifiers run in the job (see 1.4) |
| Orbits and incidences are correct | CONFIRMED at p = 43 (14 specs) and p = 211 (16 specs) with independent code |
| Same Singer matrix as gsweep; the cube skip is safe | CONFIRMED. The skip is proved valid; the Singer order was checked at p = 43, 211, 397 and 997 |
| Contract matches compute.yml and sweep/run.sh | CONFIRMED, except the `src/verify.py` evidence-standard gap for p > 260 |
| Complete search matches lead C's counts (2, 1, 1, 1, 1, 2), and 182 for singer:127:0 | CONFIRMED for 2 and 182 (CP-SAT enumeration). But `count` is only a lower bound in general (README wording REFUTED) |
| Re-finds the known sets at p = 41, 163 and 191 | Not re-run by me. The p = 211 path was exercised instead and is CONFIRMED |
| p = 199, 10 min: hesse and torus:6 exhausted | CONFIRMED (CP-SAT also INFEASIBLE). This is about those groups only |
| p = 199 NOT_FOUND | Correctly labelled: not evidence |
| p = 997: 18 groups exhausted | UNVERIFIED (not re-run). It is about those groups only, with no certificate |

### Local-run report and `memo_local.md`
| Claim | Verdict |
|---|---|
| Verified cap-8 sets at 27 primes in 199..397 (34 files) | CONFIRMED (5 checkers each) |
| Largest prime with a verified cap-7 set is 197, before and after | CONFIRMED as far as I could check (repo grep: the p211 "C7" file in wave 12 is a thinned structure, ρ = 0.5, not PG(2,211); the Q47/Q53 files are order 47 and 53). Not an exhaustive audit of every directory |
| No cap-7 set at 199..397 | True as a report of failed searches. Not evidence of absence (mostly local-search timeouts, plus group-only UNSAT verdicts) |
| "The exact K_r scan (all r classes) ... found no cap-7 set" (memo) | **REFUTED as worded.** `kr.py` is the `ls2` local search; the logs say `NOTFOUND_LS`. Only `krmu` (the μ_m-coset slice) is exact. The build-style report gets this right; the memo does not |
| Lead C's ≤3-orbit check covers 199..397 | Weak. The wave-22 C review confirmed it only on spot checks (193, 197, 199, 211), and it is restricted to some groups with 8 ≤ n ≤ 300 |
| "if anything the cutoff is earlier (about 200)" | **Overclaim.** This infers a cutoff from failed incomplete searches. Delete it, or state it as an observation about these searches |
| "A first-moment model ... would put the cap-8 cutoff later" | UNVERIFIED. No cap-8 model was computed. Label it as a guess, or compute it |
| Cap 8 to 397 does not contradict the model | Fair, as a statement about a model (not a theorem) |
| 1.5 ln 400 ≈ 9.0; 1.47 ln 400 ≈ 8.8 | Arithmetic CONFIRMED. These are fits, not predictions with error bars |
| The two runs together exceeded the 45-minute budget | Disclosed. Fine |

## 4. Go / no-go

**Commit `compute/lsinv`: GO** after fixes 1–3 below, which are wording only.

**Dispatch `name=lsinv`, `chunks=40`, `tools=no`: GO after fixes 1–4.** Fix 4 is not about safety or correctness.
Without it, though, the run leaves out the family that produced the two largest known cap-7 sets (p = 173, 197) and
12 of the 27 new cap-8 hits.

Required fixes:
1. **README and `lsinv.c` header.** Replace "counting all solutions" with: "counts the solutions reached as leaves
   of the branching (a lower bound on the number of invariant solutions; exact for existence)".
2. **README "What the outputs mean", and the run.sh comment.** Say that for p > `VERIFY_PY_MAXP` a witness is only
   "two verifiers OK", and is not solid until `src/verify.py` has been run offline on the WITNESS coordinates (about
   1 hour at p ≈ 1000, an estimate). Better still, set `VERIFY_PY_MAXP` to about 500 by default: that costs roughly
   5–10 min of the 55-min slack (also an estimate).
3. **driver.py.** Print `FOUND_UNVERIFIED` (or similar) in the `SUMMARY` line, so that a grep of SUMMARY lines
   cannot be read as a verified result. Alternatively, move the final SUMMARY verdict into run.sh after the
   verifiers.
4. **Add the split-torus family `kr:r`** (generator diag(g, g^r, 1) with g a primitive root; one spec per r class
   under the 6 coordinate symmetries, as in `kr.py`'s `canon`). Put it in `groups.candidate_specs`, ordered right
   after the Singer subgroups with Frobenius. That family is cyclic of order p−1, so p^2+p+1 ≈ p·(p+2) gives about
   p+2 orbits per instance, which is in lsinv's fast range. Re-run this review's orbit check (`orbcheck.py`) on one
   kr spec at one prime before dispatching.

The memo `memo_local.md` should also be corrected before it is committed: the K_r scan was a local search, not exact,
and the "cutoff about 200" sentence should go (see section 3).
