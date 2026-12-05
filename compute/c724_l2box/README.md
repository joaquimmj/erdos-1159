# compute/c724_l2box: level 1/2 of 7-24 with the root bound T4BOX (2026-12-05) -- prepared, NOT dispatched

**Root bound (B4).** In case k-24 at q = 13 an outside point of type (10,1,0,3) (a triple point) has v2 = 1, so it lies on
exactly one 2-secant; by T4 (TMAX = 3, proved: Lemma T + DRAT computations, `results/counting/lemmaT/README.md`) a
2-secant carries at most 3 triple points. Counting the pairs (triple point, its 2-secant): x_(0,(10,1,0,3)) ≤ 3 t2.
compute/l2T24 uses T4 only inside the level-2 compositions, so its level-1 enumeration lists every vector with up to
N − s triple points; for 7-24-36/37/38 it exceeded MAXX = 400,000 vectors.

**Files** (copies of compute/l2T24 with exactly this addition; `diff` against the originals shows only it):
- `l2bbT4.py` (env T4BOX=1, asserts p = 13, s = 24, TMAX = 3): hi[(10,1,0,3)] = 3 t2 before presolve; writes "t4box": 3 t2.
- `verify_l2bbT4.py`: if the file has "t4box", asserts it equals TMAX·t2 (p = 13, s = 24, TMAX = 3), imposes the same bound
  on the root box before re-checking presolve and tree, and prints `root bound (B4): ...`. Otherwise unchanged.
- `item.py`, `items.py` (7-24-36..39), `run.sh`: as compute/l2T24 (Actions: compute.yml name = `c724_l2box`-style
  experiment, chunks = 4, tools = no; or run locally: `TMAX=3 T4BOX=1 P=13 python3 l2bbT4.py 7 24 T f.json 3000000`).

**Local results** (this machine, shared, nice 10; cert = sha256 prefix of the JSON; not committed, 1-30 MB each):

| item | t | level-1 x (old: l2T24) | gen | level 2 | verify_l2bbT4 |
|---|---|---|---|---|---|
| 7-24-39 | (114,24,6,39) | 120 (8,015) | 5 s | 109 certified, 11 survivors (the same 11 as run 47508316774) | OK, 13 s |
| 7-24-38 | (115,21,9,38) | 2,820 (> 400,000) | 231 s | 2,819 certified, 1 survivor | OK, 900 s, cert 2e0924568cdcf968 |
| 7-24-37 | (116,18,12,37) | 30,114 (> 400,000) | 602 s + 2,850 s level 2 | 30,114 certified, **0 survivors** | NOT YET VERIFIED (local run started 14:22, still running at 15:42) |
| 7-24-36 | (117,15,15,36) | 13,800 (> 400,000) | 1,424 s | 13,800 certified, **0 survivors** | **CASE IMPOSSIBLE**, local, 5,080 s (results/counting/c724_l2box/local_7-24-36.txt) |

7-24-39: the 120 vectors are exactly those of the old list with x_(10,1,0,3) = 72.
7-24-38: the survivor is S: (1,7,2,4)×1, (2,5,3,4)×2, (4,2,3,5)×2, (5,1,2,6)×3, (5,2,0,7)×9, (6,0,1,7)×7; outside:
(8,4,0,2)×16, (9,1,3,1)×1, (9,2,1,2)×62, (10,0,2,2)×17, (10,1,0,3)×63. It has S-points with v1 = 1, 2 < 3 = 2q+1−s, so the
Blokhuis–Brouwer bound (1986; Lemma P (P1); the `--tan 3` of c724_t40/c724_t39) excludes it: **7-24-38 is impossible
given BB86** (lemma-free certificate + one survivor that violates a published bound; no SAT needed).
7-24-36 and 7-24-37: the generator certifies **every** level-1 vector level-2 infeasible (0 survivors), i.e. both are
impossible without BB86 and without any lemma beyond T4 -- **once verify_l2bbT4.py says CASE IMPOSSIBLE** (see table).

**Recommendation.** Do not raise MAXX or chunk the old enumeration: with the root bound the level-1 lists are 0.1-8% of
what was reached before and every item finishes in < 1 h of generation. Re-run independently on Actions:
`compute.yml` name `c724_l2box`, chunks = 4, tools = no (one item per job; set VL ≥ 15000 for 7-24-37, whose
1.3 M-node tree is the slowest to verify; note: upload-artifact rejects a '/' in the artifact name, so the upload step
may fail -- results are printed in the log; or `git mv` the directory to compute/<name> first, run.sh finds its own
directory). Root SPLIT chunking (SPLIT env of l2bbT.py, multi-file verifier) exists already if a single job is too slow.
Reviewer check: the only new deduction is (B4) above; diff the two copies against compute/l2T24.
