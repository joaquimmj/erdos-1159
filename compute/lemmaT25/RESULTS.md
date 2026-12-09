# compute/lemmaT25: results (2026-12-08/09, local, 4 cores)

## Status of TMAX at s = 25, 26 (lines l with |S \ l| = 22: 3-secants at s = 25, 4-secants at s = 26)

| bound | status | evidence |
|---|---|---|
| n <= 6 | proved | Lemma T corollary, README section 1 |
| n <= 4 (TMAX = 4) | proved from existing computations | T6 is s-free tomography; T5's 72 solutions all have empty lines in 9 directions (recount on `results/counting/lemmaT/n6_n5/h5_out.txt`), but |S cap l| <= 4 |
| n <= 2 (TMAX = 2) | **computed: 1,711/1,711 UNSAT with drat-trim s VERIFIED** (T3) | `results/counting/lemmaT25/t3_items.txt`, `check3.py` OK (all CNF hashes rebuilt); one CNF covers s = 24, 25, 26 |
| n <= 1 | not attempted | a test instance with 2 triple slopes gave no verdict in 900 s |

T4 (n <= 3) at s = 25 alone: 2,427/7,259 candidates UNSAT + VERIFIED before it was stopped (T3 implies it).

## Level 2 with the TMAX filter and root bound (exact verifier `verify_l2bbTg.py`)

| item | TMAX | level-1 vectors | certified | survivors | verdict |
|---|---|---|---|---|---|
| 6-25-35 | 3 | 743 | 395 | 348 | open at TMAX = 3 |
| 6-25-35 | 2 | 0 | - | 0 | **IMPOSSIBLE-VERIFIED** (root LP: x_(10,0,1,3) >= 60 > 2 t3 = 56) |
| 6-25-36 | 2 | 0 | - | 0 | **IMPOSSIBLE-VERIFIED** |
| 6-25-37 | 2 | 0 | - | 0 | **IMPOSSIBLE-VERIFIED** |
| 7-25-35 | 2 | 0 | - | 0 | **IMPOSSIBLE-VERIFIED** |
| 7-25-36 | 2 | 2,848 | 2,848 | 0 | **IMPOSSIBLE-VERIFIED** (cert b022406a471302bb) |
| 7-25-37 | 2 | > 385,000 | - | - | level 1 too large (OOM) |
| 7-25-40 | 2 | > 100,000 | - | - | level 1 too large (MAXX) |
| 7-25-41 | 2 | 29,156 | 8,012 | 21,144 | open |
| 7-25-42 | 2 | 6,234 | 4,236 | 1,998 | open |
| 7-25-43 | 2 | 630 | 629 | 1 | open (survivor's S-points have v1 >= 2: Blokhuis-Brouwer does not apply) |
| 7-26-36 | 2 | 1 | 1 | 0 | **IMPOSSIBLE-VERIFIED** |
| 7-26-37 | 2 | 308 | 251 | 57 | open |

Not run: 7-25-38, 7-25-39 (root LP min of x_triple 25, 20 vs box 38, 32: level 1 expected large), 7-26-38..45 (LP min 0).

**With T3 (now computed and DRAT-verified):** case **6-25 is closed** (t4 = 35, 36, 37); **7-25 t4 = 35, 36 and 7-26 t4 = 36
excluded**; 7-25 reduced to t4 = 37..43, 7-26 to t4 = 37..45. These exclusions rest on Lemma T (by hand), T3 (DRAT) and
the exact level-2 certificates; certificates: `results/counting/lemmaT25/certs/*.json.gz` (check: `gunzip -c f.json.gz > c.json; TMAX=2 python3 verify_l2bbTg.py c.json`),
the item lines with certificate hashes are in `results/counting/lemmaT25/l2_T2_*.txt`. Not yet independently reviewed. Independent context: `compute/l2box2526` (dev) found
that TMAX = 3 excludes no item at s = 25, 26, consistent with the 6-25-35 TMAX = 3 row above.
