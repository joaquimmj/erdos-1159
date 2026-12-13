# W51-b0-p11-finish: B0 at p = 11 (C = 4) is empty; consequences; first rungs of the V\*(11) ladder

Status: research memo, reviewed (review.md); GO as certified data (B0 with C = 4 empty at p = 11, 660/660 subcubes LRAT-verified), NO-GO as a route; review edits R1–R4 applied (rung-5/3 cost, pilot count, timing trend, corollary 3.3 not independent).

Verdict: **B0 (C = 4) does not exist at p = 11 (solid).** All 12 Lemma-P cubes (W45-b0, pigeonhole) are UNSAT,
each through its 55 subcubes, and each of the 660 subcubes has an LRAT proof (CaDiCaL 3.1.0) verified by lrat-check
with an empty-clause addition step. 426 subcubes come from W48-b0-p11 and 234 from this wave. **Every one of the 12
cubes also has at least one subcube re-certified by an independent encoding, solver and checker** (binomial encoding,
kissat 4.0.4, drat-trim): cube 0 in full in W48, and cubes 1–11 one subcube each here. Consequences: c_B(11) = 5;
U2 = U3 = ∅ at q = 11; through every point R ∉ S of a (1..4)-set of PG(2,11) at most 10 lines have load 2;
V\*(11) ≥ 5/3. The next rung, V = 5/3, was not closed within this wave's budget with the W48-v8-close cube family
(pilot: 6 recorded cubes, all UNKNOWN, at 300 s for the coarse cubes and at 120 s for the fine ones; a 7th, c0, was
interrupted at 118 CPU-s and has no record). Heuristic cost, from 1–2 samples per class: ≥ ≈ 64 CPU-h with the coarse
family, ≥ ≈ 1285 CPU-h with the fine split (§4.1). ROUTE TO PROOF: no.

Lens: finish B0 at p = 11 (resume `run_lrat_cubes.py` on the 14 open subcubes of cube 7 and the 4 × 55 subcubes of
cubes 8–11, (c, a) = (3, 2..5)); cross-check one subcube per cube with the independent binomial encoding; if all are
UNSAT, draw the consequences and start the V\*(11) ladder. Sources read: W48-b0-p11 (memo, review, scripts), W45-b0-
ble2-q9-q11 (Lemma P, the cubes), W45-vstar-arithmetic (pairing lemma, profile table `out/pairing_q11.txt`, the q = 11
probe), W48-v8-close (memo, `cnc3.py` cube family), W34-c3 (c_B and its C = 5 witness), BARRIERS_INDEX rows for W34-c1,
W43, W45, W48, and the TRIED_LOG entries W45-b0-ble2-q9-q11, W48-b0-p11, W48-v8-close.

Labels: **solid** = proved here or in a cited memo, or machine-checked with a verified proof certificate for every
piece plus a proved cover and a proved symmetry reduction (the W45-vstar / W48 standard). **data** = solver output
with no certificate, or an incomplete search. **heuristic** = plausible reading. Novelty is stated only as "not found
in the repo / literature read".

Compute and provenance. The main run (234 subcubes, 3 processes at nice 19) and the binomial re-checks of cubes 7–9
were done at the start of this wave, which was cut short by a machine restart. Their records are in
`data/lrat_cubes_w51*.jsonl` and `data/binom_recheck_w51.jsonl`. After the restart I re-validated those records and
did not take them on trust (§2.3):
- all 663 recorded subcube CNFs (W48 + W51) were rebuilt, and every sha256 matches;
- two W51 subcubes were re-solved from scratch, and both gave byte-identical LRAT proofs (the same sha256).

CPU: main run 171.6 min solve + 18.9 min LRAT check; binomial re-checks (11 subcubes) 7.5 + 6.9 min; reproduction
0.5 min; ladder pilots about 24 min; V-upper-bound searches about 24 min (no output, §4.3). Total about 255 CPU-min
over the whole wave, with at most 3 processes at nice 19 on a shared machine. Proof files went to a scratch directory
outside the repository, were checked, hashed (sha256 in `data/*.jsonl`) and deleted. W51 LRAT volume is 17.2 GB
(at most 205 MB per subcube); W48 + W51 together come to 44.7 GB.

## 0. Setting (as in W34-c1, W45, W48)

- PG(2,p), C = 4. R = (0:1:0) ∉ S, ℓ∞ = {Z = 0}; the lines through R are the p columns x = c and ℓ∞.
- **B0**: every column holds exactly 2 points of S, I = S ∩ ℓ∞ has 1 ≤ k ≤ 4, and every line has load in [1, 4].
- Pencil form (W48 review, item 7: PGL(3,p) is flag-transitive): B0 exists ⇔ there are a (1..4)-set S and a point
  R ∉ S with at least p of the p + 1 lines through R of load exactly 2.
- Lemma P (W45-b0, pigeonhole; re-derived and confirmed in the W48 review): every B0 set is equivalent to one with
  column 0 = column 1 = {0, 1} and column c = {a, a+1}, where c ∈ {2, 3} (representatives of the S₃-orbits
  {2,6,10} and {3,4,5,7,8,9}) and a ∈ {0,…,5}. That gives 12 cubes (`data/p11_B0_cubes.txt`, identical to W45/W48).
- Pairing lemma (W45-vstar Lemma P; a different lemma from the one above): S ↦ S ∪ {O} is a bijection between
  (1..4)-sets with O ∉ S and pencil profile (σ = 0, (a1,a2,a3,0)), and (1..4)-sets with O ∈ S and profile
  (σ = 1, (0,a1,a2,a3)). V is preserved.

## 1. Main result: all 12 cubes UNSAT (solid)

Method (unchanged from W48): W45 `gencnf.py` (pysat sequential counters, 4230 variables), each cube split on its first
free column (s = 3 for c = 2, s = 2 for c = 3) into the C(11,2) = 55 point pairs (B0 has exactly 2 points per column,
so the 55 subcubes cover the cube). Each subcube is run with CaDiCaL 3.1.0 `--lrat=true --binary=false`, then
lrat-check. It is accepted only if lrat-check prints `c VERIFIED`, its output contains no `NOT`, and the proof
contains an addition step of the empty clause. `scripts/run_lrat_cubes.py` is W48's runner plus two optional
arguments (prior records, cube list). `scripts/summarize_all.py` merges the W48 and W51 records and asserts the cover.

| cube | (c, a) | split col | source | UNSAT + LRAT verified | solve (s) | max (s) | proofs (GB) | aggregate sha256 |
|---|---|---|---|---|---|---|---|---|
| 0 | (2,0) | 3 | W48 | 55/55 | 531 | 22.5 | 2.53 | 125da1dd46904ed5 |
| 1 | (2,1) | 3 | W48 | 55/55 | 381 | 20.8 | 2.41 | d19733904f34d354 |
| 2 | (2,2) | 3 | W48 | 55/55 | 785 | 37.0 | 3.31 | e1b764f4f3edc6b2 |
| 3 | (2,3) | 3 | W48 | 55/55 | 1004 | 37.3 | 4.54 | 79c3255404a671e1 |
| 4 | (2,4) | 3 | W48 | 55/55 | 1704 | 105.6 | 4.68 | 90041e30e9ebb384 |
| 5 | (2,5) | 3 | W48 | 55/55 | 1344 | 67.0 | 4.84 | 235d5671d8f8f69a |
| 6 | (3,0) | 2 | W48 | 55/55 | 601 | 37.8 | 2.60 | cfb8f0d27f74868c |
| 7 | (3,1) | 2 | W48 41 + **W51 14** | 55/55 | 1100 | 41.5 | 3.37 | 3ea3ed3f5931ccc5 |
| 8 | (3,2) | 2 | **W51** | 55/55 | 2120 | 125.0 | 3.32 | 7d4d7cdf7152957e |
| 9 | (3,3) | 2 | **W51** | 55/55 | 1758 | 101.2 | 3.42 | 0811cbe280dfb252 |
| 10 | (3,4) | 2 | **W51** (52 + 3 retried) | 55/55 | 2657 | 204.9 | 4.97 | d5959117f00b2e2f |
| 11 | (3,5) | 2 | **W51** | 55/55 | 3296 | 176.8 | 4.68 | 42f0110de6577a4d |

(`data/summary_all.txt`; the aggregate hash is the sha256 of the sorted concatenation of the per-subcube proof hashes.)
Three runs of cube 10, pairs (0,4), (0,5) and (0,6), were killed by SIGTERM (rc −15) when the machine was stopped.
They are recorded but not counted, and were re-run to UNSAT + VERIFIED (`data/lrat_cubes_w51_retry.jsonl`). No run
returned SAT. Cube-level mean subcube times for c = 3 are 20, 39, 32, 48, 60 s for a = 1..5 (cube 7 = 1100 s / 55;
the earlier figure 33 s was the mean of the 14 W51 subcubes of cube 7 only). These are wall times on a loaded shared
machine (3–4 concurrent processes; the reviewer's re-solves took 8.7 s and 10.7 s for records listed at 29.1 s and
28.4 s). The sequence is not monotone and is not evidence of scaling (review R3).

**Theorem 1 (solid, computer-assisted).** PG(2,11) contains no B0 set with C = 4. Equivalently, if S is a (1..4)-set
of PG(2,11) and R ∉ S, then at most 10 of the 12 lines through R have load exactly 2.

The proof is the Lemma-P reduction (W45, confirmed in the W48 review), the 55-pair cover of each cube (asserted by
`summarize_all.py`), and the 660 verified LRAT certificates.

## 2. Independent cross-checks

### 2.1 Second encoding, one subcube in every cube (solid as an independent certificate of that subcube)

`scripts/gencnf_binom.py` (W48, byte-identical) is written from scratch: binomial at-most-4 clauses, no auxiliary
variables, its own variable numbering, and lines by integer arithmetic mod 11. It is run with kissat 4.0.4 and
checked with drat-trim (`s VERIFIED`, exact-line match). `data/binom_recheck_w51.jsonl`:

| cube | split col | pair | kissat (s) | drat-trim (s) | verdict |
|---|---|---|---|---|---|
| 1 | 10 | {2,7} | 7.9 | 9.7 | UNSAT, VERIFIED |
| 2 | 10 | {3,6} | 29.8 | 31.6 | UNSAT, VERIFIED |
| 3 | 10 | {4,9} | 35.5 | 32.6 | UNSAT, VERIFIED |
| 4 | 10 | {0,10} | 22.3 | 19.4 | UNSAT, VERIFIED |
| 5 | 10 | {1,8} | 14.9 | 15.2 | UNSAT, VERIFIED |
| 6 | 10 | {5,9} | 15.4 | 9.8 | UNSAT, VERIFIED |
| 7 | 2 | {7,9} | 52.8 | 37.1 | UNSAT, VERIFIED |
| 8 | 2 | {3,8} | 100.3 | 103.7 | UNSAT, VERIFIED |
| 9 | 2 | {4,5} | 95.3 | 84.9 | UNSAT, VERIFIED |
| 10 | 2 | {5,9} | 49.4 | 40.8 | UNSAT, VERIFIED |
| 11 | 2 | {2,6} | 26.6 | 32.0 | UNSAT, VERIFIED |

Together with W48's full re-check of cube 0 (55/55, column-10 split), every cube now has at least one subcube refuted
twice, by two pipelines that share no code; they share only Lemma P and the cube definition. For cubes 1–6 the
binomial split column is 10, which differs from the main run's split column (3 or 2). For cubes 7–11 it is column 2,
the same as the main run. This is a spot check of the encodings, not a second full proof.

### 2.2 Earlier independent data (W48 review, data)

20 subcubes of cubes 0–7, split on column 10, with the reviewer's projective encoding and cadical195 (no
certificate): all UNSAT.

### 2.3 Integrity of the records (solid as a check)

- `scripts/check_cnf_hashes.py`: rebuilt all 663 recorded subcube CNFs (W48 426 + W51 234 + 3 retries) with
  `cnf_text` and compared their sha256: **663/663 match** (`data/cnf_hash_check.txt`). Every recorded verdict is
  therefore tied to the subcube it claims to refute.
- `scripts/repro_lrat.py`: re-ran cube 11 {0,1} and cube 8 {2,3} from scratch. Both are UNSAT + VERIFIED with
  **byte-identical LRAT proofs** (sha256 0eb26bde… and 7e2aa8fb…, equal to the records). CaDiCaL is
  deterministic, so this reproduces the record exactly (`data/repro_lrat_w51.jsonl`).
- Review (review.md, items 1–3): the reviewer re-solved two further W51 subcubes picked at random, cube 9 {1,6} and
  cube 10 {3,7}, with byte-identical LRAT sha256, so 4/234 W51 records are reproduced byte for byte. A third encoding
  written by the reviewer gives UNSAT (uncertified) on cube 10 {3,7}, and a p = 5 enumeration (9471 B0 assignments,
  0 outside the Lemma-P cubes) tests the cover.

## 3. Consequences (solid, given Theorem 1)

1. **c_B(11) = 5** (W34-c3 notion: least C for which the B0 shape exists). C ≤ 4 is excluded by Theorem 1 (a C ≤ 3
   set would be a C = 4 set). The C = 5 witness of W34-c3 is re-verified by plain integer arithmetic in
   `scripts/verify_cb5.py`: 133 lines, loads in [1, 5], |S| = 27, all columns of load 2 (`data/verify_cb5.txt`).
2. **U2 = ∅ and U3 = ∅ at q = 11.** U2 (σ = 0, all 12 pencil loads 2) is B0 with k = 2. U3 (σ = 1, all loads 3) is
   its pairing partner (W45-vstar pairing lemma).
3. **Pencil statement for points of S (solid).** Let S be a (1..4)-set of PG(2,11) and R ∈ S such that no tangent
   (load-1 line) passes through R. Then at most 10 lines through R have load 3. *Proof.* S′ = S ∖ {R} is a
   (1..4)-set: loads through R drop by 1 but stay ≥ 1, and other lines are unchanged. If 11 lines through R had load
   3 in S, they would have load 2 in S′ with R ∉ S′, contradicting Theorem 1. ∎ (Without the no-tangent hypothesis,
   the profile with 11 lines of load 3 plus one tangent is not excluded.) This is not an independent result: it is the
   W45-vstar pairing lemma read at a centre R ∈ S, equivalent to the partner exclusions (σ1; 0,0,12,0), (0,0,11,1)
   and (0,1,11,0) listed in item 4 (review R4).
4. **V\*(11) ≥ 5/3.** The window profiles with V < 5/3 (`data/rungs_q11.txt`, from `scripts/rungs_q11.py`, exact
   rational arithmetic; the same list as W45 `out/pairing_q11.txt`) are V = 0: (σ0; 0,12,0,0) = U2 and its partner
   (σ1; 0,0,12,0) = U3. At V = 11/12 they are (σ0; 0,11,1,0) and (σ0; 1,11,0,0), both B0 (11 load-2 lines through
   O ∉ S), and their partners (σ1; 0,0,11,1) and (σ1; 0,1,11,0). All are empty by Theorem 1 and the pairing lemma.
   The upper bound is weak: Klein's 21-set (`results/q11_cap4.txt`) has min_O V = 57/4 (σ = 0, a = (8,0,3,1), at
   84 points; `scripts/vstar_of_set.py`, `data/vstar_klein21.txt`). So 5/3 ≤ V\*(11) ≤ 57/4.

Updated V\* table (solid): V\*(3) = V\*(4) = V\*(5) = V\*(9) = 0, V\*(7) = 2, V\*(8) = 4, 5/3 ≤ V\*(11) ≤ 57/4,
V\*(13) = +∞ (no (1..4)-set). The pattern "V\* > 0 at every q ∉ {3, 4, 5, 9} tested" now includes q = 11. It still
does not separate primes from prime powers (V\*(8) = 4 > 0).

## 4. The V\*(11) ladder beyond 5/3 (data; not decided)

### 4.1 Rung V = 5/3

Two pairing classes: (σ0; 0,10,2,0) ↔ (σ1; 0,0,10,2), s = 26/27, and (σ0; 2,10,0,0) ↔ (σ1; 0,2,10,0), s = 22/23.
Both lie in the window, and W45 lists both as LP-feasible. W48-v8-close's `cnc3.py` (copied to `scripts/ladder/`;
the only change is the W48 empty-clause acceptance rule) gives:

| profile | verts | cubes | sampled cube(s) | result |
|---|---|---|---|---|
| (2,10,0,0) | 0,1 | 360 | c0 (earlier run), c7 | c7 UNKNOWN at 300 s; c0 unfinished after 118 CPU-s when the machine stopped |
| (0,10,2,0) | 0,1 | 405 | c200 | UNKNOWN at 300 s |
| (2,10,0,0) | 0,1,2 | 16280 | c5000, c12000 | both UNKNOWN at 120 s |
| (0,10,2,0) | 0,1,2 | 22275 | c7000, c15000 | both UNKNOWN at 120 s |

(`data/ladder_pilot_q11.jsonl` holds **6** records, all UNKNOWN: c7 and c200 at 300 s, and the 4 fine cubes at 120 s.
The c0 run was interrupted at 118 CPU-s and is not in the file; the (2,10,0,0) verts-0,1 block has no summary line.)
Heuristic cost of closing the rung with this cube family, from 1–2 samples per class and assuming the unsampled cubes
are no easier than the sampled ones: **≥ ≈ 64 CPU-h** with the coarse verts-0,1 family (765 cubes × 300 s), and
≥ ≈ 1285 CPU-h if the fine verts-0,1,2 split is used (38555 cubes × 120 s). The rung was not closed within this
wave's budget; it is not shown to be out of reach (review R1). The B0 cubes were feasible because Lemma P fixes **three** columns with equal δ
(plus one split column), whereas `cnc3.py` fixes only the two normalised verticals, with no δ normalisation.

### 4.2 A sharper normalisation for (2,10,0,0) (proved; not run)

Take ℓ∞ to be one of the two load-1 lines through O; the other is a column x = c₀ with one affine point. The 10
remaining columns carry 2 points each, and δ = (f − g)² takes (p − 1)/2 = 5 nonzero values. So **either three
of the 10 columns share δ** (then the W45 Lemma-P normalisation applies verbatim, with the extra 1-point column), **or
δ is exactly 2-to-1 on the 10 columns** (5 pairs). Only two columns can then be normalised to {0,1}, and the
remaining symmetry is x ↦ 1 − x and y ↦ 1 − y. The first branch is a B0-like family of 12 cubes × (position and
point of the 1-point column, up to the residual symmetry). The second branch is rigid: the five δ-classes form a
perfect matching of the columns. I did not encode or run either branch. Cost is unknown; going by the B0 cubes (one
extra fixed column, 55 subcubes of 10–200 s each), it is probably tens of CPU-hours (heuristic).

### 4.3 Upper-bound search (data, negative)

`scripts/vstar_upper.py` (pysat cadical195, sequential counters, random partial assumptions) was meant to find
(1..4)-sets of PG(2,11) of size s and record min_O V. It found nothing in 15 min for s = 20 (correctly, since the
minimum size is 21, `results/q11_cap4_min_status.md`) and nothing in 9 min starting at s = 24. Plain SAT is a poor
generator at q = 11. The only upper bound used is Klein's set (§3.4).

## 5. What this does and does not say

- B0 is the lower-edge special shape: |S| = 2p + k with all but one pencil line of load 2. Its status for C = 4 is now
  exists at q = 5 and 9; empty at p = 7 (W34-c1, W43, W45), p = 11 (here) and p = 13 (trivially, no (1..4)-set). This is
  consistent with "char 3 or tiny q" but proves nothing about general primes. The proof is a finite search, with no
  use of primality beyond the field tables, and nothing at the centre of the size window (|S| ≈ 2p..Cp).
- Theorem 1 is a local pencil statement (at most p − 1 load-2 lines through any external point when C = 4, p = 11).
  Pushing it to p = 17 or beyond with this method would need a much finer split (heuristic; the wall times in §1 were
  taken on a loaded machine and are not a scaling measurement).

## 6. Verdict

- **Solid:** B0 (C = 4) empty at p = 11. That is 12/12 Lemma-P cubes and 660/660 subcubes LRAT-verified (W48 426,
  W51 234); every cube has at least one subcube independently re-certified (binomial encoding, kissat, drat-trim);
  663/663 CNF hashes reproduced; 2 subcubes re-solved with byte-identical proofs. Consequences: c_B(11) = 5;
  U2 = U3 = ∅ at q = 11; ≤ 10 load-2 lines through every R ∉ S; ≤ 10 load-3 lines through every tangent-free
  R ∈ S; 5/3 ≤ V\*(11) ≤ 57/4.
- **Data:** rung V = 5/3 open; 6 recorded pilot cubes are UNKNOWN (300 s coarse, 120 s fine; a 7th was interrupted
  without a record); heuristic cost with the current family ≥ ≈ 64 CPU-h (coarse) to ≥ ≈ 1285 CPU-h (fine split),
  from 1–2 samples per class; not closed within this wave's budget.
- **Not independent:** the bound on load-3 lines through a tangent-free R ∈ S is the W45 pairing lemma applied to
  Theorem 1, not a new corollary.
- **Not new:** the method (Lemma P + cube-and-conquer + LRAT) and all the lemmas used come from W45/W48. The
  finished verdict and the consequences in §3 are not found in the repo / literature read.

**ROUTE TO PROOF: no.** This settles one more finite case of a lower-edge special shape at a single prime. It uses no
primality and says nothing about (1..4)-sets at the centre of the window. The V\* ladder at q = 11 stalls at the first
non-B0 rung within this wave's budget.

## 7. Files

- `scripts/run_lrat_cubes.py`, `gencnf.py`, `gf.py` (W45/W48 encoding), `run_binom_recheck.py`, `gencnf_binom.py`,
  `summarize.py` (W48), `summarize_all.py`, `check_cnf_hashes.py`, `repro_lrat.py`, `verify_cb5.py`, `rungs_q11.py`,
  `vstar_of_set.py`, `vstar_upper.py`; `scripts/ladder/` (W48-v8-close `cnc3.py`, `enc2.py`, `plane.py`, `check.py`,
  `profiles.py`, `agg.py`, `test_cover.py`).
- `data/lrat_cubes_w51.jsonl`, `lrat_cubes_w51_retry.jsonl`, `binom_recheck_w51.jsonl`, `repro_lrat_w51.jsonl`,
  `summary_all.txt`, `cnf_hash_check.txt`, `verify_cb5.txt`, `rungs_q11.txt`, `vstar_klein21.txt`,
  `ladder_pilot_q11.jsonl`, `p11_B0_cubes.txt`.
- Regeneration (from this directory; BIN holds cadical 3.1.0, lrat-check, kissat 4.0.4 and drat-trim; WORK is a
  scratch directory outside the repository):
  `python3 scripts/run_lrat_cubes.py BIN WORK/lw data/lrat_cubes_w51.jsonl 3 900 ../2026-12-13_wave48_b0_p11/data/lrat_cubes.jsonl 7,8,9,10,11`
  (about 3.2 CPU-h); `python3 scripts/run_binom_recheck.py BIN WORK/bw data/binom_recheck_w51.jsonl CUBE COL 1 Y1,Y2`
  for the 11 rows of §2.1; `python3 scripts/summarize_all.py`; `python3 scripts/check_cnf_hashes.py`.

## 8. TRIED_LOG entry draft

### W51-b0-p11-finish — B0 at p = 11 (C = 4) finished: all 12 Lemma-P cubes LRAT-UNSAT; consequences; V\*(11) ladder start
- **Wave / dir:** wave 51, `2026-12-13_wave51_b0_p11_finish/` (memo.md; scripts/run_lrat_cubes.py, summarize_all.py,
  check_cnf_hashes.py, repro_lrat.py, run_binom_recheck.py, gencnf_binom.py, verify_cb5.py, rungs_q11.py,
  vstar_of_set.py, vstar_upper.py, ladder/cnc3.py; data/lrat_cubes_w51*.jsonl, binom_recheck_w51.jsonl,
  repro_lrat_w51.jsonl, summary_all.txt, cnf_hash_check.txt, ladder_pilot_q11.jsonl, vstar_klein21.txt)
- **Direction:** NO-branch calibration; finishes the W48-b0-p11 untried variant "finish cubes 7–11" and starts the
  W48-v8-close untried variant "V\*(11) ladder".
- **Method & exact parameters:**
  - W45 sequential-counter CNF; 14 subcubes of cube 7 and 4 × 55 subcubes of cubes 8–11 ((c, a) = (3, 2..5)).
  - CaDiCaL 3.1.0 `--lrat`, lrat-check; accepted only with VERIFIED, no "NOT", and an empty-clause addition step.
    Proofs in scratch, sha256 recorded, deleted.
  - Cross-check: one subcube per cube 1–11 with the binomial encoding, kissat 4.0.4 and drat-trim (cube 0 was done
    in full in W48).
  - Integrity: all 663 CNF hashes rebuilt; 2 subcubes re-solved.
  - Ladder: rungs from the exact profile table; W48-v8-close `cnc3.py` pilots on both V = 5/3 classes.
  - About 255 CPU-min over the wave, at most 3 processes, nice 19.
- **Outcome:**
  - SOLID: **B0 (C = 4) is empty at p = 11.** 12/12 cubes; 660/660 subcubes LRAT-verified (W48 426 + W51 234;
    W51 17.2 GB, max subcube 205 s). Every cube has ≥ 1 subcube re-certified independently (11 here, all
    `s VERIFIED`). CNF hashes 663/663 reproduced; 2 re-solves gave byte-identical LRAT. No SAT anywhere.
  - SOLID corollaries: c_B(11) = 5 (W34-c3 C = 5 witness re-verified); U2 = U3 = ∅ at q = 11 (W45-vstar pairing
    lemma); in a (1..4)-set of PG(2,11) every R ∉ S has ≤ 10 load-2 lines, and every tangent-free R ∈ S has ≤ 10
    load-3 lines (the W45 pairing lemma applied to Theorem 1, not independent); V\*(11) ≥ 5/3 (all V < 5/3 window profiles are B0 or pairing partners). Klein's 21-set gives
    V\*(11) ≤ 57/4.
  - DATA: rung V = 5/3 ((0,10,2,0), (2,10,0,0)) is open. 6 recorded pilot cubes, all UNKNOWN (verts 0,1: 300 s,
    765 cubes; verts 0,1,2: 120 s, 16280 + 22275 cubes); a 7th (c0) was interrupted at 118 CPU-s with no record.
    Heuristic cost from 1–2 samples per class: ≥ ≈ 64 CPU-h coarse, ≥ ≈ 1285 CPU-h with the fine split. A plain-SAT generator for
    (1..4)-sets at q = 11 found nothing in 24 min.
- **Why it stopped:** B0 is decided. The V\* ladder was not closed at the first non-B0 rung within this wave's budget;
  the cube family has no δ normalisation. The result is a lower-edge special shape at one prime and uses no primality.
- **Untried variants:**
  - Rung V = 5/3 for (2,10,0,0) with the δ dichotomy of memo §4.2. Either 3 equal-δ columns (W45 Lemma-P cubes plus a
    1-point column), or δ exactly 2-to-1 on the 10 two-point columns (a rigid perfect-matching branch). The same dichotomy
    applies to the 10 two-point columns of (0,10,2,0) (ℓ∞ and one column of load 3).
  - Stronger symmetry breaking for B0 at p = 17 (cube-level mean subcube times 20, 39, 32, 48, 60 s for a = 1..5
    at p = 11 are wall times on a loaded machine, not monotone, and not a scaling measurement).
  - The R ∈ S analogue: profiles with ≥ 11 load-3 lines plus one tangent (σ1; 1,0,11,0) are not covered by
    Theorem 1.
