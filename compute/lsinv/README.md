# compute/lsinv: group-invariant search for cap-K blocking sets of PG(2,p), p = 200..1000

Question tested: do blocking sets of PG(2,p) that meet every line in 1..7 points (cap 7) still exist at
p = 200..1000? Secondary question (cap 8): at the primes of `params.txt` where wave 23 has no verified cap-8 set
(p = 373, 389 and all p >= 401), do cap-8 sets exist? The wave-22 first-moment models predict that few-orbit invariant cap-7 sets stop existing around
p ~ 300-500 (`notes/research/2026-12-11_wave22_SUMMARY.md`). A verified witness at larger p contradicts that
prediction. A search that finds nothing is not evidence: it only says these particular searches failed.

## Model
A set invariant under a group G <= PGL(3,p) is a union of G-orbits of points. Its number of points on a line depends
only on the line's G-orbit. So there is one 0/1 variable per point orbit and, for one line of each line orbit,
the constraint 1 <= sum_o w_o x_o <= K, where w_o = number of points of orbit o on that line. This is the model of
`compute/sweep/gsweep.py`, solved here without a SAT solver.

## Files
- `groups.py`: generators of the groups, in pure Python. Copied from `compute/sweep/gsweep.py` and `groups3.py`:
  - `singer:d:f`: the subgroup of order d of a Singer cycle, plus the Frobenius when f = 1. It uses the same
    Singer matrix as gsweep;
  - `kr:r`: the split torus K_r = <diag(g, g^r, 1)> of waves 9/10, g a primitive root mod p (cyclic, order p-1,
    about p+2 point orbits). One r per class under the 6 coordinate permutations (`kr_canon`, copied from
    wave 9's `torus_scan.py`), skipping r with gcd(r, p-1) > K or gcd(r-1, p-1) > K. This family gave the cap-7
    sets at p = 173 (r = 7) and p = 197 (r = 19) and 12 of the 27 wave-23 cap-8 sets;
  - `torus:m`, `toruscyc:m`;
  - `hesse`, `hesse_sub`, `klein`, `icosa`, `octa`, `tetra`.
  - `candidate_specs(p, K)` lists the groups that exist at p: small groups and tori, then `singer:d:1`, then
    `kr:r`, then `singer:d:0`. The driver reorders them by number of point orbits.
- `orbinc.c`: point orbits, line orbits and the orbit incidence counts. It uses union-find over all p^2+p+1 points,
  so memory is O(p^2). It takes about 1 s per group at p = 997.
- `build_instance.py p spec outfile [maxorb [maxnz]]`: writes one instance with groups.py and orbinc. A group is
  skipped if it has more than `maxorb` = 20000 orbits, or if `nL*(p+1)` > `maxnz` = 1.2e7.
  - `expand()` turns chosen orbits back into points: a BFS from the representatives under the generators.
- `lsinv.c`: the solver. Usage: `lsinv instance K seed maxsec MODE`.
  - `ls [init%]`: weighted tabu local search. This is a cleaned version of wave-22 lead B's `ls2.c`, with
    incremental bookkeeping.
  - `dfs maxsel`: a complete branching search. It branches on an unblocked line orbit with the fewest open
    orbits, and orbits that would push a line over K are excluded. `maxsel = 0` means no limit on the number of
    chosen orbits.
  - `count maxsel`: the same search, counting the solutions reached as leaves of the branching. This is a
    LOWER BOUND on the number of invariant solutions (a solution that strictly contains a leaf is not counted),
    exact only for existence (zero vs nonzero). The driver never uses it.
  - Output is `SOL o1 o2 ...`, `EXHAUSTED`, `TRIVIAL_UNSAT`, or a timeout (`NOSOL` / `DFS_TIMEOUT`), followed by
    a `STAT` line.
- `driver.py p Klist budget outdir [workers]`: does the following.
  1. Builds every candidate group at p.
  2. Orders them by number of point orbits, fewest first.
  3. Round 0: a short complete search for each group.
  4. Later rounds: for each group not yet settled, one local-search run and one longer complete-search run. The
     slices double from 60 s up to 3600 s.
  5. It stops at the first solution.
- `run.sh chunk chunks`: the entry point for `.github/workflows/compute.yml`. It is described below.
- `verify_lines.py FILE p K`: a pure-stdlib verifier. It builds the load table over all lines from the pencils of
  the points of S. That costs |S|(p+1) operations, so it is fast at p = 1000. It shares no code with the search.
- `params.txt`: one line `p Klist budget_seconds` per chunk, 40 primes from 199 to 997, budget 18000 s each.
  `Klist` is `7` at the 17 primes where wave 23 already has a verified cap-8 set (199 ... 359, see
  `notes/research/2026-12-12_wave23_largep/`), and `7,8` at the other 23 (373, 389, 401 ... 997). With `7,8` the
  driver tries cap 7 first with half of the remaining budget, then cap 8 with the rest; a cap-7 witness implies
  cap 8 and ends the run.

## Running on GitHub Actions
The `compute` workflow is run with `name = lsinv`, `chunks = 40` and `tools = no`. No SAT solvers are needed, only
gcc and python3. `only` can select particular lines.

For each chunk the workflow runs `bash compute/lsinv/run.sh <chunk> <chunks>` from the repository root. The
script then:
1. reads line `chunk+1` of `params.txt`;
2. compiles the two C programs;
3. runs the driver with `nproc` workers;
4. verifies every witness file in `out/p<p>/` and prints a final `VERDICT` line for it.

The job timeout is 355 min. The 18000 s budget leaves time for building and verifying.

Lines in the log:
- `INSTANCE` / `SKIP`: the groups and their orbit counts.
- `RESULT`: one per finished solver run.
- `FOUND_UNVERIFIED` and `WITNESS p=.. K=.. spec=.. size=.. x y z;x y z;...`: the full coordinates are on this
  line, because only the logs are collected. The driver does not verify anything.
- `VERIFY`, with the outputs of three verifiers:
  - `verify_lines.py`;
  - `compute/sweep/verify_pairs.py`;
  - `src/verify.py`, only for p <= `VERIFY_PY_MAXP` (default 500). It scans every line against every point and
    is too slow at large p (about 1 hour at p ~ 1000, an estimate).
- `SHA`.
- `SUMMARY` / `DONE` (from the driver): a hit reads `FOUND_UNVERIFIED`, never as a verified result.
- `VERDICT p=.. K=.. file=.. VERIFIED by: <list>`, `VERDICT ... PARTIAL by: <list>` (p > VERIFY_PY_MAXP) or `VERDICT ... FAILED`, printed by run.sh after the verifiers.
  This is the line to read. For p > `VERIFY_PY_MAXP` the list has only `verify_lines.py verify_pairs.py` and the
  line says that src/verify.py was not run.

## Running locally
```
gcc -O2 -o compute/lsinv/orbinc compute/lsinv/orbinc.c; gcc -O2 -o compute/lsinv/lsinv compute/lsinv/lsinv.c
python3 compute/lsinv/driver.py 163 7 300 out/p163 4      # finds the known singer:57:1 set in about 1 s
python3 compute/lsinv/verify_lines.py out/p163/p163_K7_singer_57_1.txt 163 7
python3 compute/sweep/verify_pairs.py out/p163/p163_K7_singer_57_1.txt 163 7
python3 src/verify.py out/p163/p163_K7_singer_57_1.txt 163 7
```

## What the outputs mean
- **Solid:** a WITNESS line whose file passes all three verifiers, including `src/verify.py`. Then
  c(PG(2,p)) <= K at that p.
- **Not yet solid:** a witness at p > `VERIFY_PY_MAXP` (default 500). The job runs only two verifiers on it
  (`VERDICT ... PARTIAL by: verify_lines.py verify_pairs.py`). It is "two verifiers OK" and nothing more until
  `src/verify.py` has been run offline on the coordinates of its WITNESS line.
- **A statement about one group only:** `EXHAUSTED maxsel=0` or `TRIVIAL_UNSAT` for a group G. Then no G-invariant
  cap-K set exists. This is a solver verdict without a proof certificate, and it says nothing about sets that are
  not G-invariant.
- **No evidence:** NOT_FOUND, `NOSOL` and `DFS_TIMEOUT` (timeouts). In particular, a NOT_FOUND at some p says nothing
  about whether cap-7 sets exist there.

## Checks done when this directory was written
- The complete search reproduces lead C's exact counts of invariant cap-7 sets (in these cases `count` happens
  to be exact; in general it is only a lower bound, see above):
  - 2 for singer:127:1 at p = 107;
  - 1 for hesse at p = 97;
  - 1 for klein at p = 71.
- The driver re-finds the known sets in under 2 s each, and each was verified by `src/verify.py`, `verify_pairs.py`,
  `verify_lines.py` and an independent fourth checker:
  - p = 41, cap 5 (toruscyc:4);
  - p = 163, cap 7 (singer:57:1);
  - p = 191, cap 7 (singer:91:1).
- After adding `kr:r` (wave-23 review fix): an independent orbit and incidence check (the wave-23 review's
  `orbcheck.py`) matches the instances for kr:2, kr:3, kr:7, kr:16 at p = 43 and kr:3, kr:7, kr:13, kr:22 at
  p = 211; the generated group has order p-1 in PGL(3,p) there. With a 900 s budget at cap 7 the driver stops after
  about 1 s at p = 173 (kr:18, 690 points) and at p = 197 (kr:19, 786 points = the repo set
  `torus_p197_r19_C7.txt` minus the vertex (0,0,1)). At p = 173 the kr:7 instance alone gives, by `dfs`, the repo
  set `torus_p173_r7_C7.txt` minus one vertex. All these files pass `verify_lines.py`, `verify_pairs.py` and
  `src/verify.py`.
