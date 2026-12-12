# Adversarial review of wave-22 lead B (local search for group-invariant sets), 12 Dec 2026

Reviewer scripts and outputs are in scratch:w22/reviewB/:
- `myverify.py`: my own checker. It normalises the points, rejects duplicates and enumerates all p²+p+1 lines with numpy.
- `singer.py` and `coset.py`: my own Singer difference-set model.
- `osat.py`: my own orbit-model SAT encoding (union-find orbits, totalizer, CaDiCaL 1.5.3 via pysat).
- `fit.py`: the growth fits.

Nothing was committed and nothing external was contacted.

## Verdict per claim

| # | Claim | Verdict | Reason |
|---|---|---|---|
| 1 | The 17 witness files are valid cap-K blocking sets | **CONFIRMED** | SHA256SUMS match. My checker, `src/verify.py`, `verify_pairs.py` and `indep_check.py -I` all print OK for all 17 files. The histograms agree across all four programs and sum to p²+p+1. |
| 2 | p = 67 and p = 79 sets are single orbits of index-21 Singer subgroups | **CONFIRMED** (histogram level) | My own perfect difference set D gives class counts mod 21 with max 6 and min 1 at both primes. The coset histograms 217·[4,6,1,4,3,3] and 301·[4,3,1,4,3,6] equal the lead's histograms exactly. This is KNOWN (plasma single-orbit scan; wave4). |
| 3 | "New compared with dossier and sweep memo": 31, 37, 43 ≤ 5; 47, 53, 61, 79 ≤ 6; 127, 131, 149 ≤ 7 | **REFUTED as novelty** (true only against those two files) | The repo already had all of these bounds except 127 and 131 before this wave (details below). |
| 4 | p = 41 toruscyc:4 set has "the same line histogram as the sweep's tetra set" | **CONFIRMED, understated** | It is the identical 99-point set (same coordinate lines as `sweep_p41_151/witnesses/p41_K5.txt`). |
| 5 | Local search finds a cap-5 tetra set at p = 41 in 1 to 3 s, where kissat took 4436 s | **CONFIRMED in substance** | I re-ran the lead's `ls2`. This is not independent code, only a timing reproduction. With new seeds 11/22/33 it took 8.2 s, 0.1 s and 12.5 s on a loaded machine, so "1–3 s" is seed-dependent. All three outputs verify, with the same histogram as the sweep set but different point sets. Caveat: the same set is found by CaDiCaL in 0.1 s under the larger group toruscyc:4 (45 orbits). So for this instance, choosing a better group matters as much as the solver. |
| 6 | CaDiCaL UNSAT (invariant-only) at p = 53 octa K = 5 and p = 59 octa K = 5 | **CONFIRMED** as solver output, uncertified | My own encoding gives UNSAT in 13.9 s and 79.5 s, with orbit counts 141 and 171 equal to the lead's. Two encodings agree, but there is no DRAT, and the claim covers octa-invariant sets only. |
| 7 | p = 83 K = 6 singer:19:1 is UNSAT although the local search ended 1 orbit short | **CONFIRMED** (uncertified) | My encoding gives 123 orbits, UNSAT in 33.7 s. The point that the local search's "best" is a poor proxy stands. |
| 8 | Run counts: about 860 total, 369 K = 5 runs | **CONFIRMED with ambiguity** | `all_results.txt` has 861 lines (536 K=5, 290 K=6, 35 K=7). `logK5b.txt` has 369 lines. "369 runs for 47..151" does not match the 456 K=5 rows with p ≥ 47 in the merged file; logK5a rows are also included. This is bookkeeping only. |
| 9 | No K = 5 found at 47..151, no K = 6 at 59, 71, 73, 83..151, no K = 7 at 151 | **CONFIRMED as log content; NOT evidence** | Mostly local-search timeouts (30–300 s) plus uncertified single-group UNSATs. |
| 10 | Fit K = 0.08 + 1.47 ln p, through-origin 1.485 ln p, RSS 3.75; constant RSS 16.35; ratio about 1.4 to 1.05 ln p | **CONFIRMED arithmetic** | I recomputed 0.0767 + 1.4677 ln p (RSS 3.752), 1.4852 ln p (RSS 3.754), constant 6.423 (RSS 16.35), ratio 1.4145. |
| 11 | "Looks logarithmic, consistent with NO"; "data do not support YES" (memo wording) | **OVERCLAIM / REFUTED as evidence** | See the growth section below. |
| 12 | Smallest-verified-cap table 29..151 | **CONFIRMED values, sources wrong** | The values agree with everything in the repo that I found (no ≤ 6 at 59, 71, 73, 83+; nothing ≤ 7 at 151). The "here" attributions are wrong for 31, 37, 43, 47, 53, 61, 79 and 149. The table also omits the repo's verified cap-7 sets at 173 and 197, which matter for the growth reading. |
| 13 | Caveats 1–4 (search effort, invariant class, saturation, no DRAT) | **CONFIRMED and appropriate** | Caveat 3 is if anything understated. |
| Citations | Only the repo's 1.05 ln p model (BARRIERS_INDEX row, wave15) | **CONFIRMED exists** | There are no external citations to check. |

## Details

### Novelty (claim 3)
Each bound already in the repo before wave 22, with the repo file it comes from:

| Bound | Where it already was |
|---|---|
| c(31) ≤ 5 | Identical 77-point set in wave4, wave9, wave15 and wave16. Wave15's memo says 31 and 43 ≤ 5 are "déjà connues". |
| c(37) ≤ 5 | Wave2 (77 points). The lead's 93-point torus:3 set is identical to sets in wave3, wave4 and wave16. |
| c(43) ≤ 5 | Identical 101-point set in wave15. |
| c(47) ≤ 6 | Identical 148-point set in wave4 (`final/PG2_47_cap6_148pts.txt`) and wave9. |
| c(53) ≤ 6, c(61) ≤ 6 | Wave2 memo ("c(PG(2,53)) ≤ 6, c(PG(2,61)) ≤ 6", three verifiers). |
| c(79) ≤ 6 | plasma-ai/erdos (PRIOR_ART.md l.48: "6 for 31,37,67,79"), and wave4 (`PG2_79_cap6_301pts.txt`). |
| c(149) ≤ 7 | Wave9/wave10: 595-point torus K_3 set (`W10-status/ver/torus_p149_r3_C7.txt`). I re-verified it with my checker: OK, max 7. |

- **What is new to the repo:** only c(PG(2,127)) ≤ 7 and c(PG(2,131)) ≤ 7. I found no prior file or memo with either.
- **Other new items** are only new sets for known bounds: smaller or different witnesses, e.g. 496 points at p = 149 against 595 before, and 159 points at 53.
- **Literature novelty** (Illés–Pisinger tables) is still unchecked, as the lead says.

### Growth (claim 11)
- **The plateau continues past the fitted range.** The repo already contains verified cap-7 sets at p = 173 (691 points) and p = 197 (787 points); I re-verified both with my checker. The fit 1.485 ln p predicts 7.65 and 7.84 there. So the cap-7 plateau runs from p = 83 to at least p = 197 (ln p from 4.42 to 5.28). The "nothing ≤ 7 at 151" is very likely a search gap, not a jump.
- **Saturating fits are better, not just as good.** Over the same 26 points, K = K∞ − a·exp(−b(ln p − ln 29)) gives RSS 3.86 (K∞ = 7), 3.10 (K∞ = 7.5) and 3.03 (K∞ = 8), against 3.75 for the log fit. A two-level step (5 for p ≤ 43, constant after) gives RSS 3.81.
- **The data cannot tell log from saturation.** They do not favour "NO" over "YES". "Looks logarithmic", and the memo's "do not support YES", are not justified.
- **What the data are:** upper bounds from a fixed effort on a special class. They are not estimates of c(PG(2,p)).

## Overall verdict
- **The computation is honest and the witnesses are correct.** All 17 sets verify under four independent checkers. The uncertified UNSAT claims I re-ran (53 octa K5, 59 octa K5, 83 singer:19:1 K6) reproduce with an independent encoding.
- **The novelty claim is mostly wrong.** Of the ten "new" bounds, eight were already in the repo (wave2/4/9/10/15) or in plasma. Only **c(PG(2,127)) ≤ 7 and c(PG(2,131)) ≤ 7** are new to the repo, and their literature novelty is unchecked.
- **The growth reading is overstated.** Saturating curves fit the 26 points better than 1.485 ln p. The repo's cap-7 witnesses at 173 and 197 extend the plateau.
- **Nothing here bears on #1159 in either direction.**

Most important surviving fact: c(PG(2,127)) ≤ 7 (390 points, torus:3) and c(PG(2,131)) ≤ 7 (468 points, torus:5). Both are verified by four programs and are new to the repo.
