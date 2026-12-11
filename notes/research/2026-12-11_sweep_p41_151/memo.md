# Sweep p = 41..151: group-invariant cap-K blocking sets (run 48454282389, 11 December 2026)

Experiment `compute/sweep` (one prime per chunk, `params.txt`), Actions run 48454282389. 21 of 23 chunks finished.
Chunks 0 (p=41), 4 (p=61) and 15 (p=109) were cancelled by GitHub's 24 h queue limit and were re-dispatched as run 48752251757.

## Solid: twelve cap-7 blocking sets (re-verified locally)
Each set is in `witnesses/pK_K7.txt` (one point `x y z` per line, sha256 in `witnesses/SHA256SUMS`). Each set was
re-extracted from its WITNESS log line and re-checked on 11 December 2026 with both `src/verify.py` (line enumeration)
and `compute/sweep/verify_pairs.py` (pair counting). Both print OK: every line of PG(2,p) meets the set in 1 to 7 points.

| p | |S| | group |
|---|---|---|
| 59 | 195 | icosahedral (A5) |
| 71 | 189 | |
| 73 | 252 | |
| 83 | 304 | |
| 89 | 285 | |
| 97 | 237 | |
| 101 | 327 | |
| 103 | 315 | |
| 107 | 381 | |
| 113 | 381 | |
| 137 | 438 | |
| 139 | 453 | |

So c(PG(2,p)) <= 7 for these twelve primes. Novelty is not checked: check the literature (Illés–Pisinger-type tables,
small-cap blocking sets) before claiming anything.

## Not evidence
- No witness for K = 5 at the 20 primes of the first run (p = 41, 61, 109 were not run there; see the re-dispatch section) or K = 6 (primes with Ks = 7,6,5), and none for K = 7 at p = 127, 131,
  149 or 151.
- The solver is kissat without proofs, restricted to group-invariant sets. Its UNSAT and TIMEOUT lines are not evidence
  of non-existence, even for the invariant sets.
- This says nothing about c(PG(2,p)) growing. It fits the heuristic c ~ 1.05 ln p (about 4.3 at p = 59, 5.3 at p = 151) only in
  that small K was not reached. Group-invariant sets are a very special class.

## Re-dispatch run 48752251757 (chunks 0, 4, 15)
### Chunk 0 (p = 41): solid, one cap-5 blocking set
- Log line: `RESULT p=41 K=5 spec=tetra SAT size=99` (t = 4436 s). The icosahedral and octahedral specs gave UNSAT. The
  first tetrahedral attempt and the Singer spec gave TIMEOUT at 120 s. None of these is evidence.
- The set is in `witnesses/p41_K5.txt` (99 points, sha256 in `witnesses/SHA256SUMS`). It was re-checked on
  11 December 2026 by three programs:
  - `src/verify.py` (line enumeration);
  - `compute/sweep/verify_pairs.py` (pair counting);
  - a separate check written from scratch for this note (it enumerates all 1723 lines).
- All three print OK. Every line of PG(2,41) meets the set in 1 to 5 points. Line histogram:
  {1: 672, 2: 387, 3: 256, 4: 96, 5: 312}.
- So c(PG(2,41)) <= 5. Novelty is not checked; announce nothing. This does not bear on #1159 either way: the heuristic
  c ~ 1.05 ln p gives about 3.9 at p = 41, and one prime says nothing about growth.
- Chunks 4 (p = 61) and 15 (p = 109) were still running at 15:18 UTC.
