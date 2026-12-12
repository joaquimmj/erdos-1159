# Wave 22, lead B: group-invariant search for small caps, p = 29..151 (11-12 December 2026)

Scratch directory (scripts, logs, witnesses): `scratch:w22/leadB/`.
Nothing here is committed. Repo files were not modified (the sweep code was copied).

## Method
- Same model as `compute/sweep/gsweep.py`: a set invariant under a group G of PGL(3,p) is a union of point orbits;
  one 0/1 variable per point orbit; for each line-orbit representative, 1 <= (weighted load) <= K.
- Groups: tetra (A4), octa (S4 = `torus:2`), icosa (A5), hesse, hesse_sub, hesse36, klein, Singer subgroups
  `singer:d:m` (m = 1 adds Frobenius), monomial `torus:m` / `toruscyc:m`, and conic stabilisers `csd:m`, `cnd:m`
  (dihedral subgroups of PGL(2,p) acting on the conic). Duplicates `torus:2` = octa and `toruscyc:2` = tetra were
  dropped after the first pass. Instances with 12 to 1500 (K = 7: 2000) estimated point orbits.
- Solvers: (a) CaDiCaL 1.9.5 via python-sat on the Sinz-counter CNF (only when there are <= 220 orbits; 20 s in the
  sweeps, 150 s in the focused runs), (b) new: a weighted focused tabu local search in C (`ls2.c`, clause weights
  bumped at local minima), 30 s per instance in the sweeps, 300 s in the focused runs. (c) OR-tools CP-SAT was tried
  once and was no better than CaDiCaL.
- Each sweep ran 4 instances in parallel with a hard cap of 38 min of wall time; for each p the sweep stopped at the
  first SAT.

## Method finding (solid, recomputed)
The local search is much faster than complete solvers on the satisfiable instances. PG(2,41), K = 5, tetrahedral
group (155 orbits): kissat in the sweep needed 4436 s; CaDiCaL 300 s and CP-SAT (4 workers) 200 s timed out; the
weighted local search finds a 99-point set in 1 to 3 s (three seeds; unweighted version 4 to 15 s).

## Solid: verified witnesses
Each SAT set was written as `x y z` lines and checked by `src/verify.py`, `compute/sweep/verify_pairs.py` and
`scratchpad/indep_check.py` (python3 -I). All three print OK for every file. Witnesses and sha256 are in
`scratchpad/w22/leadB/wit/` (`SHA256SUMS`).

| p | group | K | verdict | |S| | time (s) |
|---|---|---|---|---|---|
| 29 | cnd:10 | 5 | SAT, verified | 75 | 0.3 |
| 31 | octa | 5 | SAT, verified | 77 | 0.3 |
| 31 | torus:2 | 5 | SAT, verified | 77 | 0.2 |
| 37 | hesse36 | 5 | SAT, verified | 90 | 2.3 |
| 37 | hesse_sub | 5 | SAT, verified | 90 | 0.2 |
| 37 | torus:3 | 5 | SAT, verified | 93 | 0.0 |
| 41 | toruscyc:4 | 5 | SAT, verified | 99 | 0.1 |
| 43 | octa | 5 | SAT, verified | 101 | 2.2 |
| 43 | torus:2 | 5 | SAT, verified | 101 | 2.2 |
| 47 | singer:37:1 | 6 | SAT, verified | 148 | 0.1 |
| 53 | toruscyc:4 | 6 | SAT, verified | 159 | 0.4 |
| 61 | singer:13:1 | 6 | SAT, verified | 195 | 20.9 |
| 67 | singer:217:0 | 6 | SAT, verified | 217 | 0.9 |
| 79 | singer:301:0 | 6 | SAT, verified | 301 | 1.1 |
| 127 | torus:3 | 7 | SAT, verified | 390 | 5.0 |
| 131 | torus:5 | 7 | SAT, verified | 468 | 2.0 |
| 149 | singer:31:1 | 7 | SAT, verified | 496 | 0.5 |

| p | K | #groups tried | SAT | UNSAT-inv (CaDiCaL or trivial) | TIMEOUT |
|---|---|---|---|---|---|
| 29 | 5 | 8 | 1 | 7 | 0 |
| 31 | 5 | 9 | 2 | 7 | 0 |
| 37 | 5 | 8 | 3 | 5 | 0 |
| 41 | 5 | 7 | 1 | 5 | 1 |
| 43 | 5 | 8 | 2 | 5 | 1 |
| 47 | 5 | 16 | 0 | 6 | 10 |
| 47 | 6 | 2 | 1 | 1 | 0 |
| 53 | 5 | 15 | 0 | 4 | 11 |
| 53 | 6 | 2 | 1 | 1 | 0 |
| 59 | 5 | 14 | 0 | 2 | 12 |
| 59 | 6 | 12 | 0 | 1 | 11 |
| 61 | 5 | 32 | 0 | 17 | 15 |
| 61 | 6 | 16 | 1 | 13 | 2 |
| 67 | 5 | 28 | 0 | 13 | 15 |
| 67 | 6 | 2 | 1 | 1 | 0 |
| 71 | 5 | 19 | 0 | 6 | 13 |
| 71 | 6 | 19 | 0 | 6 | 13 |
| 73 | 5 | 20 | 0 | 6 | 14 |
| 73 | 6 | 20 | 0 | 5 | 15 |
| 79 | 5 | 30 | 0 | 13 | 17 |
| 79 | 6 | 3 | 1 | 2 | 0 |
| 83 | 5 | 10 | 0 | 2 | 8 |
| 83 | 6 | 10 | 0 | 2 | 8 |
| 89 | 5 | 13 | 0 | 3 | 10 |
| 89 | 6 | 13 | 0 | 3 | 10 |
| 97 | 5 | 17 | 0 | 5 | 12 |
| 97 | 6 | 17 | 0 | 4 | 13 |
| 101 | 5 | 11 | 0 | 4 | 7 |
| 101 | 6 | 11 | 0 | 3 | 8 |
| 103 | 5 | 13 | 0 | 3 | 10 |
| 103 | 6 | 13 | 0 | 3 | 10 |
| 107 | 5 | 14 | 0 | 5 | 9 |
| 107 | 6 | 14 | 0 | 5 | 9 |
| 109 | 5 | 24 | 0 | 5 | 19 |
| 109 | 6 | 24 | 0 | 5 | 19 |
| 113 | 5 | 13 | 0 | 5 | 8 |
| 113 | 6 | 13 | 0 | 5 | 8 |
| 127 | 5 | 16 | 0 | 6 | 10 |
| 127 | 6 | 16 | 0 | 3 | 13 |
| 127 | 7 | 8 | 1 | 6 | 1 |
| 131 | 5 | 9 | 0 | 1 | 8 |
| 131 | 6 | 9 | 0 | 1 | 8 |
| 131 | 7 | 1 | 1 | 0 | 0 |
| 137 | 5 | 13 | 0 | 6 | 7 |
| 137 | 6 | 13 | 0 | 6 | 7 |
| 139 | 5 | 18 | 0 | 7 | 11 |
| 139 | 6 | 18 | 0 | 5 | 13 |
| 149 | 5 | 13 | 0 | 4 | 9 |
| 149 | 6 | 13 | 0 | 4 | 9 |
| 149 | 7 | 7 | 1 | 4 | 2 |
| 151 | 5 | 17 | 0 | 4 | 13 |
| 151 | 6 | 17 | 0 | 2 | 15 |
| 151 | 7 | 19 | 0 | 4 | 15 |


(Second table: per p and K, the number of groups tried and their verdicts; a group counts once with its strongest
verdict. "UNSAT-inv" is a CaDiCaL verdict without a proof certificate, about sets invariant under that group only.
"TIMEOUT(LS)" means the local search found nothing; it is no evidence of anything.)

Witness checksums:
```
e89112b130de1d2779812a42c4e96f2252eb1bcc5a41b30ef6c3ba327c5292f1  p127_K7_torus_3.txt
7c195c01baaae03396b9d85683ce06f4a7a36ea3a802be39eed93af32c6c76d4  p131_K7_torus_5.txt
4eca777df0f76f8af50a57e55c8cd91cb21b5a5591428c29bf9a2c1385203169  p149_K7_singer_31_1.txt
552d31ed8d59daaead43565115b4db95cf48769cc039deee42666954e686b508  p29_K5_cnd_10.txt
5b8b24aaaeea0bd2446bc441f4b391933472e83b19a3c83b3fb2ebda0a289d8d  p31_K5_octa.txt
5b8b24aaaeea0bd2446bc441f4b391933472e83b19a3c83b3fb2ebda0a289d8d  p31_K5_torus_2.txt
7d661a6ce4c79a64199508281290e7234cf1d2ba8aaec769365006df589cab1a  p37_K5_hesse36.txt
589aa47d1e55f8c9d4fbb23af6130a54906e23af7a4a156e30b23170bb7094eb  p37_K5_hesse_sub.txt
a2ddfab535283f18356c6d4dc4e7bcea08ccbb5563e27616e22a0b69e7a9b83b  p37_K5_torus_3.txt
5a8c6eea67b385282b42ce5f6719e338998e039d00b7b14427ccd187bdf6684a  p41_K5_toruscyc_4.txt
c64b1f83b7cfe514ffd4dd56d73f290650b7c7d720ca6826e93b6455679f4d2a  p43_K5_octa.txt
c64b1f83b7cfe514ffd4dd56d73f290650b7c7d720ca6826e93b6455679f4d2a  p43_K5_torus_2.txt
04d20ecbb29de9cd4a37b82d33faea37c983e37ce39efcbf6af4782ead859fcd  p47_K6_singer_37_1.txt
5a244977e381f55ceebdb742b4d6a288fc6b90d6a1952f307ce2c657abbf8890  p53_K6_toruscyc_4.txt
b68dc01b3739954d90237380e17cfc7bd20554370b7cb811f3a6a9f60b19ad2c  p61_K6_singer_13_1.txt
2125a474b2c17a6457aeb53da2f9c4df7d4d247fb3d0c55cb6501dee5487751a  p67_K6_singer_217_0.txt
de0eff3c6c7970e5fb1f8b978879aa3231745013aef5bd6bf346fbb16e1a7159  p79_K6_singer_301_0.txt
```

New relative to the dossier table (01_STATE_OF_THE_ART section 4) and the sweep memo (novelty against the literature
NOT checked; announce nothing):
- c(PG(2,31)) <= 5, c(PG(2,37)) <= 5, c(PG(2,43)) <= 5 (table had <= 6, <= 6, <= 8).
- c(PG(2,47)) <= 6, c(PG(2,53)) <= 6 (table: <= 7), c(PG(2,61)) <= 6, c(PG(2,79)) <= 6.
- c(PG(2,127)) <= 7, c(PG(2,131)) <= 7, c(PG(2,149)) <= 7 (the sweep had no K = 7 set at these primes).
- p = 29 (K = 5) and p = 67 (K = 6) reproduce known values. The p = 67 and p = 79 sets are single orbits of a Singer
  subgroup of index 21 (|S| = N/21).

## Smallest verified cap per prime (merged: dossier section 4, sweep memo, this wave). Lower bound is 4 everywhere.
| p | 29 | 31 | 37 | 41 | 43 | 47 | 53 | 59 | 61 | 67 | 71 | 73 | 79 | 83..113 | 127 | 131 | 137 | 139 | 149 | 151 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| best K | 5 | 5 | 5 | 5 | 5 | 6 | 6 | 7 | 6 | 6 | 7 | 7 | 6 | 7 | 7 | 7 | 7 | 7 | 7 | none <= 7 found |
| source | known+here | here | here | sweep+here | here | here | here | sweep | here | known+here | sweep | sweep | here | sweep | here | here | sweep | sweep | here | - |

(83..113 = 83, 89, 97, 101, 103, 107, 109, 113, all from the sweep.)

## Growth (heuristic reading only)
- Pattern of the smallest invariant cap found: K = 5 for p <= 43; K = 6 at 47, 53, 61, 67, 79 (not found at 59, 71,
  73); K = 7 for 83 <= p <= 149; nothing <= 7 at 151.
- Least squares on the 26 primes 29..149: K = 0.08 + 1.47 ln p (RSS 3.75); through the origin K = 1.485 ln p
  (RSS 3.75); a constant fits much worse (6.42, RSS 16.35). The intercept is ~0, so the data look like
  K ~ 1.5 ln p, i.e. logarithmic, about 1.4 times the first-moment prediction 1.05 ln p for unrestricted sets.
- Honest caveats, all serious:
  1. These are upper bounds found with a fixed per-instance effort while instances grow like p^2/|G|; part of the
     growth can be search failure, not non-existence.
  2. Invariant sets are a tiny special class; a larger group gives fewer variables but stronger rigidity. Growth of
     the invariant minimum says nothing rigorous about c(PG(2,p)).
  3. K takes only the values 5, 6, 7 over ln p in [3.4, 5.0]; a curve that levels off at 7 or 8 fits as well over
     this range. The data are consistent with "NO" (c ~ a ln p) and do not support "YES", but they cannot separate a
     log from a slowly saturating function.
  4. UNSAT-inv verdicts come from CaDiCaL without DRAT proofs and concern single groups only.
- The local-search "best" (fewest violated line orbits) is not a usable proxy: several near-misses with 1 violated
  orbit (e.g. p = 83, K = 6, `singer:19:1`) were then shown UNSAT-inv by CaDiCaL.

## Not evidence
- No K = 5 set for any p in 47..151 among the groups above (369 instances, plus 300 s focused runs at p = 47 tetra,
  53 `singer:7:1`, 61 octa); p = 53 octa and p = 59 octa at K = 5 are UNSAT-inv (CaDiCaL).
- No K = 6 set at 59, 71, 73, 83..151; the K = 6 sweep hit its 38 min cap before the largest instances.
- No K = 7 set at p = 151.

## Files
- Scripts: `worker.py` (CNF + CaDiCaL), `cpworker.py` (CP-SAT), `ls.c`/`ls2.c` (local search; `ls2` is the weighted one),
  `lsdrive.py`/`lsdrive2.py` (build, solve, self-check, write witness), `pass.py`/`pass2.py` (parallel sweeps),
  `focus.sh` (300 s runs), `verify3.sh` (three verifiers).
- Logs: `logK5a.txt`, `logK5a_partial_unweightedLS.txt`, `logK5b.txt`, `logK6.txt`, `logfocus.txt`, `logK7.txt`;
  merged `all_results.txt`; tables `summary.md`.
- Witnesses: `wit/*.txt`, `wit/SHA256SUMS`.
