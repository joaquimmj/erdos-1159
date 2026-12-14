# Archiving the DRAT/LRAT proofs of c(PG(2,13)) = 5

This directory makes the clausal proofs behind the computational refutations of
`paper/pg13/main.tex` archivable.  It contains

| file | purpose |
|---|---|
| `inventory.tsv` | every computational refutation the paper uses: generator, run script, run ids, verdict logs, acceptance rule, logged runner time, logged proof information |
| `inv_routec.py`, `inv_routec_lib.py` | route-C inventory from the `XITEM` lines of `results/q13_*/xcc_*/job_*.txt` |
| `mkcnf.py` | rebuilds the CNF of any item byte-identically from the repository generators |
| `items.py` | deterministic item lists and chunking (`--count`, `FAMILY CHUNK CHUNKS`) |
| `regen_item.sh` | one item: CNF -> solver proof -> drat-trim (DRAT -> LRAT) -> lrat-check-strict and lrat-trim -> zstd; one manifest line |
| `regen_chunk.sh` | one chunk of a family: `tools.txt`, `items.tsv`, `manifest.tsv`, `proofs/`, `SHA256SUMS` |
| `verify_stored.sh` | independent re-check of a stored chunk (sha256, CNF rebuild, drat-trim, both LRAT checkers) |
| `sample_item.sh`, `plan_sample.py`, `sample/` | stratified size sample (54 items) |
| `estimate.py`, `sample/estimate_out.tsv` | extrapolation of stored sizes and runner hours with bands |
| `regen_proofs.yml` | DRAFT GitHub Actions workflow (not installed) |
| `DISPATCH.md` | exact dispatch commands, runner hours, artifact sizes |
| `paper_snippet.tex` | proposed replacement text for the paper (not applied) |
| `store/` (not committed) | locally produced stored proofs, see section 5 |

Tool pins: drat-trim 2e3b2dc0ecf938addbd779d42877b6ed69d9a985; lrat-check-strict (patched lrat-check.c, as in
`compute/xcc/tools.sh`); lrat-trim 0.2.1-rc3; CaDiCaL 3.1.0 (e4d9bd93af444c6575a908a24da2c4130cb2a1c7); kissat 4.0.4
(8af8e56f174b778aef3aa45af9f739b2a5f492c2); xccl 1.3.  Every chunk directory records the repository commit and the
sha256 of every script and binary in `tools.txt`.

## 1. Inventory

| family | paper statement | items | logged runner time | logged proof info |
|---|---|---:|---:|---|
| T3 | Prop. tmax(a), frame reduction | 1,711 | 44.3 h | DRAT, verdicts only |
| B627 | Prop. B627a (6-27, t4=39) | 3,346 | 8.0 h | 98.86 GB text DRAT (max 0.55 GB) |
| B739 | Prop. B739 (7-24, t4=39) | 18,480 | 141.6 h | kissat DRAT |
| B826 | Prop. B826 (8-26) | 6,600 | 315.3 h | kissat DRAT |
| B825C + B825P | Prop. B825 (8-25 cube-and-conquer + 30 covers) | 7,680 + 30 | 28.5 h | DRAT |
| B825 | 8-25 primary split (cross-check only) | 6,600 | 29.4 h | DRAT |
| BLX928 | Prop. B928 (9-28) | 1,016,400 leaves | ~480 core-h | DRAT, leaf lines bound by digest |
| BLX1031 | Prop. B928 (10-31) | 435,600 leaves | ~1,660 core-h | DRAT |
| C | Prop. routeC (16 cases 7-25 ... 11-34) | 575,148 | 5,597 h | LRAT streamed, 1.466e12 lemmas |
| T4, T5/T6, SYM | remarks / cross-checks, not used | 7,259 / - / - | 2.35 h / 2.2 h | DRAT |
| route A, 6-27 t4=40 | level-two certificates; exhaustive search | - | - | no clausal proof (not in scope here) |

## 2. Reproducibility (key finding)

With the pinned solvers the original proofs are reproduced **bit for bit**: B627 cube 707 (proof sha256
`d6dffef2403063d8296175104121f3c14206b3dfb20f2ed5b4cdf426017ad288`, equal to the logged hash), T3 frame 1441, the B825
covers (30/30), B739 item 12484 (kissat), and all 7,259 T4 items (`proof_match` column).  xccl 1.3 reproduces
the logged lemma counts of the route-C cases that were run with 1.3 (e.g. 7-26 item 37: 262,131 lemmas).  The cases
7-25, 8-27, 9-29 (logged with xccl 1.0) and 10-32, 11-34 (1.2) give proofs with fewer lemmas under 1.3 (ratio
0.08-0.32); those proofs are new, not reproductions, and are checked like the others.  drat-trim `-L` is
deterministic, so the derived LRAT hash is reproducible as well.  Hence a hash in a manifest binds a proof that anyone
can regenerate and re-check, even if the file itself is not stored.

## 3. Measured sizes and extrapolation

Sample: 54 items, stratified by family and by logged time, including the slowest item of each family
(`sample/plan.tsv`, `sample/sample_results.tsv`).  Every sampled item was re-checked: route C, T3, B627, B825C, B825
and BLX by drat-trim (or streaming) and both LRAT checkers (47 items); B739 and B826 (7 items) by drat-trim only (the
kissat proofs contain RAT lemmas in the core, which the two RUP-only LRAT checkers reject).

Compression (measured): route-C text LRAT 55 MB -> zstd-3 15.4, -9 13.2, -19 11.3 MB, xz -9e 11.1 MB.  Binary DRAT
3.0 MB -> zstd-3 1.61, -19 1.32, xz -9 1.19 MB.  zstd -19 is within 2-10 % of xz and decompresses much faster; it is
used throughout.  For DRAT families the stored DRAT.zst is 2.5-3x smaller than the corresponding LRAT.zst, so the
DRAT is stored and the LRAT is re-derived by drat-trim when checking.

Extrapolation (zstd -19; band = min/max per-item ratio over the sample; `sample/estimate_out.tsv`):

| family | stored | estimate | band | est. runner-h |
|---|---|---:|---:|---:|
| T3 | DRAT.zst | 15.6 GB | 13.1-25.7 GB | 48 |
| B627 | DRAT.zst | 2.9 GB | 1.8-16.6 GB | 8 |
| B825C (+B825P) | DRAT.zst | 12.3 GB | 10.3-45.8 GB | 31 |
| B739 | DRAT.zst | 77 GB | 63-131 GB | 148 |
| B826 | DRAT.zst | 143 GB | 126-216 GB | 327 |
| B825 (cross-check) | DRAT.zst | 20.4 GB | 16.4-30.8 GB | 33 |
| BLX928 | DRAT.zst | 700 GB | 476-1,077 GB | 743 |
| BLX1031 | DRAT.zst | 1,672 GB | 538-2,974 GB | 2,596 |
| T4 (not used) | DRAT.zst | 1.12 GB (measured, all 7,259 items) | - | 3 |
| C (16 cases) | LRAT.zst | 55 TB (raw text 273 TB) | +-4 TB | ~5,600 |

Route C per case (TB, zstd -19): 7-25 0.25, 7-26 1.08, 7-27 7.6, 7-28 1.42, 8-27 0.41, 8-28 1.79, 8-29 7.05, 8-30
11.3, 8-31 7.5, 9-29 0.26, 9-30 1.56, 9-31 7.8, 9-32 3.98, 10-32 1.02, 10-33 1.32, 11-34 0.77.  The route-C band is
narrow because compressed bytes per lemma vary little (191-241 bytes/lemma raw, compression ratio 0.23-0.24); the
dominant uncertainty is the per-case lemma count, which is logged.  The B627/B825C bands are wide because a few items
dominate; their upper ends are driven by single slow items and are unlikely jointly.

## 4. Archive design

Zenodo allows 50 GB per record.  Tiers:

1. **Stored, record 1 (~32 GB, band up to ~88 GB; split into two records if the real size exceeds 50 GB):**
   T3, B627, B825C, B825P (DRAT.zst), T4 (DRAT.zst, cross-check), all manifests, `tools.txt`, `SHA256SUMS`, the
   sample LRAT.zst files, this directory and a pinned source snapshot of the tools.
2. **Stored, records 2-6 (optional):** B739 (77 GB, 2 records), B826 (143 GB, 3 records).  If not stored they fall to
   tier 3.
3. **Hash-only regeneration:** BLX928, BLX1031 (~2.4 TB) and route C (~55 TB).  The record holds, per item, the CNF
   hash, the proof hash (DRAT/LRAT), lemma count and the verdict of every checker, plus the workflow that regenerates
   and re-checks any chunk.  Because the proofs are bit-reproducible with the pinned tools, the hashes bind them.

The workflow `regen_proofs.yml` implements tiers 1-3 (`keep=1` uploads the proofs, `keep=0` only manifests).

## 5. Produced locally

| chunk | items | verdict | checkers | stored | `SHA256SUMS` sha256 |
|---|---:|---|---|---:|---|
| `store/B825P_0of1` | 30 | 30 OK, proof_match 30/30 | drat-trim + lrat-check-strict + lrat-trim; re-verified by `verify_stored.sh` | 124,958 B | `cbee3b57ecd7610bc7a444ea9cc9b33cf7a3c60fe131b657cf67f0a842631362` |
| `store/SAMPLE` | 54 (47 kept) | 47 OK (three checkers), 7 B739/B826 drat-trim only (not kept) | 47/47 re-verified by `verify_stored.sh` | 6.0 GB LRAT.zst (zstd -9) | `39b8e9b22cd321b7e8c711cfd66211606d9dac003b3f6f1878321cd981a84e82` |
| `store/T4_0of1` | 7,259 | 7,259 OK, proof_match 7,259/7,259 | three checkers at production; re-verified by `verify_stored.sh` (`store/T4_0of1/verify_stored.out`) | 1,117,592,761 B DRAT.zst (zstd -19) | `58b1e6dd61b08d8e48c9a803e7f28695b3a0b4f78f871e2e43e8628df66aa8f8` |

Each chunk directory contains the sha256 of every proof file in `SHA256SUMS` and in `manifest.tsv` (columns
`drat_sha256`, `drat_zst_sha256`, `lrat_sha256`, `lrat_zst_sha256`).

## 6. What remains

* T3, B627, B825C: stored proofs need ~90 runner-h on GitHub (see `DISPATCH.md`); locally infeasible within budget.
* B739, B826: certified by drat-trim only (RAT lemmas).  A second, verified checker (cake_lpr on the LPR output of
  drat-trim) would close this; it was not run here.
* BLX and route C: too large to store (2.4 TB, 55 TB); hash-only regeneration, ~3,300 and ~5,600 runner-h.
* The 6-27 case with t4 = 40 and the 7-24 case with t4 = 38 have no clausal proof; they are handled separately.
