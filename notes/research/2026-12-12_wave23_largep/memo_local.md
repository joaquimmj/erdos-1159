# Wave 23 (local run): cap-7 and cap-8 blocking sets of PG(2,p) for primes 199 <= p <= 400

Date: 12 December 2026. No repo code was edited by this run; the search code was copied to `scratch:w23/local/`
(scratch = the session scratchpad, not committed). Witnesses: `witnesses/` in this directory (34 files, plain
`x y z` lines, with `SHA256SUMS`). Adversarial review: `review.md` in this directory.

## Question
Wave 22's first-moment models (lead C) predict that few-orbit cap-7 sets stop existing around p ~ 300-500.
The test: do cap-7 (and cap-8) blocking sets exist at the primes 199..400?

## Bookkeeping, before and after
- Repo, before this run: verified cap-7 sets at p = 173 (691 points) and p = 197 (787 points), both from the split-torus
  family K_r = {diag(a, a^r, 1)} of wave 9/10:
  - `notes/research/2026-12-10_wave10_status_polymult_q17/W10-status/ver/torus_p173_r7_C7.txt`
  - `notes/research/2026-12-10_wave9_construct_triangle/W9-construct/twit/torus_p197_r19_C7.txt`
  - Re-checked here: src/verify.py OK, verify_pairs.py OK, indep_check.py OK (after stripping the `#` header line,
    which indep_check.py does not accept). sha256 of the repo files: 5e00a29a...c40f (173), 79eb1247...d8a85 (197).
- **Largest prime with a verified cap-7 set: 197 before this run, 197 after.** No cap-7 set was found at any prime 199..397.
- **New: verified cap-8 sets at 27 of the 33 primes in 199..397** (table below). Largest: p = 397 (1587 points).

## Method
Group-invariant model (as in compute/sweep/gsweep.py): a G-invariant set is a union of point orbits; one 0/1 variable per
point orbit; for every line-orbit representative, 1 <= weighted load <= K.
- Groups, in priority order (lead C's model): Singer subgroups with Frobenius `singer:d:1`; then the split-torus family
  `kr:r` (K_r of wave 9, p-1 orbits plus the 3 triangle vertices); then `torus:m`, `toruscyc:m`; then hesse,
  hesse36, hesse_sub, klein, icosa; then Singer subgroups without Frobenius `singer:d:0`. Only groups with an estimated
  20..700 point orbits (K = 7) or 20..400 / 8..2500 (K = 8) were used.
- Solvers: CaDiCaL (20 s, only when <= 220 orbits; gives "UNSAT for G-invariant sets", no proof certificate), then
  lead B's weighted tabu local search `ls2` (25-45 s per instance). Exact few-orbit checks: lead C's
  `fewcheck.py` (unions of <= 3 orbits, earlier wave 22 run, p <= 397) and an exact scan of the coset sub-family
  `krmu` of K_r (B = coset of mu_m).
- 4 processes in parallel. Each sweep stopped a prime at its first SAT.

Note on wall time: this directory holds two runs of the same task. An earlier run (00:43-01:57 UTC: K = 7 sweep of
599 instances for 32 + 7 min, K = 8 sweep, the K_r and krmu scans) and this run (02:02-02:43 UTC: K = 7 sweep of 334
instances, 30 min; K = 8 sweep of 283 instances, 11 min). Together they exceed the 45 min budget of one run; the two
K = 7 sweeps overlap heavily and agree (no hit in either).

## Solid: verified witnesses (all three verifiers OK on every file)
All 34 files in `witnesses/` pass src/verify.py, compute/sweep/verify_pairs.py and `python3 -I indep_check.py`
(log of the run: `scratch:w23/local/logs/verify.txt`; re-run on the copies in `witnesses/` before commit, and by the
review with two more checkers). Time = solver seconds (two numbers when both runs found it).

| p | K | spec | \|S\| | time (s) |
|---|---|---|---|---|
| 199 | 8 | toruscyc:6 | 777 | 0.9-1.3 |
| 211 | 8 | singer:111:1 | 777 | 3.6-9.2 |
| 211 | 8 | singer:39:1 | 819 | 4.1-7.1 |
| 211 | 8 | singer:93:1 | 837 | 3.4-15.8 |
| 223 | 8 | torus:6 | 777 | 2.1-2.3 |
| 227 | 8 | singer:73:1 | 876 | 1.0-1.8 |
| 229 | 8 | singer:291:1 | 873 | 7.1-9.2 |
| 229 | 8 | singer:97:1 | 873 | 7.0-17.9 |
| 233 | 8 | kr:3 | 930 | 2.2 |
| 239 | 8 | toruscyc:7 | 934 | 2.2-2.6 |
| 241 | 8 | toruscyc:6 | 921 | 6.2 |
| 251 | 8 | kr:3 | 1003 | 2.1 |
| 257 | 8 | singer:61:1 | 976 | 2.8 |
| 263 | 8 | singer:109:1 | 981 | 1.6-15.5 |
| 263 | 8 | singer:91:1 | 1092 | 1.8-1.9 |
| 269 | 8 | singer:151:1 | 906 | 1.4-10.8 |
| 271 | 8 | kr:3 | 1082 | 2.5 |
| 277 | 8 | kr:3 | 1107 | 2.4 |
| 281 | 8 | singer:109:1 | 981 | 2.6 |
| 283 | 8 | singer:1101:1 (one orbit) | 1101 | 9.9-20.7 |
| 283 | 8 | singer:367:1 (same set) | 1101 | 10.1-20.8 |
| 283 | 8 | singer:73:1 | 1022 | 14.0 |
| 293 | 8 | kr:3 | 1170 | 2.5 |
| 293 | 8 | krmu m=4 r=9 | 1171 | exact scan |
| 307 | 8 | singer:129:1 | 1161 | 23.5-24.8 |
| 311 | 8 | kr:3 | 1242 | 2.7 |
| 313 | 8 | kr:22 | 1251 | 19.2 |
| 317 | 8 | kr:3 | 1266 | 2.8 |
| 331 | 8 | kr:3 | 1323 | 3.0 |
| 337 | 8 | singer:129:1 | 1290 | 9.7-9.8 |
| 347 | 8 | kr:3 | 1387 | 3.2 |
| 353 | 8 | kr:3 | 1411 | 2.4-3.5 |
| 359 | 8 | singer:499:1 | 1497 | 3.0-5.2 |
| 397 | 8 | kr:3 | 1587 | 4.1 |

So c(PG(2,p)) <= 8 at p = 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307,
311, 313, 317, 331, 337, 347, 353, 359, 397. Cap 8 is found quickly (mostly < 25 s) and at small sizes (about 4p).
These have not been checked against the Illés–Pisinger 2001 tables, which are still unread. Status: "not found", not "new".

## Nothing found (not evidence)
- **K = 7: nothing at any of the 33 primes 199..397.** Over both runs, about 840 instances were tried (507 in the earlier run, 333 in this one). About 340
  were trivially infeasible (some orbit meets a line in more than 7 points, or a line meets only forbidden orbits),
  about 30 were CaDiCaL-UNSAT for G-invariant sets only, and the rest were local-search timeouts. The closest misses
  left 2 line-orbit violations (e.g. p = 199 hesse, p = 211 singer:93:1, p = 227 singer:73:1, p = 229 singer:97:1).
  The K_r scan over all r classes (`kr.py`) found no cap-7 set at any p in 199..397, but it is a local search
  (`ls2`; its result lines read `NOTFOUND_LS`), so this is no evidence. Only the `krmu` scan (the mu_m-coset
  sub-family of K_r) is exact, and it found no cap-7 set at any p in 199..397; that is a statement about this
  sub-family only. The earlier exact <= 3-orbit check (wave 22, lead C) found none either; it was confirmed only on
  spot checks (193, 197, 199, 211) and is restricted to some groups.
- **K = 8: nothing at p = 349, 367, 373, 379, 383, 389.** At 383 and 389 (and at 293 for most groups), p^2+p+1 is prime
  or 7 x prime and p-1 has few small factors, so almost no group has an orbit count in the usable window.
- Timeouts say nothing about existence. "UNSAT" verdicts concern only sets invariant under that particular group.

## What this says about the predicted cutoff (~300-500)
- **Cap 7.** The model predicted that few-orbit cap-7 sets run out around p ~ 300-500. This run found **none above p =
  197**, even at 199..300 where the model still expects some. That is in line with the model's direction. But these
  searches are not exhaustive: local search on 200-700 orbits is much weaker than an exact solver, and only a few
  groups exist per prime. So this is weak support for growth past 7, not a refutation of a plateau at 7.
- **Cap 8.** Cap-8 sets exist at 27 of 33 primes up to 397, are found in seconds, and the K_r family alone gives one
  at 12 primes from 233 to 397 (it was tried only after the Singer groups, so this is a lower count). We expect
  (unverified: no cap-8 first-moment model was computed) that a model of the same kind would put the cap-8 cutoff
  later; if so, cap 8 up to 400 does not contradict it. The useful next test is whether cap-8 sets keep appearing at p
  ~ 500-1000 (K_r and singer:d:1 are cheap there). Persistent cap 8 up to ~1000 would look like a plateau. Losing cap
  8 around 500-600 would match the predicted growth of about 1.5 ln p (1.5 ln 400 ~ 9.0).
- Neither result settles Erdős #1159.
