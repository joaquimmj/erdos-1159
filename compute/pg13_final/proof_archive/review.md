# Adversarial review of W1 (proof archive), compute/pg13_final/proof_archive/

Reviewer re-ran everything below locally (at most 2 cores, `nice -n 19`), with tools independently checked against the
pins: drat-trim at 2e3b2dc (git HEAD of the source tree; binary sha fcc6f026...), `lrat-check-strict.c` sha
e22e60b1... and `lrat-check.c` sha bf07c2ac... (equal to STRICT_SRC_SHA / LRAT_SRC_SHA of `compute/xcc/tools.sh`),
`lrat-trim.c` sha 16236d5a... (= TRIM_SRC_SHA, version 0.2.1-rc3), CaDiCaL e4d9bd93 (3.1.0), kissat 8af8e56f (4.0.4),
xccl 1.3. The binary hashes equal those in the chunks' `tools.txt`. The script hashes in `tools.txt` equal the current
files. The repo HEAD is now 73945c0, not 50b26364, but `git diff 50b26364 HEAD -- compute src results` is empty.
No files other than this review were changed.

## Per-claim verdicts

| # | claim | verdict | evidence |
|---|---|---|---|
| 1 | `SHA256SUMS` file hashes (cbee3b57..., 58b1e6dd..., 39b8e9b2...) | CONFIRMED | recomputed |
| 2 | every stored file matches `SHA256SUMS` | CONFIRMED | `sha256sum -c` rc=0 on all three chunks: 30 + 7,259 + 47 proof files, plus manifest/items/tools; no extra or missing files in `proofs/` |
| 3 | manifest hash columns agree with `SHA256SUMS` | CONFIRMED | 0 mismatches over 7,336 files |
| 4 | sizes: B825P 124,958 B; T4 1,117,592,761 B; SAMPLE "6.0 GB" | CONFIRMED | `du -sb`: SAMPLE is 6,362,459,698 B (6.36 GB = 5.9 GiB) |
| 5 | B825P 30/30 OK, all three checkers | CONFIRMED | independent re-check of all 30 (own script, not `verify_stored.sh`): zst sha in SHA256SUMS, CNF rebuilt by mkcnf.py equal to the full sha256 in the ORIGINAL log line (`cover-pure`, run 47426266247), drat-trim `s VERIFIED`, lrat-check-strict rc 0 `c VERIFIED`, lrat-trim rc 20 `s VERIFIED`, last LRAT step is the empty clause |
| 6 | B825P proof_match 30/30 | CONFIRMED | manifest `drat_sha256` equals the full logged proof sha256 for 30/30 |
| 7 | T4 7,259/7,259 OK, proof_match 7,259/7,259 | CONFIRMED (hashes); SAMPLED (checkers) | all 7,259 manifest CNF and DRAT hashes equal the sha16 in `results/counting/lemmaT/n4/drat_items.txt`. Independent checker re-run on 250 items (240 random, seed 20261212, plus the 10 largest DRATs): 250/250 pass all three checkers, CNF hash equal to the original log |
| 8 | SAMPLE 47 kept and OK | CONFIRMED on 42/47 | re-checked all non-route-C items (T3 6, B627 4, B825C 4, B825 2, BLX 12) and 14 of 19 route-C items: 11 with solve time under 170 s, plus the largest, 11-34 (24.2 M lemmas). Five route-C items of 8-31, 9-31, 9-32, 10-32 and 10-33 (solve time over 170 s) were not re-run. Every re-checked item passes both LRAT checkers, and its CNF hash equals the logged hash where one exists |
| 9 | derived LRAT reproducible (`drat-trim -L` deterministic) | CONFIRMED | in all 322 re-checks the LRAT sha256 equals the manifest's `lrat_sha256` |
| 10 | bit-for-bit regeneration: B627 707, T3 1441, B739 12484 | CONFIRMED | regenerated locally. B627 707: d6dffef2...ad288, equal to the full logged sha256. T3 1441: proof edcb7a367e5575c5, equal to the log. B739 12484 (kissat): proof f35d5b6dc9c60482 and CNF 53940b8c9c0015a0, equal to the log; drat-trim `s VERIFIED`, 536 RAT lemmas in the core. Also the 4 sampled B627 DRATs have exactly the logged `proof_bytes` |
| 11 | route C "reproduces" with xccl 1.3 | PARTLY | only lemma counts were logged for route C, no proof hashes. So for route C, "bit for bit" means equal lemma count, not equal hash. 5 cases (1.0/1.2) give different, new proofs, as stated |
| 12 | CNF rebuild = paper's generator | CONFIRMED where hashes exist | the binding is the original logged CNF hash, and it holds on every item re-checked (T3, T4, B627, B739, B825, B825C, B825P, C). mkcnf.py's BLX branch has the same text as `q13_9_28_lx/item.sh` (body = lines not starting with c/p; header nc+13; units.py). The 10-31 gen2/units/item.sh are byte-identical to the 9-28 ones. **BLX leaves have no logged CNF or proof hash** (sha_match n/a). I checked the logged `base=` hash for two BLX items, one 9-28 and one 10-31: the rebuild matches. The leaf proofs are therefore new proofs, bound to the paper only through the base hash and units.py, never to the original run |
| 13 | items lists complete | CONFIRMED | `items.py --count`: T3 1,711, T4 7,259, B627 3,346, B739 18,480, B826 6,600, B825 6,600, B825C 7,680, B825P 30, BLX928 1,016,400, BLX1031 435,600, C 575,148, all equal to the inventory and the paper |
| 14 | encoding covers exactly the case (no silent restriction) | CONFIRMED for what is stored | mkcnf output is byte-identical to the logged formulas, so it adds and drops nothing. For 8-25, each of the 30 covers' cube sets equals the set of B825C leaves of that item (7,680 leaves, all `[s VERIFIED]`; `check_cnc_8_25.txt` CASE CLOSED). The 8-25 log has no `split`/`cover-F` lines, so the 30+7,680 items are the whole closure |
| 15 | positive / negative controls | DONE BY REVIEWER (the archive has none) | negative: T4 item 0 DRAT truncated to half gives NOT VERIFIED; checked against item 1's CNF, NOT VERIFIED; CNF without its 2,559 unit clauses, NOT VERIFIED; one hint dropped in the derived LRAT, rejected by both LRAT checkers; LRAT against another CNF, rejected. Positive: T4 item 0 without the units is SAT (CaDiCaL), and the B825P cover minus one cube is SAT, so the units and every cube matter. dcnf.py at p=11 on Klein's PG(2,11) split (same builder as route C, `--p 11`) gives xccl RELAXED-SAT with a solution for Z=1,8,10 and Z=2,4,6 |
| 16 | B739/B826: drat-trim only (RAT) | CONFIRMED | 536 RAT lemmas in the core of B739 12484; the LRAT checkers reject. In `sample_results.tsv` these 7 rows say `FAIL` (older sample_item.sh), not `OK-DRAT`; this labelling is confusing but documented |
| 17 | size and runner-h extrapolation | PLAUSIBLE, with two inconsistencies | the per-case route-C TB values sum to 55.1 TB; BLX 700+1,672 = 2.37 TB; B739+B826 = 220 GB; tier 1 runner-h 48+8+31+3 = 90; tier 2 148+327 = 475. (a) The tier-1 "~32 GB" (upper ~88 GB) leaves out the sample LRAT.zst (6.4 GB) that README section 4 puts in record 1: about 38 GB, upper about 96 GB. (b) The route-C "±4 TB" is not produced by `estimate.py`: estimate_out.tsv gives 55.1–55.2 TB, because 12 of the 16 cases have a single sample item. The ±4 TB is an unsupported hand estimate |
| 18 | workflow `regen_proofs.yml` | NOT TESTED (no network); reviewed by reading | logic consistent with regen_chunk.sh. Risk: BUDGET 17,500 s + TO 7,200 s per tool exceeds the 355-min job timeout, so a long item started late can kill the job before `SHA256SUMS` is written. `apt-get install` runs without `apt-get update` |
| 19 | `paper_snippet.tex` numbers | CONFIRMED numbers; wording issues | 55 TB, 2.4 TB, 220 GB, tool pins and the 5 changed route-C cases match. Issues: (i) it states that T3, 6-27 t4=39 and 8-25 "are stored", which is true only after the tier-1 dispatch: of the paper-used families, only the 30 B825P covers are stored now. Do not apply it before then. (ii) "the hash of its proof" for BLX and route C will be new hashes; the original runs logged none (BLX) or only lemma counts (C). The snippet should say this explicitly. (iii) `lrat-trim~0.2.1` should be 0.2.1-rc3. (iv) `\cite{zenodo}` has no bibitem yet |
| 20 | nothing committed or uploaded | CONFIRMED | `git status` clean; `store/` is gitignored |

## Scope note
This step addresses only the first of the user's three points (proofs not stored). 6-27 with t4=40 and 7-24 with
t4=38 are not handled here; they are covered by the `c627_t40/` and `c724_t38/` siblings. The SAMPLE chunk has no
`tools.txt`.

ACCEPT: yes — every stored certificate re-checks (sha256 recomputed on all 7,336 files; 322 proofs re-verified independently with all three checkers, all bound to the original logged CNF hashes; three logged proof hashes reproduced bit for bit; controls behave correctly). The caveats are documentation fixes, not defects: tier-1 size leaves out the sample, the ±4 TB route-C band is unsupported, the snippet must wait for the dispatch and must say BLX/route-C proof hashes are new, and BLX leaves have no logged hash.
