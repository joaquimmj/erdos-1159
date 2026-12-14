# Adversarial review: W51-b0-p11-finish

Reviewer budget: about 15 CPU-min, 1 core, nice 19. Reviewer scratch files are in the session scratchpad
(`rev51/`), not in the repo. No repo file other than this review was edited, and nothing was committed.

## Verdict

**GO as certified data** (B0 at p = 11 with C = 4 is empty, and its §3 corollaries hold), provided the required
edits R1–R4 are made. **NO-GO as a route.** I found no error in Theorem 1 or in the consequences drawn from it.
The errors are in the ladder cost claims, the pilot count and a timing trend: several are overstated or misreported.

## What I re-did independently

1. **Lemma P cover (re-derived by hand, then tested by enumeration).**
   - The group fixing R = (0:1:0) and ℓ∞ is x ↦ αx+β, y ↦ γy+dx+e. A column {f, g} has ±(f−g), which falls in one
     of 5 classes up to scaling by γ. With 11 columns, some class holds ≥ 3 of them.
   - AGL(1,11) is sharply 2-transitive, so the third column's position c is determined up to the anharmonic group
     ⟨c ↦ 1−c, c ↦ 1/c⟩. Its orbits on {2..10} are {2,6,10} and {3,4,5,7,8,9}.
   - The shear makes columns 0 and 1 equal to {0,1}. The residual map y ↦ 1−y sends a to −a, so a ∈ {0..5}. This
     gives exactly `data/p11_B0_cubes.txt`.
   - Test at p = 5 (`rev51/lemP.py`), with my own projective encoding: I enumerated all 9471 B0 assignments in the
     R/ℓ∞ frame, and every one maps into a reduced Lemma-P cube (c = 2, a ∈ {0,1,2}). Result: 0 failures.
2. **Authenticity of the pre-restart records.** I re-solved two W51 subcubes picked at random (seeded), cube 9
   {1,6} and cube 10 {3,7}, with the lead's runner and the CaDiCaL 3.1.0 / lrat-check binaries. Both are UNSAT and
   VERIFIED with **byte-identical LRAT sha256** (3b9043be…, 995cdd25…). That makes 4/234 W51 records reproduced
   byte for byte: the lead's 2 plus my 2 random picks.
3. **Third encoding on a W51 subcube.** I wrote my own encoding (`rev51/indep.py`): projective coordinates,
   normalised line vectors, totalizer cardinality, solved with pysat cadical195. It shares no code with gencnf.py
   or gencnf_binom.py. Cube 10 + column 2 = {3,7} gives UNSAT (uncertified). As sanity checks, the same encoding
   gives SAT for B0 at p = 3 and p = 5.
4. **Re-checked numbers.**
   - 234 W51 records are UNSAT + VERIFIED once the 3 SIGTERM runs (rc −15, cube 10 pairs (0,4), (0,5), (0,6)) are
     replaced by their retries.
   - W51 proofs total 17.21 GB and W48 proofs 27.46 GB, so 44.7 GB together ✓. The largest proof is 204.8 MB and the
     slowest subcube took 204.95 s ✓.
   - The cube table matches `summarize_all.py` ✓.
   - The TRIED_LOG W48 entry (cubes 0–6 = 385 subcubes, plus 41 for cube 7, so 426) is consistent ✓.
5. **c_B(11) = 5 witness.** I checked it with my projective code: |S| = 27, loads in [1,5], R ∉ S, 11 columns of
   load 2 and ℓ∞ of load 5 ✓.
6. **Klein's 21-set.** With my own code: loads in [1,4], and min over O of V is 57/4 at O ∉ S with pencil loads
   1⁸3³4¹ ✓.
7. **Rungs.**
   - The moment window s² − (4q+5)s + 4(q²+q+1) ≤ 0 re-derived from Σ(t−1)(t−4) ≤ 0 ✓.
   - My own enumeration of load multisets finds exactly 6 window profiles with V < 5/3: two at V = 0 and four at
     V = 11/12, the same as `data/rungs_q11.txt` ✓.
   - Every one of them is B0 (≥ 11 lines of load 2 through O ∉ S) or its pairing partner ✓.
8. **Repeat or overlap check.**
   - Not a repeat: this executes the untried variant listed in TRIED_LOG W48-b0-p11 (line 3546).
   - No wave 50 or 52–54 memo mentions V\*(11), c_B(11) or B0 at p = 11.
   - BARRIERS_INDEX has W48 as PARTIAL; once this memo is accepted, that row needs a status update. That update is
     for the integrator, not this memo.
   - I found no literature on B0 / (1..4)-sets at PG(2,11) with this pencil shape beyond what the repo cites. No new
     arXiv search was run; the claims are computational and phrased as "not found in the repo / literature read".

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Lemma-P reduction to 12 cubes, 55-pair cover per cube | **CONFIRMED** (re-derived; p = 5 enumeration test; `summarize_all.py` asserts the cover) |
| 2 | 660/660 subcubes UNSAT with verified LRAT; Theorem 1 (B0 empty at p = 11, C = 4) | **CONFIRMED as solid by the repo standard** (hash-only proofs, as in W45/W48). 4 records reproduced byte for byte, 2 of them by reviewer random sampling; a third encoding agrees on one subcube |
| 3 | Independent binomial / kissat / drat-trim check, one subcube per cube 1–11 | CONFIRMED as recorded. "Share no code" holds for solver, encoding and checker, but both pipelines share Lemma P and the cube definition (the memo says so; the lead summary omits it) |
| 4 | 663/663 CNF hashes reproduced | CONFIRMED. This ties each record to its CNF. It does not by itself re-verify any verdict; authenticity rests on the sampled byte-identical re-solves |
| 5 | c_B(11) = 5 | **CONFIRMED** (C ≤ 3 sets are C = 4 sets; witness re-checked) |
| 6 | U2 = U3 = ∅ at q = 11 | **CONFIRMED** (U2 is B0 with k = 2; U3 follows from the pairing lemma) |
| 7 | ≤ 10 load-2 lines through every R ∉ S | **CONFIRMED** (pencil form of Theorem 1) |
| 8 | Corollary 3.3: tangent-free R ∈ S has ≤ 10 load-3 lines | **CORRECT, but not new.** It is exactly the W45 pairing lemma applied to Theorem 1. Its cases are the partners (σ1; 0,0,12,0), (0,0,11,1) and (0,1,11,0), already listed in §3.4. The lead summary's "new corollary" overstates it (R4) |
| 9 | V\*(11) ≥ 5/3 | **CONFIRMED** (independent profile enumeration) |
| 10 | V\*(11) ≤ 57/4 (Klein 21-set) | **CONFIRMED** |
| 11 | V\* table; "does not separate primes from prime powers" | CONFIRMED (V\*(8) = 4 is from W48-v8-close, reviewed; V\*(13) = ∞ is from c(PG(2,13)) = 5) |
| 12 | "All 7 sampled V = 5/3 cubes UNKNOWN" | **MISREPORTED.** `data/ladder_pilot_q11.jsonl` has **6** UNKNOWN records (c7 and c200 at 300 s; 4 fine cubes at 120 s). The c0 run was interrupted at 118 CPU-s and has no record (R2) |
| 13 | "≳ 1300 CPU-h to close rung 5/3; out of budget by two orders of magnitude; out of reach with the current family" | **OVERSTATED.** 38555 × 120 s ≈ 1285 CPU-h applies only if the fine (verts 0,1,2) split is used. The coarse family gives a lower bound of only 765 × 300 s ≈ 64 CPU-h. Both figures come from 1–2 samples per class (R1) |
| 14 | "Mean subcube time for c = 3 grows 33 → 60 s as a goes 1 → 5" | **INACCURATE.** The 33 s is the mean of the 14 W51 subcubes of cube 7 only. The cube-level mean is 20.0 s, and W48's 41 subcubes average 15.4 s. The sequence 33, 39, 32, 48, 60 is not monotone. Wall times were taken under 3–4 concurrent processes: my re-solves took 8.7 s and 10.7 s for records listed at 29.1 s and 28.4 s. So it is not a scaling signal (R3) |
| 15 | §4.2 δ dichotomy for (2,10,0,0) | Pigeonhole CONFIRMED (10 columns, 5 classes: some class has ≥ 3, or every class has exactly 2). The residual-symmetry description is a sketch, which is fine for "proved; not run" |
| 16 | ROUTE TO PROOF: no | AGREE |

## REQUIRED edits

- **R1 (cost of rung 5/3).** Edit §0 ("out of reach"), §4.1, §6 and the TRIED_LOG draft (Outcome DATA and Why it
  stopped).
  - Replace the single "≳ 1300 CPU-h, two orders of magnitude" claim with two figures, both heuristic and based on
    1–2 samples per class: **≥ ≈ 64 CPU-h** with the coarse verts-0,1 family (765 cubes × 300 s), and ≥ ≈ 1285
    CPU-h if the fine verts-0,1,2 split is used.
  - Say "not closed within this wave's budget" rather than "out of reach".
- **R2 (pilot count).** Edit §0, §4.1 table/text, §6, the TRIED_LOG draft and the lead summary.
  - Change "7 sampled cubes, all UNKNOWN" to "6 recorded cubes, all UNKNOWN; a 7th (c0, (2,10,0,0) coarse) was
    interrupted at 118 CPU-s and is not in `data/ladder_pilot_q11.jsonl`".
  - Note that the (2,10,0,0) verts-0,1 block has no summary line.
- **R3 (timing trend).** Edit §1, the TRIED_LOG untried variant "33 → 60 s" and the lead summary.
  - Give the cube-level means (20, 39, 32, 48, 60 s for a = 1..5).
  - Say they are wall times on a loaded shared machine, not monotone, and not evidence of scaling.
- **R4 (novelty of corollary 3.3).** Add one sentence to §3.3: it is the W45-vstar pairing lemma read at a centre
  R ∈ S, equivalent to the partner exclusions in §3.4, and not an independent result. Drop "new corollary" from any
  summary or TRIED_LOG text.

## Optional edits

- **O1.** In §2.3, add the reviewer's sampled reproduction: cube 9 {1,6} and cube 10 {3,7} are byte-identical LRAT,
  which makes 4/234 W51 records reproduced. Also add the third-encoding UNSAT on cube 10 {3,7}, and the p = 5
  Lemma-P enumeration test (9471 assignments, 0 outside the cubes).
- **O2.** In the lead summary, add "they share only Lemma P and the cube definition" after "share no code".
- **O3.** BARRIERS_INDEX row for W48-b0-p11 (integrator's task): update PARTIAL to "decided in W51: empty".

## GO / NO-GO

GO as certified data after R1–R4. NO-GO as a route: this is a finite lower-edge special shape at a single prime.
It uses no primality, and the V\* ladder stops at its first non-B0 rung.

SURVIVES AS ROUTE TO PROOF: no — a certified finite-case result (B0 empty at p = 11, V\*(11) ≥ 5/3) about a lower-edge special shape at one prime, with no primality input and nothing about the centre of the size window.
