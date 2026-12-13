# W48-b0-p11: B0 at p = 11 (C = 4), all 12 Lemma-P cubes, CaDiCaL + LRAT

Status: research memo, reviewed (review.md); certified partial data, p = 11 B0 not decided: cubes 0–6 UNSAT with verified LRAT, cube 7 41/55, cubes 8–11 not run; NO-GO as a route. Review edits R1–R6 applied.

Verdict: **p = 11 B0 NOT decided**: 7 of the 12 Lemma-P cubes are certified UNSAT (cubes 0–6; 385 subcubes, every one LRAT-verified), cube 7 is 41/55 done, cubes 8–11 were not run within the time budget; no satisfying assignment was found anywhere. Cube 0 is independently re-certified (second encoding, kissat + drat-trim). ROUTE TO PROOF: no.

Lens: run all 12 Lemma-P cubes of the tangent-free shape B0 at p = 11 (W45-b0-ble2-q9-q11 §1, §4) to a verdict
with CaDiCaL plus LRAT; re-check one cube with an independent encoding. Pattern before this wave: B0 exists at q = 5
and q = 9, not at p = 7, open at p = 11. Sources read: W45-b0-ble2-q9-q11 (memo, review, scripts), W45-vstar-arithmetic
and W45-q7-core-extraction (memos, certification scripts), W43-p5-seed-lift / W43-pencil-variance-ladder (TRIED_LOG
entries), W34-c1-tangentfree-shapeB and W34-c3 (memo §(ii), c_B(p)), W38-pencil-uniform-c4 (TRIED_LOG), and the
BARRIERS_INDEX rows for W34-c1, W43, W45.

Labels: **solid** = proved here, or machine-checked with a verified proof certificate plus a proved cover and a
proved symmetry reduction (the W45-vstar standard; relaxed after review R5, since only cube 0 has an independent
second certificate);
**data** = solver output without certificate; **heuristic** = plausible reading. Novelty means "not found in the
repo / literature read".

Compute: at most 2 processes at nice 19 on a shared machine; about 85 min wall; CPU: main run 116 min solve + 13.5 min LRAT check, re-check 7.5 + 7.7 min, enumerator/calibration about 4 min (about 150 CPU-min in total; the machine was shared, load 5–8 on 4 cores). The lens budget (90 min, 2 cores) was exhausted before the last 5 cubes. Scripts in `scripts/`, data in `data/`.
No proof file is stored in the repository; every proof was written to a scratch directory outside the repository,
checked, hashed (sha256 in `data/*.jsonl`) and deleted. `scripts/regen.sh BIN WORK` regenerates everything.

## 0. Setting (as in W34-c1 / W45)

- PG(2,p), C = 4. R = (0:1:0) ∉ S, ℓ∞ = {Z = 0}. The lines through R are the p columns x = c and ℓ∞.
- **B0**: every column holds exactly 2 points of S (all affine); I = S ∩ ℓ∞ (a set of slopes) has 1 ≤ k = |I| ≤ C;
  every non-vertical line y = mx + b has load |S ∩ L| ∈ [1, C]. So |S| = 2p + k, and S is a (1..4)-set (every line
  through R has load ≥ 1).
- Equivalently (pencil form): a (1..4)-set S and a point R ∉ S such that at least p of the p + 1 lines through R
  have load exactly 2 (take ℓ∞ to be the remaining line).
- G = {(x, y) ↦ (a x + c, b y + m x + d)}, |G| = 133100 at p = 11; G fixes R and ℓ∞ and preserves B0.

## 1. Lemma P and the 12 cubes (solid; W45, confirmed by the W45 review, re-derived here)

Lemma P (W45-b0, pigeonhole; not to be confused with the W45-vstar pairing lemma S ↔ S ∪ {O}). For q odd, q ≥ 5, every B0 set is G-equivalent to one with column 0 = column 1 = {0, 1} and
column c = {a, a + 1}, where c runs over representatives of the S₃-orbits {c, 1 − c, 1/c, …} on F_q ∖ {0, 1} and a
over representatives of a ~ −a. (Pigeonhole: δ(x) = (f(x) − g(x))² takes (q − 1)/2 values on q columns, so three
columns share δ; normalise them to 0, 1, c by x ↦ (x − c₀)/(c₁ − c₀), scale y so that column 0 = {0,1}, shear so that
column 1 = {0,1}; then column c = {a, a+1}; y ↦ 1 − y sends a to −a.)

At p = 11 the S₃-orbits are {2, 6, 10} and {3, 4, 5, 7, 8, 9} (no orbit of size 2 since 11 ≡ 2 mod 3), and
a ∈ {0, …, 5}: **12 cubes** (`data/p11_B0_cubes.txt`, copied from W45).

Computational check of the cube reduction where B0 sets exist (`scripts/lemma_p_check.py`, solid as a check):
- q = 5: the 3 Lemma-P cubes (c = 2, a ∈ {0,1,2}) contain 36 models which meet **all 10** G-orbits of B0 sets
  (W43: 10 orbits).
- q = 9 (this lead's own enumerator; the review's independent check finished only one column-1 branch, v = i:
  144 models, all reducible, 6 of the 10 cubes hit): the 10 Lemma-P cubes (c ∈ {2 (= −1, a fixed point of the S₃-action in characteristic 3), 3}, a over 5 classes; element codes as in W45 `gf.py`) contain 88 models which meet **all 7** G-orbits of B0 sets found exhaustively by W45 (G including Frobenius). Lemma P therefore loses no orbit in the two cases where B0 sets exist (`data/lemma_p_check_q5.txt`, `data/lemma_p_check_q9.txt`).

## 2. Main run: 12 cubes × 55 subcubes, CaDiCaL 3.1.0 --lrat, lrat-check (solid)

- Encoding: W45 `gencnf.py`, unchanged (pysat sequential counters; 4230 variables; the unsplit CNF of cube 0
  (W45's "cube 1 of 12", columns 0, 1, 2 = {0,1}) has sha256 prefix `5f45064532d696bc`, as in W45; this memo's
  cubes are 0-indexed, and its cube 1 = (c, a) = (2, 1) has prefix `7847c1624e83eb6a`).
- Split: in each cube the first column s not fixed by the cube (s = 3 for c = 2, s = 2 for c = 3) is fixed to each of
  its C(11, 2) = 55 point pairs. B0 requires exactly 2 points on column s, so the 55 subcubes cover the cube;
  `summarize.py` checks that every cube has exactly the 55 pairs on a column it does not fix.
- Each subcube: CaDiCaL 3.1.0 with `--lrat=true --binary=false`, then lrat-check (drat-trim repository); accepted only
  if lrat-check prints `c VERIFIED` and the proof contains an addition step of the empty clause. CNF and proof sha256
  are in `data/lrat_cubes.jsonl`.
- Per-cube table (`data/summary.txt`):

| cube | fixed columns | split col | subcubes done | UNSAT + LRAT verified | SAT | solve (s) | max (s) | LRAT (GB) |
|---|---|---|---|---|---|---|---|---|
| 0 | 0:0,1 1:0,1 2:0,1 | 3 | 55/55 | 55 | 0 | 531 | 23 | 2.53 |
| 1 | 0:0,1 1:0,1 2:1,2 | 3 | 55/55 | 55 | 0 | 381 | 21 | 2.41 |
| 2 | 0:0,1 1:0,1 2:2,3 | 3 | 55/55 | 55 | 0 | 785 | 37 | 3.31 |
| 3 | 0:0,1 1:0,1 2:3,4 | 3 | 55/55 | 55 | 0 | 1004 | 37 | 4.54 |
| 4 | 0:0,1 1:0,1 2:4,5 | 3 | 55/55 | 55 | 0 | 1704 | 106 | 4.68 |
| 5 | 0:0,1 1:0,1 2:5,6 | 3 | 55/55 | 55 | 0 | 1344 | 67 | 4.84 |
| 6 | 0:0,1 1:0,1 3:0,1 | 2 | 55/55 | 55 | 0 | 601 | 38 | 2.60 |
| 7 | 0:0,1 1:0,1 3:1,2 | 2 | 41/55 | 41 | 0 | 632 | 41 | 2.55 |
| 8 | 0:0,1 1:0,1 3:2,3 | 2 | 0/55 (not run) | – | – | – | – | – |
| 9 | 0:0,1 1:0,1 3:3,4 | 2 | 0/55 (not run) | – | – | – | – | – |
| 10 | 0:0,1 1:0,1 3:4,5 | 2 | 0/55 (not run) | – | – | – | – | – |
| 11 | 0:0,1 1:0,1 3:5,6 | 2 | 0/55 (not run) | – | – | – | – | – |

Per-cube aggregate hashes (sha256 of the sorted concatenation of the proof hashes) are in `data/summary.txt`.

**Result: cubes 0–6 (all six cubes with c = 2, and cube 6 = (c, a) = (3, 0)) are UNSAT, each subcube with a verified LRAT proof (385 proofs, 27.5 GB of text LRAT in total, all deleted after checking). Cube 7 = (3, 1): 41 of 55 subcubes UNSAT + verified, 14 not run. Cubes 8–11 = (3, a), a = 2..5: not run. Solve times grow with a for c = 2 (mean 7–31 s per subcube, maximum 106 s); no subcube came close to the 600 s limit and none was SAT. Remaining cost (extrapolated from cubes 6–7, heuristic): about 234 subcubes × 15–30 s ≈ 1–2 CPU-hours. `run_lrat_cubes.py` resumes from `data/lrat_cubes.jsonl`.**

## 3. Independent re-check of cube 0 (solid)

- Second encoding `scripts/gencnf_binom.py`: written from scratch, no pysat and no auxiliary variables (at-most-4 by
  one clause per 5-subset of each line, exactly-2 per column by binomial clauses), different variable numbering
  (point (x, y) ↦ 1 + 11y + x), line sets computed by integer arithmetic mod p rather than from field tables.
- Calibration: q = 5 model counts 142, 158, 158, 142 in the four W45 branches (total 600, as W43/W45), q = 7 UNSAT.
- Different split column (column 10 instead of 3), different solver and checker: kissat 4.0.4 with DRAT, drat-trim
  (`s VERIFIED`). `data/binom_recheck_cube0.jsonl`.
- Result: **all 55 subcubes UNSAT, all 55 DRAT proofs `s VERIFIED`** (solve 7.5 min, check 7.7 min, maximum 22 s). Cube 0 = (c, a) = (2, 0) is thus refuted twice, by encodings, splits, solvers and checkers that share no code (they share only Lemma P and the cube itself).

## 4. Consequences

- **Solid (partial):** no B0 set at p = 11, C = 4 lies (up to G) in cubes 0–6, i.e. none has three equal-δ columns
  normalising to (0, 1, 2) (any a), nor to (0, 1, 3) with a = 0. Lemma P reduces the full question to cubes 7–11.
- **Not decided:** B0 at p = 11. A SAT subcube in cubes 7–11 would give a prime B0 set without elation symmetry
  (Fact E of W45); an all-UNSAT finish would be the first B0 nonexistence beyond p = 7.
- Context for the pattern (solid facts, not new): B0 (C = 4) exists at q = 5 and q = 9, not at p = 7 (certified,
  W34-c1/W43/W45). At p = 13 B0 (C = 4) is empty for a trivial reason, already recorded in W45-vstar (§0 item 6,
  §3.3): a B0 set is a (1..4)-set (every line through R has load ≥ 1), and PG(2,13) has no (1..4)-set
  (c(PG(2,13)) = 5, paper/pg13). So p = 11 is the only open case up to 13, and p = 17 is the next non-trivial
  prime.
- If cubes 7–11 also come out UNSAT, then (a) every (1..4)-set of PG(2,11) has, through every point R ∉ S, at most 10
  lines of load exactly 2; (b) c_B(11) = 5 in the sense of W34-c3 (C = 5 witness there); (c) U2 (= B0 with k = 2,
  W43) and, by the W45-vstar pairing lemma (S ↔ S ∪ {O}; distinct from Lemma P (W45-b0, pigeonhole) of §1), U3 are
  empty at q = 11. None of these is claimed now.
- The shape stays special (|S| = 2p + k, the lower edge of the size window, all lines through R of load 2); even a
  complete UNSAT says nothing about general (1..4)-sets at the window centre.

## 5. A second-moment pruning rule for the enumerator (data; the identity is W34-c1 bookkeeping)

`scripts/enum_mom.c` is an independent re-implementation of the W45 column enumerator with one added rule.
- Identity: Σ_{non-vertical L} a_L(a_L − 1) = |A|(|A| − 1) − 2q = 4q(q − 1), where a_L = |A ∩ L| and A is the affine
  part (each ordered pair of A-points lies on one line; 2q pairs lie in columns).
- For one slope m the q values a_{m,b} sum to 2q and lie in [1, C] (m ∉ I) or [0, C − 1] (m ∈ I). Their maximal
  Σ a(a − 1) is 4q − 2 for q ≢ 0 (mod 3) and 4q for q ≡ 0 (mod 3) (C = 4, both cases), against an average need of
  4q − 4 per slope. So the total "deficit" Σ_m (max_m − Σ_b a(a − 1)) equals **2q for q ≢ 0 (mod 3) and 4q for
  q ≡ 0 (mod 3)**: every parallel class must be almost extremal (loads close to {1, 4} or {0, 3}); powers of 3 have
  twice the slack of primes p ≥ 5. This is the W34-c1 identity Σ(4 − x)(x − 1) = 4q in per-slope form; it gives no
  obstruction by itself (q = 5 is SAT with the same 2q budget).
- Pruning: at a node, cnt(m, b) is a lower bound for a_{m,b} at every leaf below; an exact DP gives the per-slope
  maximum under these box bounds, and the node is cut if the best in/out assignment (1 ≤ |I| ≤ C, forced slopes in I)
  cannot reach 4q(q − 1).
- Calibration: q = 5: 142 + 158 + 158 + 142 = 600 models; q = 7 (column 1 = {0,1}): none; q = 9 branch v = 1: 150
  affine sets, 168 models (as W45). Effect: q = 7 nodes 122677 → 119324 (same program, rule on/off); q = 9 branch
  v = 1: 88.5·10⁶ nodes vs 116.7·10⁶ for W45's enum2 (different program; the reduction is not attributable to the
  cut alone, review R4), 84 s. The rule bites only near the leaves; it is not strong enough for p = 11 and was not
  used for the verdict.

## 6. Verdict

- **Solid:** cubes 0–6 of 12 certified UNSAT (385/385 subcubes, CaDiCaL 3.1.0 LRAT, lrat-check VERIFIED, proved
  cover, proved symmetry reduction); cube 0 independently re-certified (binomial encoding, column-10 split, kissat
  4.0.4 DRAT, drat-trim VERIFIED); Lemma P (W45-b0) re-checked computationally at q = 5 (10/10 orbits; the review
  confirmed independently) and q = 9 (7/7 orbits, own enumerator; the review's independent check covered one
  branch). Proof files are not retained; the CNF hashes are reproducible, and a re-run costs about 2.2 CPU-h.
- **Cross-check (data):** the review solved 20 subcubes split on column 10 with its own projective encoding and
  cadical195 (no certificate), at least 2 from each of cubes 0–7: all UNSAT.
- **Data:** cube 7 41/55 subcubes UNSAT (verified); no SAT assignment in 426 + 55 solver runs.
- **Not decided:** B0 at p = 11 (cubes 7 partially, 8–11 entirely open; about 1–2 CPU-hours remaining by
  extrapolation).
- **Data/side:** second-moment pruning in the enumerator (per-slope deficit budget 2q, or 4q when 3 | q; this is
  the W34-c1 identity in per-slope form, not new) is correct (calibrated) but weak (q = 7: 122677 → 119324 nodes,
  same program; the q = 9 comparison is against a different program).

**ROUTE TO PROOF: no.** p = 11 B0 is 7/12 certified UNSAT and otherwise undecided; even a complete UNSAT would be one
more finite datum on a lower-edge special shape (|S| = 2p + k), using no property of primality and nothing at the
centre of the size window.

## 7. TRIED_LOG entry draft

### W48-b0-p11 — B0 (tangent-free, all columns of load 2) at p = 11, C = 4: Lemma-P cubes by CaDiCaL + LRAT
- **Wave / dir:** wave 48, `2026-12-13_wave48_b0_p11/` (memo.md; scripts/run_lrat_cubes.py, gencnf.py (W45),
  gencnf_binom.py, run_binom_recheck.py, count_binom.py, enum_mom.c, run_mom.py, lemma_p_check.py, classify_w45.py,
  summarize.py, regen.sh; data/lrat_cubes.jsonl, binom_recheck_cube0.jsonl, summary.txt, lemma_p_check_q5/q9.txt)
- **Direction:** NO-branch calibration; executes the W45-b0-ble2-q9-q11 untried variant "p = 11 B0, 12 cubes with a
  further split and certificates per cube".
- **Method & exact parameters:**
  - W45 Lemma P: 12 cubes (columns 0, 1 = {0,1}, column c ∈ {2, 3} = {a, a+1}, a = 0..5); each cube split on its
    first free column into the 55 point pairs (cover by "exactly 2 per column").
  - W45 sequential-counter CNF; CaDiCaL 3.1.0 `--lrat`, lrat-check per subcube (VERIFIED + empty-clause step
    required); proofs in scratch, sha256 recorded, deleted.
  - Independent re-check of cube 0: own binomial encoding (no auxiliaries, different numbering), split column 10,
    kissat 4.0.4 + drat-trim.
  - Lemma-P coverage check at q = 5, 9 by enumeration + G-orbit canonical forms; enumerator with a per-slope
    second-moment (deficit) cut.
  - About 150 CPU-min on a shared machine (2 processes, nice 19, 85 min wall).
- **Outcome:**
  - SOLID: cubes 0–6 of 12 UNSAT (385/385 subcubes LRAT-verified, 27.5 GB proofs, not stored, hashes only);
    cube 0 independently re-certified (55/55 DRAT VERIFIED). Lemma P (W45-b0) loses no orbit at q = 5 (10/10) and
    q = 9 (7/7, own enumerator). Review cross-check: 20 subcubes of cubes 0–7, independent encoding, all UNSAT.
  - DATA: cube 7 41/55 UNSAT; cubes 8–11 not run; no SAT anywhere.
  - NOT DECIDED: B0 at p = 11. Subcube times 7–31 s mean, max 106 s; remaining ≈ 234 subcubes, 1–2 CPU-h
    (extrapolation).
  - Side (data): the B0 per-slope deficit budget is 2q for 3 ∤ q and 4q for 3 | q (per-slope form of the W34-c1
    identity); as an enumerator cut it is weak (q = 7: 122677 → 119324 nodes; the q = 9 figure 88.5·10⁶ vs
    116.7·10⁶ compares different programs).
- **Context (not new):** B0 (C = 4) is empty at p = 13 because PG(2,13) has no (1..4)-set (already in W45-vstar
  §0 item 6 / §3.3).
- **Why it stopped:** time budget; the c = 2 cubes get harder with a, and the five c = 3 cubes with a ≥ 1 remain.
  A full UNSAT would still be a lower-edge special shape with no primality input.
- **Untried variants:**
  - Finish cubes 7–11 (resume `run_lrat_cubes.py`, ≈ 1–2 CPU-h); then c_B(11) = 5, U2 empty at q = 11 and U3
    empty via the W45-vstar pairing lemma.
  - Stronger symmetry breaking (choose the most frequent δ class and a lexicographic leader triple) to cut the
    redundancy of the 12 cubes.
  - B0 at p = 17 (needs a much finer split) and Ble2 at p = 11.
