# Review of wave 25 (cap-8 search at the 19 primes 401..509)

Date: 12 December 2026. Adversarial review of `memo.md` and `witnesses/` in this directory. Nothing in the memo was
taken on trust. Review scripts and outputs are in scratch:w25rev/ (linechk.py, invchk.py, indep_inst.py, bin/).
The search logs that were re-tallied are in scratch:w25/logs/.

## What was checked
1. **SHA256SUMS.** `sha256sum -c SHA256SUMS` gives OK for `p461_K8_singer_571_1.txt`
   (bf65bb08dc58c5a92890a3bbdf633012cd67622d94ff5186e8da4d0c4fa2203e).
   - The file has 1713 lines, all plain `x y z`.
   - It is byte-identical to the driver output scratch:w25/out/p461/p461_K8_singer_571_1.txt.
2. **Independent line checker** (scratch:w25rev/linechk.py, numpy, shares no code with the repo). It
   checks the following.
   - Coordinates are in range and the 1713 points are projectively distinct.
   - It enumerates all p^2+p+1 = 212983 lines of PG(2,461) as (1,b,c), (0,1,c), (0,0,1) and counts the points on
     each line by a dot product mod p.
   - Result: min 1, max 8, histogram {1: 23982, 2: 46251, 3: 34260, 4: 44538, 5: 18843, 6: 26266, 7: 8565,
     8: 10278}. This is identical to the memo.
   - Negative controls behave as expected. Dropping the last point gives FAIL (an uncovered line). Adding (1,1,1),
     which is not in the set, gives FAIL.
   - I also re-ran the repo checkers. `compute/lsinv/verify_lines.py` and `compute/sweep/verify_pairs.py` both give
     OK with the same histogram. The `src/verify.py` result is given under "src/verify.py re-run" below.
3. **Group invariance** (scratch:w25rev/invchk.py). It rebuilds `singer:571:1` at p = 461 with
   `compute/lsinv/groups.py` `gens_for`.
   - closure_order of the generators is 1713, which equals the nominal order 571*3.
   - Every generator maps every point of S into S (0 images outside S).
   - The orbit of one point of S under the generators is exactly S (1713 points). So S is a single regular orbit, as
     claimed.
4. **lsinv re-runs.** I rebuilt fresh binaries from the repo sources in scratch:w25rev/bin/ and made fresh instances
   with `build_instance.py`. Each instance was solved with `lsinv inst K 1 600 dfs 0`.
   - FOUND (461, K=8, singer:571:1), nP = 125: `SOL 113`, 2 nodes, 0.00 s. This is the same orbit index as the
     driver log (orbits=[113]).
   - EXHAUSTED (431, K=8, singer:397:1), nP = 157: `EXHAUSTED maxsel=0`, 78 nodes.
   - EXHAUSTED (499, K=8, singer:327:1), nP = 255: `EXHAUSTED maxsel=0`, 280 nodes.
   - TRIVIAL_UNSAT (433, K=8, singer:1693:1), nP = 39: TRIVIAL_UNSAT row=0.
   - TRIVIAL_UNSAT (461, K=7, singer:571:1): TRIVIAL_UNSAT row=85.
5. **Second solver on my own instances** (scratch:w25rev/indep_inst.py). It takes only the generator matrices from
   groups.py. It computes point orbits and line orbits itself, using the cofactor action on lines, and gets the
   incidence weights by listing the p+1 points of each representative line. Then it runs its own exact branching
   search: branch on an uncovered line orbit, each candidate orbit either taken or excluded.
   - Orbit counts agree with orbinc in all four cases (39, 125, 125, 157).
   - (433, 8, singer:1693:1): EXHAUSTED.
   - (431, 8, singer:397:1): EXHAUSTED, 78 nodes.
   - (461, 7, singer:571:1): EXHAUSTED.
   - (461, 8, singer:571:1): FOUND, one orbit of 1713 points.
   - So these group-only verdicts are confirmed by two independent implementations.
6. **Log re-tally.** I parsed scratch:w25/logs/p*_K8.log and p461_K7.log myself, without using the agent's
   parse.py.
7. **Hygiene.** I grepped memo.md for tool or vendor names of automated assistants, for raw temporary-directory paths and for the scratch directory name.

## src/verify.py re-run
`python3 src/verify.py witnesses/p461_K8_singer_571_1.txt 461 8` gives: lines=212983, min=1, max=8, the same
histogram, OK. It took 4 min 54 s, with the machine shared with other jobs.

## Per-claim verdicts

| # | Claim (memo) | Verdict | Notes |
|---|---|---|---|
| 1 | p = 461 witness, 1713 points, every line meets it in 1..8 points, so c(PG(2,461)) <= 8 | **CONFIRMED** | Checked by the independent enumeration of all 212983 lines, by verify_lines.py and verify_pairs.py, and by the src/verify.py re-run (below). SHA OK. |
| 2 | The set is one orbit of singer:571:1 (C_571 x Frobenius, order 1713); 212983 = 373*571 | **CONFIRMED** | Closure of the set under the rebuilt group; one orbit = S; group order 1713; the arithmetic checks. |
| 3 | dfs found it in 2 nodes, 0.00 s; driver 7 s incl. build of 119 instances | **CONFIRMED** | My lsinv re-run and the log both show this. |
| 4 | Same shape as wave 23's p = 283 set (singer:1101:1, one orbit, 1101 points) | **CONFIRMED** | wave23 memo_local.md table, line 65. |
| 5 | Largest verified cap-8 prime before this run was 397; 27/33 primes in 199..397; cap-7 record still 197 | **CONFIRMED** | wave23 memo_local.md, lines 18-19 and 79. |
| 6 | Cap 7 at 461: singer:571:1 (and singer:212983:*, singer:571:0, singer:373:1) TRIVIAL_UNSAT/EXHAUSTED; 16 kr classes EXH | **CONFIRMED** | singer:571:1 at K = 7 was re-run with both solvers. The 16 kr EXH and the 5 non-kr EXH match the log. |
| 7 | The non-kr EXH lists per prime (e.g. singer:397:1 and singer:469:1 at 431, singer:1693:1 at 433, singer:327:1 and singer:763:1 at 499) | **CONFIRMED** (as group-only solver verdicts) | The counts match my re-tally at every prime. 397:1@431, 1693:1@433 and 327:1@499 were re-run with lsinv, and the first two also with the second solver. |
| 8 | kr EXH / kr built per prime (e.g. 13/82 at 401, 26/122 at 457, 0/163 at 499) | **CONFIRMED** | Re-tallied at all 19 primes; all match. |
| 9 | kr:3 timed out (8 s dfs) at every prime, so there is no new kr:3 verdict; 401 EXHAUSTED is wave 24's | **CONFIRMED** | DFS_TIMEOUT at 8.0-9.0 s at every K = 8 prime except 461, where the search stopped before reaching kr. |
| 10 | 24 of 163 kr classes never ran at p = 499 | **CONFIRMED** | 139 kr RESULT lines in p499_K8.log. |
| 11 | "No kr spec got past round 0's 8 s dfs" / "No kr spec got more than 8 s" | **REFUTED** | Some kr specs reached round 1: 2 ls25 runs at 401, 4 at 419, 6 at 443, 1 at 467, 1 at 503. At 419 and 443, round-1 dfs runs on kr specs lasted 33-60 s, e.g. `p=419 spec=kr:101 dfs DFS_TIMEOUT time=60.21`. The error understates the search effort, so it does not inflate any result, but the sentence is false. |
| 12 | 0-9 non-kr specs per prime got a local-search run | **CONFIRMED** | My counts: 0-9. |
| 13 | Revisit (ls 25 %, 120 s, 10 instances), all NOSOL, with the listed "best" values; p499 singer:327:1 was redundant | **CONFIRMED** | Matches scratch:w25/rv/*.ls.out. |
| 14 | Driver change is only the sort key (LSINV_KRLAST); env LSINV_SLICE0=8, LSINV_SLICE1=30 | **CONFIRMED** | `diff` against compute/lsinv/driver.py shows only that change (plus a comment). The scratch copy of compute/lsinv is otherwise identical. The env vars are in run_all.sh. |
| 15 | The 18 NOT_FOUND primes are timeouts, not evidence | **CONFIRMED** (the wording is correct) | The memo does not use failed searches as evidence anywhere. |
| 16 | src/verify.py OK in 5 min 17 s | **CONFIRMED** | My re-run: OK in 4 min 54 s. |
| 17 | Novelty: "not found in the repo"; the grep matched only an unrelated job id | **CONFIRMED in substance, minor inaccuracy** | No p = 461 cap-8 witness or claim exists in the repo. A grep now also hits `notes/research/2026-12-12_wave25_singer_barrier/results/tab_r3C8_401_997.txt` (`p=461 r=3 C=8 total=0`). That file comes from a sibling wave-25 lead (kr:3 only, no set), so it does not conflict. The memo does not use the word "new" for p = 461; that is correct, because the Illés-Pisinger tables are unread. |
| 18 | "That form needs a divisor d of p^2+p+1 with 3d in roughly 3.5p-4p ... Few primes have one" | **PARTLY CONFIRMED; wording overclaims** | Among the primes 401..509, 461 is the only one with a divisor d of p^2+p+1 with 3d in [3.4p, 4.2p]. Over 199..997 such primes are 229, 283, 359, 373, 461, 571, 829, 919, 941, 991, 997. But "needs" holds only for the one-orbit version. Multi-orbit Singer sets exist, e.g. wave 23's p = 283 singer:73:1 set with 1022 points. The "lottery" reading is a heuristic, not a result. |
| 19 | "Cap 8 does persist above 400, at least at p = 461" | **CONFIRMED** | Follows from claim 1. |
| 20 | Hygiene: no repo file edited outside the dir, nothing committed; dir listed in .git/info/exclude | **CONFIRMED** | `git status --short` is clean (HEAD 36f80ce). `.git/info/exclude` contains `# TEMP until wave-25 review; remove before committing` followed by this directory and the other wave-25 dirs. |
| 21 | No mentions of automated tools; scratch paths written as scratch:... | **CONFIRMED** | No hits in memo.md or the witness: no assistant or vendor names, and no raw temporary-directory paths. Scratch paths use `scratch:`. |

## Overclaim check
- **Failed searches used as evidence:** none. The memo says "no evidence" for all 18 NOT_FOUND primes and states
  that EXH verdicts concern one group only.
- **"New":** not used for p = 461. It is correctly "not found in the repo".
- **Cutoff claims:** none. The memo explicitly does not claim that cap-8 sets stop or thin out. It says the 18/19
  vs 27/33 contrast is "not a measured rate".
- **Overstatements found:**
  - claim 11, a factual error that understates the effort;
  - claim 18, "needs" is too strong.

## Verdict: GO for committing, after these required edits
1. **"What was run" -> "Coverage limits", second sub-bullet.** Replace "No kr spec got past round 0's 8 s dfs."
   with: "kr specs reached round 1 only at 401 (2), 419 (4), 443 (6), 467 (1) and 503 (1): a 30 s local search and,
   at 419 and 443, up to 60 s dfs. Elsewhere kr specs got only round 0's 8 s dfs."
2. **"Reading", second bullet.** Change "That form needs a divisor d ..." to "The one-orbit version of this form
   needs a divisor d of p^2+p+1 with 3d near 3.5p-4p ...". Add: "In 401..509 only p = 461 has such a divisor. This
   is a heuristic reading, not a result."
3. **"Novelty".** Change "matched only an unrelated job id" to also mention the sibling wave-25 kr:3 table
   (`2026-12-12_wave25_singer_barrier/results/tab_r3C8_401_997.txt`, p=461 r=3 C=8 total=0), which has no set and
   does not conflict.
4. **Before `git add`.** Remove this directory's line from `.git/info/exclude`, as the TEMP comment there says, or
   use `git add -f`. Do not commit the scratch logs.

No change to the result is needed. The p = 461 cap-8 witness is solid.

Optional follow-up, not part of this wave: the same one-orbit Singer shape could be tried directly at
571, 829, 919, 941, 991 and 997, where p^2+p+1 has a divisor d with 3d in [3.4p, 4.2p].
