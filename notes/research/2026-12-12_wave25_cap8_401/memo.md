# Wave 25: cap-8 search at the 19 primes 401..509 with the compute/lsinv driver (local run)

Date: 12 December 2026. Run locally on 4 cores, 12:03-14:01 UTC (about 2 h). The repo code was not edited. The
directory `compute/lsinv` was copied to scratch:w25/lsinv/ and built there (`gcc -O2` for orbinc.c and lsinv.c).
Logs, the per-prime parse and the runner are in scratch:w25/ (logs/p<p>_K8.log, logs/p461_K7.log, parse_all.txt,
table.md, run_all.sh, driver_w25.py, rv/).

Question: do cap-8 blocking sets of PG(2,p) (any symmetry group the driver knows, not only K_r) persist above p = 400?
Before this run, the largest prime with a verified cap-8 set in the repo was 397 (wave 23, kr:3), and wave 24 found
that the K_r family kr:3 dies after 397 (EXHAUSTED at 401).

## Answer in one line
Yes at one prime: a verified cap-8 set at **p = 461** (1713 points, one orbit of singer:571:1). No set was found at
the other 18 primes in 401..509; those are timeouts, not evidence.

## What was run (exactly)
- Driver: a scratch copy of `compute/lsinv/driver.py`, named `driver_w25.py`. Its only change is the ordering line.
  The original line
  `order = sorted(inst, key=lambda s: (inst[s]['nP'], -inst[s]['order'], s))`
  became
  `order = sorted(inst, key=lambda s: ((s.startswith('kr:') if krlast else False), inst[s]['nP'], -inst[s]['order'], s))`
  with `krlast = os.environ.get('LSINV_KRLAST', '0') == '1'`. With LSINV_KRLAST=1 all `kr:r` specs go after every
  other spec (singer, torus, toruscyc, hesse, hesse_sub, klein, icosa, octa, tetra). Each part is still ordered by
  number of point orbits.
  - Why: kr instances have about p+6 orbits, fewer than most other groups at these p. The original order would put
    roughly 80-160 kr classes first, and wave 24 found that kr:3 has no cap-8 set at 401.
- Environment: LSINV_KRLAST=1, LSINV_SLICE0=8 (round-0 dfs slice; default 60), LSINV_SLICE1=30 (round-1 slice;
  default 60). LSINV_MAXORB and LSINV_MAXNZ were left at their defaults (20000, 1.2e7).
  - Why the short slices: with the default 60 s round-0 slice, round 0 alone (about 90-190 instances, 4 workers)
    would take far more than the 6-minute budget per prime.
- Command per prime: `python3 driver_w25.py p 8 360 out/p<p> 4`. That is cap 8 only, 4 workers, a 360 s budget
  that includes building the instances, and the primes in the order given.
- Cap 7 secondary rule: if cap 8 was found in under 180 s, run `driver_w25.py p 7 180`. This triggered only at 461.
- Revisit (14 min budget left at the end): there was not enough time for a second full driver pass. Instead, one
  local-search run (`lsinv inst 8 7 120 ls 25`, 120 s, 4 in parallel) was made on 10 moderate-orbit non-kr instances
  that had timed out.
- Coverage limits of this run:
  - With these slices, round 1 (ls 30 s + dfs 60 s) reached only part of the non-kr specs (0-9 per prime got a
    local-search run). A few kr specs also got a 30 s local search in round 1 (2 at 401, 4 at 419, 6 at 443, 1 at
    467, 1 at 503), and at 419 and 443 some also got dfs runs of up to 60 s; all other kr specs got only round 0's
    8 s dfs.
  - At p = 499, 24 of the 163 kr classes were never run.
  - During the p = 463 run, the src/verify.py check of the p = 461 witness (5 min, 1 core) competed with the 4
    workers.
- The driver skips specs whose estimated orbit count exceeds 20000. These were singer:3:*, singer:7:0 and, at
  p >= 491, tetra (listed per prime in the logs).

## Solid (verified witness)
| p | K | spec | \|S\| | search time |
|---|---|---|---|---|
| 461 | 8 | singer:571:1 | 1713 | dfs 2 nodes, 0.00 s; driver 7 s including building 119 instances |

- **File:** `witnesses/p461_K8_singer_571_1.txt`, plain `x y z` lines. sha256
  bf65bb08dc58c5a92890a3bbdf633012cd67622d94ff5186e8da4d0c4fa2203e (`SHA256SUMS`; `sha256sum -c` OK).
- **Four checkers, all OK:**
  - `compute/lsinv/verify_lines.py` (min 1, max 8);
  - `compute/sweep/verify_pairs.py` (cap <= 8);
  - `src/verify.py` (all 212983 lines, min 1, max 8; 5 min 17 s);
  - `python3 -I scratch:indep_check.py FILE 461 8`.
- **Line-count histogram** (all three line-scanning checkers agree): {1: 23982, 2: 46251, 3: 34260, 4: 44538,
  5: 18843, 6: 26266, 7: 8565, 8: 10278}, summing to 212983 = 461^2+461+1 lines.
- **Structure:**
  - p^2+p+1 = 212983 = 373 * 571. The group is the Singer subgroup C_571 extended by the Frobenius, of order 1713.
  - The set is a single regular orbit of 1713 = 3 * 571 points, i.e. three C_571-orbits permuted by the Frobenius.
  - This is the same shape as wave 23's p = 283 set (singer:1101:1, one orbit, 1101 points).
- **Consequence:** c(PG(2,461)) <= 8.
- **Novelty:** no witness or claim for p = 461 was found in the repo (a grep for p461 / p = 461 matched only an
  unrelated job id; a sibling wave-25 kr:3 table,
  `2026-12-12_wave25_singer_barrier/results/tab_r3C8_401_997.txt`, lists "p=461 r=3 C=8 total=0", which holds
  no set and does not conflict). The Illés-Pisinger 2001 tables are unread, so the status is **"not found in the repo"**, not
  "new".
- **Size:** 1713 = 3.72p points.
- **What it does not change:** this is a cap-8 result. The largest prime with a verified cap-7 set in the repo is
  still 197.

## Cap 7 at p = 461 (secondary, 180 s)
NOT_FOUND (no evidence).
- EXHAUSTED / TRIVIAL_UNSAT (group-only): singer:212983:1, singer:212983:0, singer:571:1, singer:373:1, singer:571:0,
  and 16 kr classes (kr:4, 12, 13, 53, 57, 98, 119, 124, 128, 129, 132, 143, 146, 155, 175, 204).
  - So the cap-8 orbit above is not a cap-7 set, and no singer:571:1-invariant cap-7 set exists.
- Timeouts: singer:373:0, torus:5, torus:4, toruscyc:5, icosa, toruscyc:4, octa, tetra, and 90 kr classes
  (kr:3 among them).

## Per prime, cap 8 (360 s each)
"EXH" means EXHAUSTED or TRIVIAL_UNSAT from `lsinv dfs 0`: no invariant cap-8 set exists for that group. It is a
solver verdict without a certificate and says nothing about other sets. "Timeout" means DFS_TIMEOUT or NOSOL: no
evidence.

| p | result | non-kr groups EXH | kr EXH / kr built | non-kr groups timed out | kr timed out |
|---|---|---|---|---|---|
| 401 | NOT_FOUND | singer:161203:1 singer:161203:0 singer:23029:1 singer:23029:0 | 13/82 | torus:5 torus:4 toruscyc:5 icosa toruscyc:4 octa singer:7:1 tetra | 69 |
| 409 | NOT_FOUND | singer:167691:1 singer:167691:0 singer:55897:1 singer:55897:0 | 23/108 | hesse torus:6 toruscyc:6 torus:4 icosa torus:3 toruscyc:4 hesse_sub toruscyc:3 octa tetra singer:3:1 | 85 |
| 419 | NOT_FOUND | singer:175981:1 singer:175981:0 singer:13537:1 singer:13537:0 | 0/77 | icosa singer:13:1 octa singer:13:0 tetra | 77 |
| 421 | NOT_FOUND | singer:177663:1 singer:177663:0 singer:59221:1 singer:59221:0 | 2/78 | torus:7 hesse torus:6 klein torus:5 toruscyc:7 toruscyc:6 torus:4 toruscyc:5 icosa torus:3 toruscyc:4 hesse_sub toruscyc:3 octa tetra singer:3:1 | 76 |
| 431 | NOT_FOUND | singer:186193:1 singer:186193:0 singer:26599:1 singer:26599:0 singer:2779:1 singer:2779:0 singer:469:1 singer:397:1 singer:469:0 | 1/103 | singer:397:0 singer:67:1 torus:5 toruscyc:5 singer:67:0 icosa octa singer:7:1 tetra | 102 |
| 433 | NOT_FOUND | singer:187923:1 singer:187923:0 singer:62641:1 singer:62641:0 singer:5079:1 singer:5079:0 singer:1693:1 singer:1693:0 | 11/87 | singer:111:1 hesse torus:6 singer:111:0 singer:37:1 toruscyc:6 torus:4 torus:3 toruscyc:4 singer:37:0 hesse_sub toruscyc:3 octa tetra | 76 |
| 439 | NOT_FOUND | singer:193161:1 singer:193161:0 singer:64387:1 singer:64387:0 singer:6231:1 singer:2883:1 singer:6231:0 singer:2077:1 singer:2883:0 singer:961:1 singer:2077:0 singer:961:0 singer:201:1 | 1/143 | singer:93:1 singer:201:0 hesse torus:6 singer:67:1 toruscyc:6 singer:93:0 singer:31:1 singer:67:0 icosa torus:3 hesse_sub singer:31:0 toruscyc:3 octa tetra | 142 |
| 443 | NOT_FOUND | singer:196693:1 singer:196693:0 singer:28099:1 singer:28099:0 | 0/83 | octa singer:7:1 tetra | 83 |
| 449 | NOT_FOUND | singer:202051:1 singer:202051:0 singer:2083:1 singer:2083:0 | 14/99 | singer:97:1 torus:7 klein toruscyc:7 singer:97:0 torus:4 icosa toruscyc:4 octa tetra | 85 |
| 457 | NOT_FOUND | singer:209307:1 singer:209307:0 singer:69769:1 singer:29901:1 singer:69769:0 singer:29901:0 singer:9967:1 singer:9967:0 | 26/122 | hesse torus:6 toruscyc:6 torus:4 singer:21:1 torus:3 toruscyc:4 hesse_sub toruscyc:3 octa singer:21:0 singer:7:1 tetra | 96 |
| 461 | FOUND | singer:571:1 (one orbit), 1713 points, dfs 0.00 s, driver 7 s incl. build | 119 | - | - | - |
| 463 | NOT_FOUND | singer:214833:1 singer:214833:0 singer:71611:1 singer:71611:0 singer:11307:1 singer:11307:0 singer:3769:1 singer:3769:0 | 1/109 | torus:7 hesse torus:6 singer:57:1 klein toruscyc:7 toruscyc:6 singer:57:0 singer:19:1 torus:3 hesse_sub toruscyc:3 octa singer:19:0 tetra | 108 |
| 467 | NOT_FOUND | singer:218557:1 singer:218557:0 singer:11503:1 singer:11503:0 | 0/116 | singer:19:1 octa singer:19:0 tetra | 116 |
| 479 | NOT_FOUND | singer:229921:1 singer:229921:0 singer:5347:1 singer:5347:0 | 0/119 | singer:43:1 icosa singer:43:0 octa tetra | 119 |
| 487 | NOT_FOUND | singer:237657:1 singer:237657:0 singer:79219:1 singer:33951:1 singer:79219:0 singer:33951:0 singer:11317:1 singer:11317:0 | 0/122 | hesse torus:6 toruscyc:6 singer:21:1 torus:3 hesse_sub toruscyc:3 octa singer:21:0 singer:7:1 tetra | 122 |
| 491 | NOT_FOUND | singer:241573:1 singer:241573:0 singer:6529:1 singer:6529:0 | 0/106 | torus:7 klein torus:5 toruscyc:7 singer:37:1 toruscyc:5 icosa singer:37:0 octa | 106 |
| 499 | NOT_FOUND | singer:249501:1 singer:249501:0 singer:83167:1 singer:35643:1 singer:83167:0 singer:35643:0 singer:11881:1 singer:11881:0 singer:2289:1 singer:2289:0 singer:763:1 singer:327:1 singer:763:0 | 0/163 | singer:327:0 singer:109:1 hesse torus:6 singer:109:0 toruscyc:6 singer:21:1 icosa torus:3 hesse_sub toruscyc:3 octa singer:21:0 singer:7:1 | 163 (24 never run) |
| 503 | NOT_FOUND | singer:253513:1 singer:253513:0 singer:19501:1 singer:19501:0 | 0/125 | singer:13:1 octa singer:13:0 | 125 |
| 509 | NOT_FOUND | singer:259591:1 singer:259591:0 singer:6037:1 singer:6037:0 | 0/126 | singer:43:1 torus:4 icosa toruscyc:4 singer:43:0 octa | 126 |

kr classes EXH (group-only):
- 401: 8 9 24 56 72 73 104 105 115 136 152 153 185
- 409: 8 9 16 32 33 40 41 56 57 64 65 81 88 104 105 112 128 129 160 161 177 184 201
- 421: 55 118
- 431: 65
- 433: 8 40 41 56 57 88 89 104 105 184 201
- 439: 25
- 449: 8 9 24 25 41 72 73 88 89 105 120 121 185 217
- 457: 8 9 16 17 32 33 40 41 56 64 80 81 88 105 112 113 129 136 137 160 176 177 184 201 208 225
- 463: 17

**kr:3 timed out at 8 s at every prime here.** This run therefore gives no new verdict on kr:3 above 401. The 401
EXHAUSTED verdict is from wave 24.

**Revisit (ls 25%, 120 s, seed 7), all NOSOL.** The number is "best", the fewest violated line orbits reached.
- p421 torus:7 9
- p431 singer:67:1 9
- p433 singer:111:1 4
- p439 singer:93:1 6
- p439 singer:67:1 8
- p449 singer:97:1 6
- p449 torus:7 9
- p463 singer:57:1 15
- p499 singer:109:1 7
- p499 singer:327:1 2 (already EXHAUSTED by dfs in the main run, so this run was redundant)

## Not evidence
- The 18 NOT_FOUND primes (401..509 except 461). Every group not listed as EXH timed out after a few seconds of
  search (8 s dfs, and for some non-kr groups 30 s ls + up to 60 s dfs, or 120 s ls in the revisit). Most groups at
  these p have 1000-20000 orbits (torus, icosa, octa, tetra, singer:d with small d), where an 8 s dfs is far from
  complete.
- In particular, nothing here says that cap-8 sets are absent at 401..509, or that the kr family has none there.

## Reading
- **Cap 8 does persist above 400**, at least at p = 461 and in the Singer few-orbit form.
- Heuristic reading: the one-orbit version of this form needs a divisor d of p^2+p+1 with 3d in roughly 3.5p-4p
  and the right incidence pattern (wave 23 also has a multi-orbit Singer cap-8 set, singer:73:1 at p = 283). In
  401..509 only p = 461 has such a divisor. Few primes have one, so whether such sets appear at a given p depends on the arithmetic of p^2+p+1. This is a few-orbit
  "lottery" hit, not a sign that cap-8 sets are found easily at every p.
- At 18 of 19 primes this budget found nothing, against 27/33 for 199..397 in wave 23. The searches here were much
  shorter per group, though, so the drop is not a measured rate.
- Nothing here settles Erdős #1159.

## Hygiene
- No repo file was edited outside this directory, and nothing was committed or pushed.
- This directory is listed in `.git/info/exclude`. Committing it would need `git add -f` or removing that line.
